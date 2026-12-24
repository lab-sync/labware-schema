"""The Rust crate: serde structs and the data tables."""

from __future__ import annotations

from .model import Field, LabwareType, Model
from .text import NOTICE, constant, js, wrap

TYPES = {"string": "String", "url": "String", "integer": "u32", "number": "f64", "boolean": "bool"}


def _doc(paragraphs: list[str], indent: str = "", mark: str = "///") -> list[str]:
    out: list[str] = []
    for i, text in enumerate(paragraphs):
        if i:
            out.append(f"{indent}{mark}")
        out += wrap(text, f"{indent}{mark} ", 100)
    return out


def _type(f: Field) -> str:
    if f.kind == "list":
        return "Vec<String>"
    return f"Option<{TYPES[f.kind]}>" if f.nullable else TYPES[f.kind]


def _default(f: Field) -> str:
    if f.kind == "list":
        return "Vec::new()"
    if f.nullable:
        return "None"
    if f.kind == "boolean":
        return js(f.default)
    return f"{js(f.default)}.to_owned()" if f.default else "String::new()"


def _struct(t: LabwareType, record_fields: tuple[Field, ...]) -> list[str]:
    derive = "Serialize" if t.references else "Serialize, Deserialize"
    out = [
        *_doc([t.description]),
        f"#[derive(Debug, Clone, PartialEq, {derive})]",
        "#[non_exhaustive]",
        f"pub struct {t.class_name} {{",
    ]
    fields = (*record_fields, *t.fields)
    for f in fields:
        out += _doc(f.doc, "    ")
        if f.default not in (None, "", False, []):
            out.append(f'    #[serde(default = "default_{t.slug}_{f.key}")]')
        elif f.kind == "integer":
            out.append('    #[serde(default, deserialize_with = "whole_number")]')
        elif f.key != "name":
            out.append("    #[serde(default)]")
        out.append(f"    pub {f.key}: {_type(f)},")
    out += [
        "    /// Fields the schema does not know. They are kept, and written back out.",
        "    #[serde(flatten)]",
        "    pub extra: BTreeMap<String, Value>,",
        "}",
    ]
    if t.references:
        out = ["checked_definition! {", *out, "}"]
    out += [
        "",
        f"impl {t.class_name} {{",
        "    /// A definition with a name and nothing else known.",
        "    pub fn new(name: impl Into<String>) -> Self {",
        "        Self {",
        "            name: name.into(),",
        *(f"            {f.key}: {_default(f)}," for f in fields if f.key != "name"),
        "            extra: BTreeMap::new(),",
        "        }",
        "    }",
    ]
    if t.references:
        out += [
            "",
            "    /// Check reference names after editing. Deserialization runs this check automatically.",
            "    pub fn validate_references(&self) -> Result<(), &'static str> {",
        ]
        for key, names in t.references:
            out += [
                f"        if !self.{key}.is_empty() && !self.{names}.contains(&self.{key}) {{",
                f'            return Err("{key} must be listed in {names}");',
                "        }",
            ]
        out += ["        Ok(())", "    }"]
    out += ["}", ""]
    for f in fields:
        if f.default not in (None, "", False, []):
            out += [f"fn default_{t.slug}_{f.key}() -> {_type(f)} {{", f"    {_default(f)}", "}", ""]
    return out


def models(model: Model) -> str:
    """``models.rs``."""
    out = [
        "//! Labware definitions.",
        "//!",
        f"//! {NOTICE}",
        "",
        "use std::collections::BTreeMap;",
        "",
        "use serde::{Deserialize, Deserializer, Serialize};",
        "use serde_json::Value;",
        "",
        "/// JSON has one kind of number, so 8.0 is as much a count as 8.",
        "fn whole_number<'de, D: Deserializer<'de>>(deserializer: D) -> Result<Option<u32>, D::Error> {",
        "    match Option::<f64>::deserialize(deserializer)? {",
        "        None => Ok(None),",
        "        Some(n) if n.fract() == 0.0 && (0.0..=f64::from(u32::MAX)).contains(&n) => Ok(Some(n as u32)),",
        '        Some(n) => Err(serde::de::Error::custom(format!("{n} is not a whole number from 0 to {}", u32::MAX))),',
        "    }",
        "}",
        "",
    ]
    for t in model.types:
        out += _struct(t, t.record_fields)
    return "\n".join(out[:-1]) + "\n"


