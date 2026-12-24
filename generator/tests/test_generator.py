"""The schema's rules, the drawings, and the compatibility check."""

from __future__ import annotations

import json
import shutil
from dataclasses import replace
from pathlib import Path

import pytest
from generator import compat, emit_csharp, emit_rust
from generator.__main__ import VERSIONED, main, outputs, sync
from generator.drawings import drawings
from generator.model import ROOT, SCHEMA_DIR, Model, SchemaError, load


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
        ("height_mm", {"x_unit": "g"}, "does not end in _g"),
        ("height_mm", {"x_reference_list": "compatible_lid_names"}, "x-reference-list requires a text field"),
        ("height_mm", {"x_unti": "mm"}, "x-unti"),
        ("well_opening_shape", {"x_vocabulary": "nonsense"}, "unknown vocabulary 'nonsense'"),
        ("sterile", {"type": "array", "default": ["x"]}, "a list defaults to an empty list"),
    ],
)
def test_incomplete_definitions_are_refused(copy: Path, key: str, change: dict[str, object], message: str) -> None:
    _edit(copy, key, **change)
    with pytest.raises(SchemaError) as error:
        load(copy)
    assert message in str(error.value)


def test_example_keys_are_declared(model: Model) -> None:
    """Round trips preserve unknown fields, so a typo in an example would otherwise pass."""
    keys = {t.slug: {f.key for f in (*t.record_fields, *t.fields)} for t in model.types}
    for case in json.loads((ROOT / "fixtures" / "valid.json").read_text()):
        record = case["record"]
        extras = {
            "example_future": {"well_bottom_angle_deg", "nested_future"},
            "unrelated_reference": {"reference_lid_name"},
            "old_skirt_key": {"skirt_height_mm"},
        }.get(record["name"], set())
        assert record.keys() - keys[case["type"]] == extras


def test_catalog_references(model: Model) -> None:
    lid = ("reference_lid_name", "compatible_lid_names")
    tube = ("reference_tube_name", "compatible_tube_names")
    tip = ("reference_tip_name", "compatible_tip_names")
    assert {t.slug: set(t.references) for t in model.types if t.references} == {
        "plate": {lid},
        "tube_rack": {lid, tube},
        "pipette_tip_box": {lid, tip},
    }
    types = {t.slug: t for t in model.types}
    assert tube[0] in types["tube_rack"].detect_fields
    assert tube[0] in types["tube_rack"].default_columns
    assert tip[0] in types["pipette_tip_box"].detect_fields


def test_catalog_reference_target_must_be_a_list(copy: Path) -> None:
    path = copy / "common.schema.json"
    doc = json.loads(path.read_text())
    doc["$defs"]["reference_lid_name"]["x-reference-list"] = "lid_included"
    path.write_text(json.dumps(doc))
    with pytest.raises(SchemaError, match="x-reference-list must name a list"):
        load(copy)


def test_new_reference_constraint_is_breaking(model: Model, copy: Path) -> None:
    path = copy / "common.schema.json"
    doc = json.loads(path.read_text())
    del doc["$defs"]["reference_lid_name"]["x-reference-list"]
    path.write_text(json.dumps(doc))
    found = compat.changes(load(copy), model)
    assert len(found) == 3
    assert all(level == "major" and "reference_list" in message for level, message in found)


def test_well_geometry(model: Model) -> None:
    bottoms = next(v for v in model.vocabularies if v.name == "well_bottom_shapes")
    families = {x.value: x.family for x in bottoms.values}
    assert families["c"] == "filleted_flat"
    assert families["u"] == families["round"] == "spheroid"
    plate = next(t for t in model.types if t.slug == "plate")
    assert "well_opening_shape" in plate.detect_fields
    fields = {f.key: f for f in plate.fields}
    assert fields["well_bottom_clearance_mm"].measured_to == "well_bottom_outside"
    assert fields["well_bottom_elevation_mm"].measured_to == "well_inside_bottom"
    assert fields["floor_first_center_x_mm"].measured_from == "well_opening_left"
    assert fields["floor_first_center_y_mm"].measured_from == "well_opening_back"


