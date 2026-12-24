//! Definitions of plates, lids, tubes, tube racks, pipette tips and tip boxes from one shared schema.
//!
//! ```
//! use lab_sync_labware::{labware_type, PlateDefinition};
//!
//! let plate: PlateDefinition = serde_json::from_str(r#"{"name": "example", "height_mm": 14.35}"#)?;
//! assert_eq!(plate.height_mm, Some(14.35));
//! assert_eq!(plate.well_depth_mm, None); // not published
//!
//! let field = labware_type("plate").and_then(|t| t.field("height_mm")).unwrap();
//! println!("{}: {}", field.label, field.measurement);
//! # Ok::<(), serde_json::Error>(())
//! ```

// Reuse the same fields and serde defaults to read the entire record before
// checking references, regardless of the order of keys in the input.
macro_rules! checked_definition {
    ($(#[$attr:meta])* pub struct $name:ident { $($fields:tt)* }) => {
        $(#[$attr])*
        pub struct $name { $($fields)* }

        impl<'de> serde::Deserialize<'de> for $name {
            fn deserialize<D: serde::Deserializer<'de>>(deserializer: D) -> Result<Self, D::Error> {
                type Definition = $name;
                #[derive(serde::Deserialize)]
                #[serde(remote = "Definition")]
                struct Fields { $($fields)* }

                let record = Fields::deserialize(deserializer)?;
                record.validate_references().map_err(serde::de::Error::custom)?;
                Ok(record)
            }
        }
    };
}

mod data;
mod models;
mod types;

pub use data::*;
pub use models::*;
pub use types::*;

/// The labware type called `slug`, by its own name or an alias.
pub fn labware_type(slug: &str) -> Option<&'static LabwareType> {
    let wanted = slug.trim().to_lowercase();
    LABWARE_TYPES
        .iter()
        .find(|t| t.slug == wanted || t.aliases.contains(&wanted.as_str()))
}

/// The schema files this crate was generated from, as file name and text.
pub static SCHEMAS: &[(&str, &str)] = &[
    ("common.schema.json", include_str!("../schema/common.schema.json")),
    ("plate.schema.json", include_str!("../schema/plate.schema.json")),
    ("lid.schema.json", include_str!("../schema/lid.schema.json")),
    ("tube.schema.json", include_str!("../schema/tube.schema.json")),
    ("tube_rack.schema.json", include_str!("../schema/tube_rack.schema.json")),
    ("pipette_tip.schema.json", include_str!("../schema/pipette_tip.schema.json")),
    ("pipette_tip_box.schema.json", include_str!("../schema/pipette_tip_box.schema.json")),
    ("reference-points.json", include_str!("../schema/reference-points.json")),
    ("vocabularies.json", include_str!("../schema/vocabularies.json")),
    ("constants.json", include_str!("../schema/constants.json")),
];
