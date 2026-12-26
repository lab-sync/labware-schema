# @lab-sync/labware

TypeScript types for plates, lids, tubes, tube racks, pipette tips and tip boxes with no runtime dependencies. Your editor shows each field’s meaning and how to measure it.

[labware-db.com](https://labware-db.com) and Lab Sync's software both use the
[labware schema](https://github.com/lab-sync/labware-schema) behind this package. It is intended as a general, open and
comprehensive labware schema, so that instruments and software across the life sciences can describe labware
consistently. We welcome community contributions: see the
[contribution guide](https://github.com/lab-sync/labware-schema/blob/main/CONTRIBUTING.md).

```ts
import { labwareType, validateReferences, withDefaults, type LidDefinition, type PlateDefinition } from "@lab-sync/labware";

const plate: PlateDefinition = withDefaults("plate", { name: "example", height_mm: 14.35 });
plate.well_depth_mm; // null: the manufacturer did not publish it

const lid: LidDefinition = withDefaults("lid", { name: "example_lid", lid_type: "loose", height_mm: 8 });
plate.compatible_lid_names.push(lid.name);
plate.reference_lid_name = lid.name;
plate.lidded_height_mm = 16.5;
validateReferences("plate", plate);

const field = labwareType("plate")?.fields.find((f) => f.key === "height_mm");
field?.label; // "Height (mm)"
field?.measurement; // "Vertically from the resting plane up to ..."
```

`withDefaults` fills in missing fields and checks references. Call `validateReferences(slug, record)`
after edits. A nonempty lid, tube or tip reference must exactly match a name in its corresponding
compatibility list. Leave the reference empty if unknown.

The plate's `reference_lid_name` identifies the lid used for assembled measurements, regardless of list order.
Measure `default_grip_offset_mm` on the loose lid from its own resting plane. Measure the plate's
`default_lid_grip_offset_mm` from the plate's resting plane with that lid seated.

## Drawings

`drawLabware` draws a record as SVG, to scale, with a dimension line for every size the record has.

```ts
import { DRAWING_VIEWS, assumedFields, drawLabware } from "@lab-sync/labware";

const svg = drawLabware("plate", plate, "cross-section");
DRAWING_VIEWS.plate; // ["top", "front", "side", "cross-section", "well-cross-section", "stacked"]
drawLabware("plate", plate, "front", { theme: "dark", assume: { flange_height_mm: 5 } });
assumedFields("plate", plate, "front"); // the sizes it had to stand in for
```

A size the record leaves out is drawn with a typical value. Its dimension is amber and ends in a question
mark, such as `Flange Height 2.41?`, in a group that is also marked `data-assumed="true"`, and the field is listed
in `data-assumed` on the `<svg>`. Each dimension is a group marked `data-field="<key>"`:
style those to highlight a field. The Python package draws the same record to the same text. See
[Drawing labware](https://github.com/lab-sync/labware-schema#drawing-labware).

For field types, use the JSON Schema in
`@lab-sync/labware/schema/plate.schema.json` (with `common.schema.json`) and a validator such as Ajv.

Also included: `VOCABULARIES` (known values and their meaning), `REFERENCE_POINTS`, constants such as
`FOOTPRINT_LENGTH_MM`, and `WELL_GRIDS`.
