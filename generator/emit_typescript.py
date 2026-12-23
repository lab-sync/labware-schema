"""The TypeScript package: interfaces and the data tables."""

from __future__ import annotations

from .model import Field
from .model import Model
from .text import NOTICE
from .text import js
from .text import pascal
from .text import singular
from .text import wrap

TYPES = {"string": "string", "url": "string", "integer": "number", "number": "number", "boolean": "boolean"}


def _doc(paragraphs: list[str], indent: str = "") -> list[str]:
    lines: list[str] = []
    for i, text in enumerate(paragraphs):
        if i:
            lines.append(f"{indent} *")
        lines += wrap(text.replace("*/", "* /"), f"{indent} * ")
    return [f"{indent}/**", *lines, f"{indent} */"]


def _type(f: Field) -> str:
    if f.kind == "list":
        return "string[]"
    base = pascal(singular(f.vocabulary)) if f.vocabulary else TYPES[f.kind]
    return base + (" | null" if f.nullable else "")


def _table_entry(f: Field) -> str:
    return js(
        {
            "key": f.key,
            "label": f.label,
            "group": f.group,
            "kind": f.kind,
            "unit": f.unit,
            "nullable": f.nullable,
            "default": f.default,
            "suggested": f.suggested,
            "inferable": f.inferable,
            "vocabulary": f.vocabulary,
            "description": f.description,
            "measurement": f.measurement,
            "measuredFrom": f.measured_from,
            "measuredTo": f.measured_to,
            "notToConfuse": f.not_to_confuse,
            "standard": f.standard,
        }
    )


def models(model: Model) -> str:
    """``models.ts``."""
    out = [f"// {NOTICE}", ""]
    for v in model.vocabularies:
        members = "\n".join(f"  | {js(x.value)}" for x in v.values)
        out += [
            *_doc([v.description, "Any other text is allowed too; these are the known values."]),
            f"export type {pascal(singular(v.name))} =",
            members,
            "  | (string & {});",
            "",
        ]
    out += [*_doc(["What every labware definition has."]), "export interface LabwareDefinition {"]
    for f in model.types[0].record_fields:
        out += [*_doc(f.doc, "  "), f"  {f.key}: {_type(f)};"]
    out += ["}", ""]
    for t in model.types:
        out += [*_doc([t.description]), f"export interface {t.class_name} extends LabwareDefinition {{"]
        for f in t.fields:
            out += [*_doc(f.doc, "  "), f"  {f.key}: {_type(f)};"]
        out += ["}", ""]
    out += [*_doc(["The definition for each labware type's slug."]), "export interface DefinitionByType {"]
    out += [f"  {t.slug}: {t.class_name};" for t in model.types]
    out += ["}", "", *_doc(["The slug of a labware type."]), "export type LabwareTypeSlug = keyof DefinitionByType;"]
    return "\n".join(out) + "\n"


def tables(model: Model) -> str:
    """``data.ts``."""
    out = [
        f"// {NOTICE}",
        "",
        'import type { LabwareField, LabwareType, VocabularyValue, WellGrid } from "./types.js";',
        "",
        *_doc(["Version of the schema these tables were generated from."]),
        f"export const SCHEMA_VERSION = {js(model.version)};",
        "",
        *_doc(["Every labware type, most specific first: the order to try when detecting a record's type."]),
        "export const LABWARE_TYPES: readonly LabwareType[] = [",
    ]
    for t in model.types:
        out += [
            "  {",
            f"    slug: {js(t.slug)},",
            f"    title: {js(t.title)},",
            f"    titlePlural: {js(t.title_plural)},",
            f"    description: {js(t.description)},",
            f"    aliases: {js(t.aliases)},",
            f"    detectFields: {js(t.detect_fields)},",
            f"    defaultColumns: {js(t.default_columns)},",
            "    fields: [",
            *(f"      {_table_entry(f)}," for f in t.fields),
            "    ] satisfies LabwareField[],",
            "  },",
        ]
    out += [
        "];",
        "",
        *_doc(["What each measuredFrom and measuredTo means."]),
        "export const REFERENCE_POINTS: Readonly<Record<string, string>> = {",
        *(f"  {k}: {js(v)}," for k, v in model.points.items()),
        "};",
        "",
        *_doc(["Known values of the categorical fields. A record may hold others."]),
        "export const VOCABULARIES: Readonly<Record<string, readonly VocabularyValue[]>> = {",
    ]
    for v in model.vocabularies:
        out.append(f"  {v.name}: [")
        for x in v.values:
            entry: dict[str, object] = {"value": x.value, "description": x.description}
            entry |= {"family": x.family} if x.family else {}
            entry |= {"featureCount": x.feature_count, "featureLayout": x.feature_layout} if x.feature_count else {}
            out.append(f"    {js(entry)},")
        out.append("  ],")
    out += ["};", ""]
    for v in model.vocabularies:
        out += [*_doc([v.description]), f"export const {v.name.upper()} = {js([x.value for x in v.values])} as const;", ""]
    for c in model.constants:
        out += [*_doc([f"{c.description} {c.source}."]), f"export const {c.name.upper()} = {c.value};", ""]
    out += [*_doc([model.well_grids_description]), "export const WELL_GRIDS: readonly WellGrid[] = ["]
    names = {"pitch_mm": "pitchMm", "labware_format": "labwareFormat"}
    out += [f"  {js({names.get(k, k): v for k, v in g.items()})}," for g in model.well_grids]
    out.append("];")
    return "\n".join(out) + "\n"


def files(model: Model) -> dict[str, str]:
    """Generated files, relative to ``packages/typescript``."""
    return {"src/models.ts": models(model), "src/data.ts": tables(model)}
