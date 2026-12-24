# lab-sync-labware

Definitions of plates, tubes, racks and pipette tips, as Pydantic models. Every field is described in the package itself, so your editor shows what it means and how it is measured.

```python
from lab_sync_labware import PlateDefinition, labware_type

plate = PlateDefinition.model_validate({"name": "example", "height_mm": 14.35})
plate.height_mm      # 14.35
plate.well_depth_mm  # None: the manufacturer did not publish it

field = labware_type("plate").field("height_mm")
field.label          # "Height (mm)"
field.measurement    # "Vertically from the resting plane up to ..."
```

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `load_schema("plate.schema.json")` for the JSON Schema.
Fields the package does not know are kept.
