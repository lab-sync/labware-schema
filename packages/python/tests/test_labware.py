"""Every record in ``fixtures/`` must behave the same here as in the other languages."""

import dataclasses
import json
import os
from pathlib import Path

import jsonschema
import lab_sync_labware as labware
import pydantic
import pytest
import referencing

FIXTURES = Path(__file__).parents[3] / "fixtures"
VALID = json.loads((FIXTURES / "valid.json").read_text(encoding="utf-8"))
INVALID = json.loads((FIXTURES / "invalid.json").read_text(encoding="utf-8"))
EXTRA = json.loads(Path(p).read_text(encoding="utf-8")) if (p := os.environ.get("LABWARE_RECORDS")) else []
"""More valid records to try, such as a whole catalog: a file in the format of ``valid.json``."""


def _complete(slug: str, record: dict) -> dict:
    defaults = {f.key: list(f.default) if f.kind == "list" else f.default for f in labware.labware_type(slug).fields}
    return {"description": "", **defaults, **record}


def _validator(slug: str) -> jsonschema.Draft202012Validator:
    common = labware.load_schema("common.schema.json")
    registry = referencing.Registry().with_resource(common["$id"], referencing.Resource.from_contents(common))
    return jsonschema.Draft202012Validator(labware.load_schema(f"{slug}.schema.json"), registry=registry)


@pytest.mark.parametrize("case", VALID, ids=lambda c: c["record"]["name"])
def test_valid(case: dict) -> None:
    _validator(case["type"]).validate(case["record"])
    model = labware.DEFINITION_BY_TYPE[case["type"]].model_validate(case["record"])
    assert model.model_dump(mode="json") == _complete(case["type"], case["record"])


@pytest.mark.parametrize("case", INVALID, ids=lambda c: c["reason"])
def test_invalid(case: dict) -> None:
    # Plain JSON Schema checks the field types. The package also checks membership across fields.
    assert _validator(case["type"]).is_valid(case["record"]) == (case.get("validation") == "references")
    with pytest.raises(pydantic.ValidationError):
        labware.DEFINITION_BY_TYPE[case["type"]].model_validate(case["record"])


def test_extra_records() -> None:
    for case in EXTRA:
        _validator(case["type"]).validate(case["record"])
        model = labware.DEFINITION_BY_TYPE[case["type"]].model_validate(case["record"])
        assert model.model_dump(mode="json") == _complete(case["type"], case["record"])


def test_type_lookup() -> None:
    assert labware.labware_type("plate").field("height_mm").label == "Height (mm)"
    assert labware.labware_type("nonsense") is None
    for t in labware.LABWARE_TYPES:
        for alias in t.aliases:
            assert labware.labware_type(alias) is t


def test_standalone_lid() -> None:
    lid = labware.LidDefinition(name="example_lid", lid_type="loose", vented=False, default_grip_offset_mm=3.5)
    assert labware.DEFINITION_BY_TYPE["lid"] is labware.LidDefinition
    for alias in ("plate_lid", "tube_rack_lid", "pipette_tip_box_lid", "rack-lid", "tip-box-lid"):
        assert labware.labware_type(alias).slug == "lid"
    assert lid.vented is False
    assert lid.inner_depth_mm is None
    assert lid.default_grip_offset_mm == 3.5


def test_reference_lid_can_follow_another_compatible_lid() -> None:
    plate = labware.PlateDefinition(
        name="example_plate",
        compatible_lid_names=["low_lid", "high_lid"],
        reference_lid_name="high_lid",
        lidded_height_mm=16.5,
        default_lid_grip_offset_mm=12.0,
    )
    restored = labware.PlateDefinition.model_validate_json(plate.model_dump_json())
    assert restored.reference_lid_name == restored.compatible_lid_names[1] == "high_lid"
    assert restored.default_lid_grip_offset_mm == 12.0


def test_reference_validation_after_edit() -> None:
    rack = labware.TubeRackDefinition(
        name="rack", reference_tube_name="tube", compatible_tube_names=["tube"]
    )
    rack.compatible_tube_names.clear()
    with pytest.raises(ValueError, match="reference_tube_name.*compatible_tube_names"):
        rack.validate_references()
    rack.reference_tube_name = ""
    assert rack.validate_references() is rack


def test_missing_inferable() -> None:
    plate = labware.labware_type("plate")
    everything = plate.missing_inferable({})
    assert everything == [f.key for f in plate.fields if f.inferable]
    assert plate.missing_inferable({everything[0]: 1}) == everything[1:]


def test_model_fields_match_the_table() -> None:
    for t in labware.LABWARE_TYPES:
        model = labware.DEFINITION_BY_TYPE[t.slug]
        assert list(model.model_fields) == ["name", "description", *(f.key for f in t.fields)]
        assert all(f.description for f in model.model_fields.values())
        assert all(dataclasses.asdict(f)["description"] for f in t.fields)
