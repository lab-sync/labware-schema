# @lab-sync/labware

TypeScript types for plates, lids, tubes, tube racks, pipette tips and tip boxes with no runtime dependencies. Your editor shows each field’s meaning and how to measure it.

```ts
import { labwareType, withDefaults, type LidDefinition, type PlateDefinition } from "@lab-sync/labware";

const plate: PlateDefinition = withDefaults("plate", { name: "example", height_mm: 14.35 });
plate.well_depth_mm; // null: the manufacturer did not publish it

const lid: LidDefinition = withDefaults("lid", { name: "example_lid", lid_type: "loose", height_mm: 8 });
plate.compatible_lid_names.push(lid.name);
plate.reference_lid_name = lid.name;
plate.lidded_height_mm = 16.5;

const field = labwareType("plate")?.fields.find((f) => f.key === "height_mm");
field?.label; // "Height (mm)"
field?.measurement; // "Vertically from the resting plane up to ..."
```

The plate's `reference_lid_name` identifies the lid used for assembled measurements, regardless of list order.
Measure `default_grip_offset_mm` on the loose lid from its own resting plane. Measure the plate's
`default_lid_grip_offset_mm` from the plate's resting plane with that lid seated.

`withDefaults` fills in missing fields but checks nothing. To check a record, use the JSON Schema in
`@lab-sync/labware/schema/plate.schema.json` (with `common.schema.json`) and a validator such as Ajv.

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, and `WELL_GRIDS`.
