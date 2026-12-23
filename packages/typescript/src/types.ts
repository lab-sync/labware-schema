/** How a field's value is typed. `list` is a list of strings; `url` is a string. */
export type FieldKind = "string" | "integer" | "number" | "boolean" | "list" | "url";

/** One field of a labware type. */
export interface LabwareField {
  /** Name in a record, such as `height_mm`. */
  readonly key: string;
  /** Name shown to people, such as `Height (mm)`. Never changes: some apps store values under it. */
  readonly label: string;
  /** Heading the field is shown under. */
  readonly group: string;
  readonly kind: FieldKind;
  /** `mm`, `um`, `uL`, `C` or empty. */
  readonly unit: string;
  /** Whether `null` is allowed. It means the manufacturer did not publish the value. */
  readonly nullable: boolean;
  /** Value when a record leaves the field out. */
  readonly default: string | boolean | null | readonly string[];
  /** Typical value a form may offer. Never applied to stored data. */
  readonly suggested: string;
  /** Whether a drawing may stand in its own value for a missing one, and must then say so. */
  readonly inferable: boolean;
  /** Name in `VOCABULARIES` of the known values, or empty. */
  readonly vocabulary: string;
  /** What the field is. */
  readonly description: string;
  /** How it is measured, or empty. */
  readonly measurement: string;
  /** Where the measurement starts, a name in `REFERENCE_POINTS`. */
  readonly measuredFrom: string;
  /** Where the measurement ends. */
  readonly measuredTo: string;
  /** What the field is not, when another is easily mistaken for it. */
  readonly notToConfuse: string;
  /** The ANSI/SLAS section that defines the same thing, or empty. */
  readonly standard: string;
}

/** One labware type and its fields. `name` and `description`, which every record has, are not listed. */
export interface LabwareType {
  readonly slug: import("./models.js").LabwareTypeSlug;
  readonly title: string;
  readonly titlePlural: string;
  readonly description: string;
  readonly aliases: readonly string[];
  readonly detectFields: readonly string[];
  readonly defaultColumns: readonly string[];
  readonly fields: readonly LabwareField[];
}

/** One known value of a categorical field. */
export interface VocabularyValue {
  readonly value: string;
  readonly description: string;
  /** For bottom shapes, the geometry shared by several names, such as `conical`. */
  readonly family?: string;
  /** For a patterned reservoir floor, the total number of pyramids or troughs. */
  readonly featureCount?: number;
  readonly featureLayout?: "grid" | "row" | "column";
}

/** The layout of a common well count. `standard` is true where ANSI/SLAS sets the pitch. */
export interface WellGrid {
  readonly wells: number;
  readonly rows: number;
  readonly columns: number;
  readonly pitchMm: number | null;
  readonly standard: boolean;
  readonly labwareFormat: string | null;
}
