"""The schema's rules, the drawings, and the compatibility check."""

from __future__ import annotations

import json
import shutil
from dataclasses import replace
from pathlib import Path

import pytest
from generator import compat
from generator.__main__ import main, sync
from generator.drawings import drawings
from generator.model import SCHEMA_DIR, Model, SchemaError, load


@pytest.fixture(scope="module")
def model() -> Model:
    return load()


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    """A schema directory to break."""
    shutil.copytree(SCHEMA_DIR, tmp_path / "schema")
    (tmp_path / "VERSION").write_text("1.2.3\n")
    return tmp_path / "schema"


def _edit(directory: Path, key: str, **changes: object) -> None:
    path = directory / "plate.schema.json"
    doc = json.loads(path.read_text())
    spec = doc["properties"][key]
    for name, value in changes.items():
        name = name.replace("_", "-")
        if value is None:
            spec.pop(name)
        else:
            spec[name] = value
    path.write_text(json.dumps(doc))


def test_generated_files_are_current(model: Model) -> None:
    assert sync(model, write=False) == []


@pytest.mark.parametrize(
    ("key", "change", "message"),
    [
        ("height_mm", {"description": None}, "'description' is a required property"),
        ("height_mm", {"description": "The height of the height."}, "only repeats the label"),
        ("height_mm", {"x_measurement": None}, "'x-measurement' is a dependency"),
        ("height_mm", {"x_from": None, "x_to": None}, "needs x-from and x-to"),
        ("height_mm", {"x_from": "nowhere"}, "unknown reference point 'nowhere'"),
        ("height_mm", {"x_label": "Length (mm)"}, "label 'Length (mm)' is used twice"),
        ("height_mm", {"x_unit": "uL"}, "does not end in _ul"),
        ("height_mm", {"x_unti": "mm"}, "x-unti"),
        ("well_shape", {"x_vocabulary": "nonsense"}, "unknown vocabulary 'nonsense'"),
    ],
)
def test_incomplete_definitions_are_refused(copy: Path, key: str, change: dict[str, object], message: str) -> None:
    _edit(copy, key, **change)
    with pytest.raises(SchemaError) as error:
        load(copy)
    assert message in str(error.value)


def test_every_distance_is_drawn_and_no_label_collides(model: Model) -> None:
    for t in model.types:
        figures = drawings(t)
        drawn = set().union(*(d.keys for d in figures))
        assert [f.key for f in t.fields if f.measured_from and f.key not in drawn] == []
        assert [p for d in figures for p in d.problems()] == []


@pytest.mark.parametrize(
    ("change", "level"),
    [
        ({}, "none"),
        ({"description": "A clearer explanation of the same distance as before."}, "patch"),
        ({"x_group": "Elsewhere"}, "minor"),
        ({"x_label": "Tallness (mm)"}, "major"),
        ({"x_to": "lid_top"}, "major"),
        ({"type": "string", "default": ""}, "major"),
    ],
)
def test_size_of_a_change(model: Model, copy: Path, change: dict[str, object], level: str) -> None:
    _edit(copy, "height_mm", **change)
    found = compat.changes(model, load(copy, strict=False))
    assert (found[0][0] if found else "none") == level


def test_adding_is_minor_and_removing_is_major(model: Model, copy: Path) -> None:
    path = copy / "plate.schema.json"
    doc = json.loads(path.read_text())
    del doc["properties"]["notch_depth_mm"]
    path.write_text(json.dumps(doc))
    smaller = load(copy, strict=False)
    assert ("major", "plate.notch_depth_mm was removed") in compat.changes(model, smaller)
    assert compat.changes(smaller, model) == [("minor", "plate.notch_depth_mm was added")]


@pytest.mark.parametrize(
    ("old", "level", "lowest"),
    [
        ("1.2.3", "none", "1.2.3"),
        ("1.2.3", "patch", "1.2.4"),
        ("1.2.3", "minor", "1.3.0"),
        ("1.2.3", "major", "2.0.0"),
        ("0.2.3", "minor", "0.2.4"),
        ("0.2.3", "major", "0.3.0"),
    ],
)
def test_lowest_version(old: str, level: str, lowest: str) -> None:
    assert compat.lowest_version(old, level) == lowest


def test_too_small_a_step_is_refused(model: Model, copy: Path) -> None:
    _edit(copy, "height_mm", x_label="Tallness (mm)")
    renamed = load(copy, strict=False)
    released = replace(model, version="1.2.3")
    assert not compat.check(released, replace(renamed, version="1.3.0"))[0]
    assert compat.check(released, replace(renamed, version="2.0.0"))[0]


def test_compat_command(copy: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["compat", str(copy.parent)]) == 1
    assert "Since 1.2.3 this needs 1.2.3 or later" in capsys.readouterr().out
    (copy.parent / "VERSION").write_text("0.0.1\n")
    assert main(["compat", str(copy.parent)]) == 0