def test_patterned_reservoir(model: Model, copy: Path) -> None:
    bottoms = next(v for v in model.vocabularies if v.name == "well_bottom_shapes")
    families = {x.value: x.family for x in bottoms.values}
    assert families["pyramid"] == "pyramid"
    assert families["patterned"] == "patterned"
    assert not any(key.endswith("-pyramid") for key in families)

    # Compare against a release that stored floor counts in the bottom-shape vocabulary.
    path = copy / "vocabularies.json"
    data = json.loads(path.read_text())
    data["vocabularies"]["well_bottom_shapes"]["values"].append(
        {"value": "96-pyramid", "description": "96 pyramids.", "feature_count": 96, "feature_layout": "grid"}
    )
    path.write_text(json.dumps(data))
    _edit(copy, "row_pitch_mm", x_from="row_a_center", x_to="row_b_center")
    _edit(copy, "column_pitch_mm", x_from="column_1_center", x_to="column_2_center")
    breaking = [text for level, text in compat.changes(load(copy, strict=False), model) if level == "major"]
    assert any("well_bottom_shapes/96-pyramid" in text for text in breaking)
    for axis in ("row", "column"):
        assert any(text.startswith(f"plate.{axis}_pitch_mm:") for text in breaking)


def test_measurement_names_and_groups(model: Model) -> None:
    types = {t.slug: {f.key: f for f in t.fields} for t in model.types}
    for fields in types.values():
        assert fields["empty_mass_g"].group == fields["length_mm" if "length_mm" in fields else "height_mm"].group
    for slug in ("plate", "tube_rack", "pipette_tip_box"):
        assert types[slug]["lid_included"] == types["plate"]["lid_included"]
        assert "has_lid" not in types[slug]
    for suffix in ("length", "width"):
        assert types["plate"][f"skirt_above_flange_{suffix}_mm"].measured_from.startswith("skirt_above_flange_")
    for suffix in ("height", "thickness"):
        assert types["plate"][f"perimeter_wall_{suffix}_mm"].measured_to.startswith("perimeter_wall_")
    rack = types["tube_rack"]
    assert {key for key, f in rack.items() if f.measured_from == "hole_left"} == {"hole_opening_length_mm"}
    assert rack["hole_opening_width_mm"].measured_from == "hole_back"
    assert "hole_diameter_mm" in types["pipette_tip_box"]


def test_flange_center_projection(model: Model) -> None:
    plate = next(t for t in model.types if t.slug == "plate")
    fields = {f.key: f for f in plate.fields}
    length = fields["flange_center_projection_length_mm"]
    height = fields["flange_center_projection_height_mm"]
    assert length.default is None and height.default is None
    assert length.measured_from == "flange_center_projection_left"
    assert length.measured_to == "flange_center_projection_right"
    assert height.measured_from == fields["flange_height_mm"].measured_from == "resting_plane"
    assert height.measured_to == "flange_center_projection_top"


def test_standalone_lid_and_seated_lid(model: Model) -> None:
    types = {t.slug: t for t in model.types}
    lid = types["lid"]
    fields = {f.key: f for f in lid.fields}
    assert fields["height_mm"].measured_from == "resting_plane"
    assert fields["height_mm"].measured_to == "item_top"
    assert fields["inner_depth_mm"].measured_from == "lid_opening"
    assert fields["inner_depth_mm"].measured_to == "lid_inner_roof"
    grip = fields["default_grip_offset_mm"]
    assert (grip.measured_from, grip.measured_to) == ("resting_plane", "grip_pad_center")
    assert grip.default is None and grip.nullable
    plate = {f.key: f for f in types["plate"].fields}
    assert plate["default_lid_grip_offset_mm"].measured_to == "lid_grip_pad_center"
    for slug in ("plate", "tube_rack", "pipette_tip_box"):
        host = {f.key: f for f in types[slug].fields}
        assert host["compatible_lid_names"].kind == "list"
        assert host["reference_lid_name"] == plate["reference_lid_name"]
        assert host["reference_lid_name"].default == ""
        assert host["lidded_height_mm"].measured_to == "lid_top"
        assert not set(lid.detect_fields).intersection(host)


