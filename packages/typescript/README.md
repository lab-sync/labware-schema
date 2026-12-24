# @lab-sync/labware

TypeScript types for plates, lids, tubes, tube racks, pipette tips and tip boxes with no runtime dependencies. Your editor shows each field’s meaning and how to measure it.

```ts
import { labwareType, withDefaults, type LidDefinition, type PlateDefinition } from "@lab-sync/labware";

const plate: PlateDefinition = withDefaults("plate", { name: "example", height_mm: 14.35 });
plate.well_depth_mm; // null: the manufacturer did not publish it

const lid: LidDefinition = withDefaults("lid", { name: "example_lid", lid_type: "loose", height_mm: 8 });
plate.compatible_lid_ids.push(lid.name);

const field = labwareType("plate")?.fields.find((f) => f.key === "height_mm");
field?.label; // "Height (mm)"
field?.measurement; // "Vertically from the resting plane up to ..."
```

The lid’s height describes the lid on its own. Use `lidded_height_mm` on the plate for the overall height with the lid seated.

`withDefaults` fills in missing fields but checks nothing. To check a record, use the JSON Schema in
`@lab-sync/labware/schema/plate.schema.json` (with `common.schema.json`) and a validator such as Ajv.

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, and `WELL_GRIDS`.