def _table_field(f: Field) -> list[str]:
    if f.kind == "list":
        default = "DefaultValue::EmptyList"
    elif f.default is None:
        default = "DefaultValue::Null"
    else:
        default = f"DefaultValue::{'Bool' if f.kind == 'boolean' else 'Text'}({js(f.default)})"
    kind = {"url": "Url", "list": "List"}.get(f.kind, f.kind.capitalize())
    pairs = {
        "key": js(f.key),
        "label": js(f.label),
        "group": js(f.group),
        "kind": f"FieldKind::{kind}",
        "unit": js(f.unit),
        "nullable": js(f.nullable),
        "default": default,
        "suggested": js(f.suggested),
        "inferable": js(f.inferable),
        "vocabulary": js(f.vocabulary),
        "description": js(f.description),
        "measurement": js(f.measurement),
        "measured_from": js(f.measured_from),
        "measured_to": js(f.measured_to),
        "not_to_confuse": js(f.not_to_confuse),
        "standard": js(f.standard),
    }
    return ["    LabwareField {", *(f"        {k}: {v}," for k, v in pairs.items()), "    },"]


def _slice(values: tuple[str, ...]) -> str:
    return f"&[{', '.join(js(v) for v in values)}]"


def tables(model: Model) -> str:
    """``data.rs``."""
    out = [
        "//! The field tables, vocabularies, reference points and constants.",
        "//!",
        f"//! {NOTICE}",
        "",
        "use crate::types::{DefaultValue, FieldKind, LabwareField, LabwareType, VocabularyValue, WellGrid};",
        "",
        "/// Version of the schema these tables were generated from.",
        f"pub const SCHEMA_VERSION: &str = {js(model.version)};",
        "",
    ]
    for t in model.types:
        out.append(f"static {t.slug.upper()}_FIELDS: &[LabwareField] = &[")
        for f in t.fields:
            out += _table_field(f)
        out += ["];", ""]
    out += [
        "/// Every labware type, most specific first: the order to try when detecting a record's type.",
        "pub static LABWARE_TYPES: &[LabwareType] = &[",
    ]
    for t in model.types:
        out += [
            "    LabwareType {",
            f"        slug: {js(t.slug)},",
            f"        title: {js(t.title)},",
            f"        title_plural: {js(t.title_plural)},",
            f"        description: {js(t.description)},",
            f"        aliases: {_slice(t.aliases)},",
            f"        detect_fields: {_slice(t.detect_fields)},",
            f"        default_columns: {_slice(t.default_columns)},",
            f"        fields: {t.slug.upper()}_FIELDS,",
            "    },",
        ]
    out += [
        "];",
        "",
        "/// What each `measured_from` and `measured_to` means, as name and definition.",
        "pub static REFERENCE_POINTS: &[(&str, &str)] = &[",
        *(f"    ({js(k)}, {js(v)})," for k, v in model.points.items()),
        "];",
        "",
    ]
    for v in model.vocabularies:
        out += [*_doc([v.description, "Other values are allowed; these are the known ones."])]
        out += [f"pub mod {v.name} {{", "    use super::VocabularyValue;", ""]
        for x in v.values:
            out += [*_doc([x.description], "    "), f"    pub const {constant(x.value)}: &str = {js(x.value)};"]
        out += ["", "    /// Every known value with its definition.", "    pub static ALL: &[VocabularyValue] = &["]
        for x in v.values:
            out += [
                "        VocabularyValue {",
                *(f"            {k}: {js(a)}," for k, a in vars(x).items()),
                "        },",
            ]
        out += ["    ];", "}", ""]
    for c in model.constants:
        out += [*_doc([f"{c.description} {c.source}."]), f"pub const {c.name.upper()}: f64 = {float(c.value)};", ""]
    out += [*_doc([model.well_grids_description]), "pub static WELL_GRIDS: &[WellGrid] = &["]
    for g in model.well_grids:
        out.append("    WellGrid {")
        for k, v in g.items():
            literal = js(v)
            if k in ("pitch_mm", "labware_format"):
                literal = "None" if v is None else f"Some({float(v) if k == 'pitch_mm' else literal})"
            out.append(f"        {k}: {literal},")
        out.append("    },")
    return "\n".join([*out, "];"]) + "\n"


def files(model: Model) -> dict[str, str]:
    """Generated files, relative to ``packages/rust``."""
    return {"src/models.rs": models(model), "src/data.rs": tables(model)}
