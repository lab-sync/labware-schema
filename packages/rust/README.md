# lab-sync-labware

Serde structs for plates, lids, tubes, tube racks, pipette tips and tip boxes. Your editor shows each field’s meaning and how to measure it.

[labware-db.com](https://labware-db.com) and Lab Sync's software both use the
[labware schema](https://github.com/lab-sync/labware-schema) behind this crate. It is intended as a general, open and
comprehensive labware schema, so that instruments and software across the life sciences can describe labware
consistently. We welcome community contributions: see the
[contribution guide](https://github.com/lab-sync/labware-schema/blob/main/CONTRIBUTING.md).

```rust
use lab_sync_labware::{labware_type, LidDefinition, PlateDefinition};

let mut plate = PlateDefinition::new("example");
plate.height_mm = Some(14.35);
assert_eq!(plate.well_depth_mm, None); // the manufacturer did not publish it

let mut lid = LidDefinition::new("example_lid");
lid.lid_type = Some("loose".to_owned());
lid.height_mm = Some(8.0);
plate.compatible_lid_names.push(lid.name.clone());
plate.reference_lid_name = lid.name.clone();
plate.lidded_height_mm = Some(16.5);
plate.validate_references().unwrap();

let field = labware_type("plate").and_then(|t| t.field("height_mm")).unwrap();
assert_eq!(field.label, "Height (mm)");
println!("{}", field.measurement);
```

Serde checks references on deserialization. Call `validate_references()` on a new or edited record.
A nonempty lid, tube or tip reference must exactly match a name in its corresponding compatibility list.
Leave the reference empty if unknown.

The plate's `reference_lid_name` identifies the lid used for assembled measurements, regardless of list order.
Measure `default_grip_offset_mm` on the loose lid from its own resting plane. Measure the plate's
`default_lid_grip_offset_mm` from the plate's resting plane with that lid seated.

The structs are `#[non_exhaustive]`: build them with `new` or from JSON. Also included: modules of known values such
as `well_opening_shapes`, `REFERENCE_POINTS`, constants such as `FOOTPRINT_LENGTH_MM`, `WELL_GRIDS`, and `SCHEMAS` for
the JSON Schema text. Fields the crate does not know are kept in `extra`.
