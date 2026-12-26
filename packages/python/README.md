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

## Drawings

`draw_labware` draws a record as SVG, to scale, with a dimension line for every size the record has.

```python
from lab_sync_labware import DRAWING_VIEWS, assumed_fields, draw_labware

svg = draw_labware("plate", plate, "cross-section")              # a model or a plain dict
DRAWING_VIEWS["plate"]  # ("top", "front", "side", "cross-section", "well-cross-section", "stacked")
draw_labware("plate", plate, "front", theme="dark", assume={"flange_height_mm": 5.0})
assumed_fields("plate", plate, "front")                          # the sizes it had to stand in for
```

A size the record leaves out is drawn with a typical value. Its dimension is amber and ends in a question
mark, such as `Flange Height 2.41?`, in a group that is also marked `data-assumed="true"`, and the field is listed
in `data-assumed` on the `<svg>`. Each dimension is a group marked `data-field="<key>"`.
The TypeScript package draws the same record to the same text. See
[Drawing labware](https://github.com/lab-sync/labware-schema#drawing-labware).

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `load_schema("plate.schema.json")` for the JSON Schema.
Fields the package does not know are kept.