def test_reference_lids_in_examples() -> None:
    examples = json.loads((ROOT / "fixtures" / "valid.json").read_text())
    lids = {case["record"]["name"]: case["record"] for case in examples if case["type"] == "lid"}
    covered = set()
    for case in examples:
        record = case["record"]
        names = record.get("compatible_lid_names", [])
        assert set(names) <= lids.keys()
        if "lidded_height_mm" in record:
            assert record["reference_lid_name"] in names
            covered.add(case["type"])
    assert covered == {"plate", "tube_rack", "pipette_tip_box"}

    plate = next(case["record"] for case in examples if case["record"]["name"] == "example_96_round")
    lid = lids[plate["reference_lid_name"]]
    assert plate["reference_lid_name"] != plate["compatible_lid_names"][0]
    # In this example the pads contact the same point on the lid in both positions.
    seated_rim = plate["lidded_height_mm"] - lid["height_mm"]
    assert plate["default_lid_grip_offset_mm"] == pytest.approx(seated_rim + lid["default_grip_offset_mm"])


@pytest.mark.parametrize("slug", ["plate", "lid"])
def test_corner_notches(model: Model, slug: str) -> None:
    item = next(t for t in model.types if t.slug == slug)
    fields = {f.key: f for f in item.fields}
    flags = {f"{corner}_corner_notch" for corner in ("nw", "ne", "sw", "se")}
    for key in flags:
        assert fields[key].kind == "boolean" and fields[key].nullable
    depth = fields["notch_depth_mm"]
    assert (depth.measured_from, depth.measured_to) == ("item_top", "notch_bottom")
    assert any(flags | {depth.key} <= drawing.keys for drawing in drawings(item))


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


def test_release_before_lids(model: Model, copy: Path) -> None:
    (copy / "lid.schema.json").unlink()
    with pytest.raises(SchemaError, match="Missing schema for lid"):
        load(copy)
    assert ("minor", "lid was added") in compat.changes(load(copy, strict=False), model)


def test_aliases_and_the_grid_description_count_as_changes(model: Model) -> None:
    plate, *others = model.types
    more = replace(model, types=(replace(plate, aliases=(*plate.aliases, "another")), *others))
    name = f"{plate.slug}: alias 'another'"
    assert compat.changes(model, more) == [("minor", f"{name} was added")]
    assert compat.changes(more, model) == [("major", f"{name} was removed")]
    reworded = replace(model, well_grids_description="Something else.")
    assert compat.changes(model, reworded) == [("patch", "wording changed")]


def test_a_version_that_cannot_be_replaced_is_an_error(model: Model, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(VERSIONED, "packages/typescript/package.json", ("nothing like this", "{}", 1))
    with pytest.raises(ValueError, match="found 0 of the 1 places"):
        outputs(model)


def test_generated_code_does_not_depend_on_what_a_schema_happens_to_hold(model: Model) -> None:
    plate, *others = model.types
    flag = next(f for f in plate.fields if f.kind == "boolean" and not f.nullable)
    yes = tuple(replace(f, default=True) if f is flag else f for f in plate.fields)
    grids = tuple(dict(reversed(g.items())) for g in model.well_grids)
    odd = replace(model, types=(replace(plate, fields=yes, aliases=()), *others), well_grids=grids)
    assert f"fn default_{plate.slug}_{flag.key}() -> bool {{\n    true\n}}" in emit_rust.models(odd)
    data = emit_csharp.tables(odd)
    assert "new string[] {  }" in data
    assert "rows: 8" in data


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
    # A release newer than any version this repository will have.
    (copy.parent / "VERSION").write_text("9999.0.0\n")
    assert main(["compat", str(copy.parent)]) == 1
    assert "Since 9999.0.0 this needs 9999.0.0 or later" in capsys.readouterr().out
    (copy.parent / "VERSION").write_text("0.0.1\n")
    assert main(["compat", str(copy.parent)]) == 0
