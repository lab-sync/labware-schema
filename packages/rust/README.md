# lab-sync-labware

Definitions of plates, tubes, racks and pipette tips, as serde structs. Every field is described in the package itself, so your editor shows what it means and how it is measured.

```rust
use lab_sync_labware::{labware_type, PlateDefinition};

let mut plate = PlateDefinition::new("example");
plate.height_mm = Some(14.35);
assert_eq!(plate.well_depth_mm, None); // the manufacturer did not publish it

let field = labware_type("plate").and_then(|t| t.field("height_mm")).unwrap();
assert_eq!(field.label, "Height (mm)");
println!("{}", field.measurement);
```

The structs are `#[non_exhaustive]`: build them with `new` or from JSON. Also included: modules of known values such
as `well_opening_shapes`, `REFERENCE_POINTS`, constants such as `FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `SCHEMAS` for
the JSON Schema text. Fields the crate does not know are kept in `extra`.
