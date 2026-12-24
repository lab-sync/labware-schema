# lab-sync-labware

Pydantic models for plates, lids, tubes, tube racks, pipette tips and tip boxes. Your editor shows each field’s meaning and how to measure it.

```python
from lab_sync_labware import LidDefinition, PlateDefinition, labware_type

plate = PlateDefinition.model_validate({"name": "example", "height_mm": 14.35})
plate.height_mm      # 14.35
plate.well_depth_mm  # None: the manufacturer did not publish it

lid = LidDefinition(name="example_lid", lid_type="loose", height_mm=8.0)
plate.compatible_lid_ids.append(lid.name)

field = labware_type("plate").field("height_mm")
field.label          # "Height (mm)"
field.measurement    # "Vertically from the resting plane up to ..."
```

The lid’s height describes the lid on its own. Use `lidded_height_mm` on the plate for the overall height with the lid seated.

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `load_schema("plate.schema.json")` for the JSON Schema.
Fields the package does not know are kept.
