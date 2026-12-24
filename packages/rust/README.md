# lab-sync-labware

Serde structs for plates, lids, tubes, tube racks, pipette tips and tip boxes. Your editor shows each field’s meaning and how to measure it.

```rust
use lab_sync_labware::{labware_type, LidDefinition, PlateDefinition};

let mut plate = PlateDefinition::new("example");
plate.height_mm = Some(14.35);
assert_eq!(plate.well_depth_mm, None); // the manufacturer did not publish it

let mut lid = LidDefinition::new("example_lid");
lid.lid_type = Some("loose".to_owned());
lid.height_mm = Some(8.0);
plate.compatible_lid_ids.push(lid.name.clone());

let field = labware_type("plate").and_then(|t| t.field("height_mm")).unwrap();
assert_eq!(field.label, "Height (mm)");
println!("{}", field.measurement);
```

The lid’s height describes the lid on its own. Use `lidded_height_mm` on the plate for the overall height with the lid seated.

The structs are `#[non_exhaustive]`: build them with `new` or from JSON. Also included: modules of known values such
as `well_opening_shapes`, `REFERENCE_POINTS`, constants such as `FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `SCHEMAS` for
the JSON Schema text. Fields the crate does not know are kept in `extra`.
