//! The shapes of the data tables.

/// How a field's value is typed.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[non_exhaustive]
pub enum FieldKind {
    String,
    Integer,
    Number,
    Boolean,
    /// A list of strings.
    List,
    /// A string holding a web address.
    Url,
}

/// The value a field has when a record leaves it out.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[non_exhaustive]
pub enum DefaultValue {
    Null,
    Text(&'static str),
    Bool(bool),
    EmptyList,
}

/// One field of a labware type.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[non_exhaustive]
pub struct LabwareField {
    /// Name in a record, such as `height_mm`.
    pub key: &'static str,
    /// Name shown to people, such as `Height (mm)`. Never changes: some apps store values under it.
    pub label: &'static str,
    /// Heading the field is shown under.
    pub group: &'static str,
    pub kind: FieldKind,
    /// `mm`, `um`, `uL`, `C` or empty.
    pub unit: &'static str,
    /// Whether null is allowed. It means the manufacturer did not publish the value.
    pub nullable: bool,
    pub default: DefaultValue,
    /// Typical value a form may offer. Never applied to stored data.
    pub suggested: &'static str,
    /// Whether a drawing may stand in its own value for a missing one, and must then say so.
    pub inferable: bool,
    /// Name of the vocabulary module holding the known values, or empty.
    pub vocabulary: &'static str,
    /// What the field is.
    pub description: &'static str,
    /// How it is measured, or empty.
    pub measurement: &'static str,
    /// Where the measurement starts, a name in `REFERENCE_POINTS`.
    pub measured_from: &'static str,
    /// Where the measurement ends.
    pub measured_to: &'static str,
    /// What the field is not, when another is easily mistaken for it.
    pub not_to_confuse: &'static str,
    /// The ANSI/SLAS section that defines the same thing, or empty.
    pub standard: &'static str,
}

/// One labware type. `name` and `description`, which every record has, are not in `fields`.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[non_exhaustive]
pub struct LabwareType {
    pub slug: &'static str,
    pub title: &'static str,
    pub title_plural: &'static str,
    pub description: &'static str,
    pub aliases: &'static [&'static str],
    /// Fields whose presence identifies the type in a raw record.
    pub detect_fields: &'static [&'static str],
    /// Fields a table shows unless told otherwise.
    pub default_columns: &'static [&'static str],
    pub fields: &'static [LabwareField],
}

impl LabwareType {
    /// The field named `key`.
    pub fn field(&self, key: &str) -> Option<&'static LabwareField> {
        self.fields.iter().find(|f| f.key == key)
    }
}

/// One known value of a categorical field.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
#[non_exhaustive]
pub struct VocabularyValue {
    /// The value as stored.
    pub value: &'static str,
    /// What it means.
    pub description: &'static str,
    /// For bottom shapes, the geometry shared by several names, such as `conical`.
    pub family: &'static str,
    /// For a patterned reservoir floor, the total number of pyramids or troughs; otherwise 0.
    pub feature_count: u32,
    /// `grid`, `row` or `column` for a patterned floor; otherwise empty.
    pub feature_layout: &'static str,
}

/// The layout of a common well count.
#[derive(Debug, Clone, Copy, PartialEq)]
#[non_exhaustive]
pub struct WellGrid {
    pub wells: u32,
    pub rows: u32,
    pub columns: u32,
    /// Center-to-center spacing, or `None` for a single well.
    pub pitch_mm: Option<f64>,
    /// Whether ANSI/SLAS sets the pitch, rather than custom.
    pub standard: bool,
    /// Usual value of the `labware_format` field.
    pub labware_format: Option<&'static str>,
}
