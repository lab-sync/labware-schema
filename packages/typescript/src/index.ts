import { LABWARE_TYPES } from "./data.js";
import type { DefinitionByType, LabwareTypeSlug } from "./models.js";
import type { LabwareType } from "./types.js";

export * from "./data.js";
export type * from "./models.js";
export type * from "./types.js";

/** The labware type called `slug`, by its own name or an alias. */
export function labwareType(slug: string): LabwareType | undefined {
  const wanted = slug.trim().toLowerCase();
  return LABWARE_TYPES.find((t) => t.slug === wanted || t.aliases.includes(wanted));
}

function requireType(slug: LabwareTypeSlug): LabwareType {
  const type = LABWARE_TYPES.find((t) => t.slug === slug);
  if (!type) throw new Error(`Unknown labware type: ${slug}`);
  return type;
}

function checkReferences(type: LabwareType, record: object): void {
  const values = record as Record<string, unknown>;
  for (const [key, listKey] of type.references) {
    const value = values[key];
    if (value === undefined || value === "") continue;
    const names = values[listKey];
    if (typeof value !== "string" || !Array.isArray(names) || !names.includes(value)) {
      throw new Error(`${type.slug}.${key} must be empty or match a name in ${listKey}`);
    }
  }
}

/** Throw if a nonempty reference does not match a compatible name. Call after editing a record. */
export function validateReferences<T extends LabwareTypeSlug>(slug: T, record: Partial<DefinitionByType[T]>): void {
  checkReferences(requireType(slug), record);
}

/** Fill omitted fields with defaults and check references. Use the JSON Schema to validate field types. */
export function withDefaults<T extends LabwareTypeSlug>(
  slug: T,
  record: Partial<DefinitionByType[T]> & { name: string },
): DefinitionByType[T] {
  const type = requireType(slug);
  const defaults = type.fields.map((f) => [f.key, Array.isArray(f.default) ? [...f.default] : f.default]);
  const given = Object.entries(record).filter(([, value]) => value !== undefined);
  const result = Object.fromEntries([["description", ""], ...defaults, ...given]) as DefinitionByType[T];
  checkReferences(type, result);
  return result;
}
export * from "./drawing.js";
