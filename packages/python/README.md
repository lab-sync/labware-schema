# lab-sync-labware

Pydantic models for plates, lids, tubes, tube racks, pipette tips and tip boxes. Your editor shows each field’s meaning and how to measure it.

[labware-db.com](https://labware-db.com) and Lab Sync's software both use the
[labware schema](https://github.com/lab-sync/labware-schema) behind this package. It is intended as a general, open and
comprehensive labware schema, so that instruments and software across the life sciences can describe labware
consistently. We welcome community contributions: see the
[contribution guide](https://github.com/lab-sync/labware-schema/blob/main/CONTRIBUTING.md).

```python
from lab_sync_labware import LidDefinition, PlateDefinition, labware_type

plate = PlateDefinition.model_validate({"name": "example", "height_mm": 14.35})
plate.height_mm      # 14.35
plate.well_depth_mm  # None: the manufacturer did not publish it

lid = LidDefinition(name="example_lid", lid_type="loose", height_mm=8.0)
plate.compatible_lid_names.append(lid.name)
plate.reference_lid_name = lid.name
plate.lidded_height_mm = 16.5
plate.validate_references()

field = labware_type("plate").field("height_mm")
field.label          # "Height (mm)"
field.measurement    # "Vertically from the resting plane up to ..."
```

Pydantic checks references when it builds a model. Call `validate_references()` after edits.
A nonempty lid, tube or tip reference must exactly match a name in its corresponding compatibility list.
Leave the reference empty if unknown.

The plate's `reference_lid_name` identifies the lid used for assembled measurements, regardless of list order.
Measure `default_grip_offset_mm` on the loose lid from its own resting plane. Measure the plate's
`default_lid_grip_offset_mm` from the plate's resting plane with that lid seated.

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `load_schema("plate.schema.json")` for the JSON Schema.
Fields the package does not know are kept.
