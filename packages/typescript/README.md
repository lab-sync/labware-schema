# @lab-sync/labware

Types for plates, tubes, racks and pipette tips, with no dependencies. Every field is described in the package itself, so your editor shows what it means and how it is measured.

```ts
import { labwareType, withDefaults, type PlateDefinition } from "@lab-sync/labware";

const plate: PlateDefinition = withDefaults("plate", { name: "example", height_mm: 14.35 });
plate.well_depth_mm; // null: the manufacturer did not publish it

const field = labwareType("plate")?.fields.find((f) => f.key === "height_mm");
field?.label; // "Height (mm)"
field?.measurement; // "Vertically from the resting plane up to ..."
```

`withDefaults` fills in missing fields but checks nothing. To check a record, use the JSON Schema in
`@lab-sync/labware/schema/plate.schema.json` (with `common.schema.json`) and a validator such as Ajv.

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, and `WELL_GRIDS`.
