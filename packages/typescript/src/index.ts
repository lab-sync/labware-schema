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

/** A complete definition: `record` with every field it leaves out set to its default. Checks nothing. */
export function withDefaults<T extends LabwareTypeSlug>(
  slug: T,
  record: Partial<DefinitionByType[T]> & { name: string },
): DefinitionByType[T] {
  const type = LABWARE_TYPES.find((t) => t.slug === slug);
  if (!type) throw new Error(`Unknown labware type: ${slug}`);
  const defaults = type.fields.map((f) => [f.key, Array.isArray(f.default) ? [...f.default] : f.default]);
  const given = Object.entries(record).filter(([, value]) => value !== undefined);
  return Object.fromEntries([["description", ""], ...defaults, ...given]) as DefinitionByType[T];
}
