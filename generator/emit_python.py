"""The Python package: Pydantic models and the data tables."""

from __future__ import annotations

from .model import Field, Model
from .text import NOTICE, js, wrap

TYPES = {"string": "str", "url": "str", "integer": "WholeNumber", "number": "Number", "boolean": "YesNo"}


def _literal(value: object) -> str:
    if value is None or isinstance(value, bool):
        return str(value)
    return js(value) if not isinstance(value, list) else "()"


def _docstring(paragraphs: list[str], indent: str) -> list[str]:
    lines: list[str] = []
    for i, text in enumerate(paragraphs):
        safe = text.replace("\\", "\\\\").replace('"""', "'''")
        if i:
            lines.append("")
        lines += wrap(safe, indent)
    lines[0] = f'{indent}"""{lines[0].removeprefix(indent)}'
    if len(lines) == 1:
        # A closing quote right after a quoted word would end the string early.
        lines[0] += ' """' if lines[0].endswith('"') else '"""'
    else:
        lines.append(f'{indent}"""')
    return lines


def _attribute(f: Field) -> list[str]:
    if f.kind == "list":
        annotation, default = "list[str]", " = Field(default_factory=list)"
    else:
        annotation = TYPES[f.kind] + (" | None" if f.nullable else "")
        default = "" if f.key == "name" else f" = {_literal(f.default)}"
    return [f"    {f.key}: {annotation}{default}", *_docstring(f.doc, "    "), ""]


def models(model: Model) -> str:
    """``models.py``."""
    out = [
        f'"""Labware definitions as Pydantic models.\n\n{NOTICE}\n"""',
        "",
        "from typing import Self",
        "",
        "from pydantic import BaseModel",
        "from pydantic import ConfigDict",
        "from pydantic import Field",
        "from pydantic import model_validator",
        "",
        "from lab_sync_labware.values import Number",
        "from lab_sync_labware.values import WholeNumber",
        "from lab_sync_labware.values import YesNo",
        "",
        "",
        "class LabwareDefinition(BaseModel):",
        '    """What every labware definition has. A field the schema does not know is kept, not refused."""',
        "",
        '    model_config = ConfigDict(extra="allow", use_attribute_docstrings=True, protected_namespaces=())',
        "",
    ]
    for f in model.types[0].record_fields:
        out += _attribute(f)
    for t in model.types:
        out += ["", f"class {t.class_name}(LabwareDefinition):", *_docstring([t.description], "    "), ""]
        for f in t.fields:
            out += _attribute(f)
        if t.references:
            out += [
                '    @model_validator(mode="after")',
                "    def validate_references(self) -> Self:",
                '        """Check reference names on construction or after editing the record."""',
            ]
            for key, names_key in t.references:
                out += [
                    f"        if self.{key} and self.{key} not in self.{names_key}:",
                    f'            raise ValueError("{key} must be empty or appear in {names_key}")',
                ]
            out += ["        return self", ""]
    names = ", ".join(f"{js(t.slug)}: {t.class_name}" for t in model.types)
    out += [
        "",
        f"DEFINITION_BY_TYPE: dict[str, type[LabwareDefinition]] = {{{names}}}",
        '"""The model for each labware type\'s slug."""',
    ]
    return "\n".join(out) + "\n"


def _entry(name: str, pairs: dict[str, object], indent: str) -> list[str]:
    """A constructor call that leaves out empty values, which are the dataclass defaults."""
    out = [f"{indent}{name}("]
    for key, value in pairs.items():
        if value in ("", 0, ()) and not isinstance(value, bool):
            continue
        literal = value if key == "fields" else _literal(value) if not isinstance(value, tuple) else repr(value)
        out.append(f"{indent}    {key}={literal},")
    return [*out, f"{indent}),"]


def tables(model: Model) -> str:
    """``data.py``."""
    out = [
        f'"""The field tables, vocabularies, reference points and constants.\n\n{NOTICE}\n"""',
        "",
        "from lab_sync_labware.types import LabwareField",
        "from lab_sync_labware.types import LabwareType",
        "from lab_sync_labware.types import VocabularyValue",
        "from lab_sync_labware.types import WellGrid",
        "",
        f"SCHEMA_VERSION = {js(model.version)}",
        '"""Version of the schema these tables were generated from."""',
        "",
    ]
    for t in model.types:
        out.append(f"_{t.slug.upper()}_FIELDS = (")
        for f in t.fields:
            pairs = {
                "key": f.key,
                "label": f.label,
                "group": f.group,
                "kind": f.kind,
                "unit": f.unit,
                "nullable": f.nullable,
                "default": f.default if f.kind != "list" else (),
                "suggested": f.suggested,
                "inferable": f.inferable,
                "vocabulary": f.vocabulary,
                "description": f.description,
                "measurement": f.measurement,
                "measured_from": f.measured_from,
                "measured_to": f.measured_to,
                "not_to_confuse": f.not_to_confuse,
                "standard": f.standard,
            }
            body = _entry("LabwareField", pairs, "    ")
            if f.default == "":
                body.insert(-1, '        default="",')
            if f.kind == "list":
                body.insert(-1, "        default=(),")
            out += body
        out += [")", ""]
    out.append("LABWARE_TYPES: tuple[LabwareType, ...] = (")
    for t in model.types:
        pairs = {
            "slug": t.slug,
            "title": t.title,
            "title_plural": t.title_plural,
            "description": t.description,
            "aliases": t.aliases,
            "detect_fields": t.detect_fields,
            "default_columns": t.default_columns,
            "fields": f"_{t.slug.upper()}_FIELDS",
        }
        out += _entry("LabwareType", pairs, "    ")
    out += [
        ")",
        '"""Every labware type, most specific first, which is the order to try when detecting a record\'s type."""',
        "",
        "REFERENCE_POINTS: dict[str, str] = {",
        *(f"    {js(k)}: {js(v)}," for k, v in model.points.items()),
        "}",
        '"""What each ``measured_from`` and ``measured_to`` means."""',
        "",
        "VOCABULARIES: dict[str, tuple[VocabularyValue, ...]] = {",
    ]
    for v in model.vocabularies:
        out.append(f"    {js(v.name)}: (")
        for x in v.values:
            out += _entry("VocabularyValue", vars(x), "        ")
        out.append("    ),")
    out += ["}", '"""Known values of the categorical fields. A record may hold others."""', ""]
    for v in model.vocabularies:
        out += [
            f"{v.name.upper()} = tuple(v.value for v in VOCABULARIES[{js(v.name)}])",
            *_docstring([v.description], ""),
            "",
        ]
    for c in model.constants:
        out += [f"{c.name.upper()} = {c.value}", *_docstring([f"{c.description} {c.source}."], ""), ""]
    out.append("WELL_GRIDS: tuple[WellGrid, ...] = (")
    for g in model.well_grids:
        out.append(f"    WellGrid({', '.join(f'{k}={_literal(v)}' for k, v in g.items())}),")
    out += [")", *_docstring([model.well_grids_description], "")]
    return "\n".join(out) + "\n"


def files(model: Model) -> dict[str, str]:
    """Generated files, relative to ``packages/python``."""
    return {"src/lab_sync_labware/models.py": models(model), "src/lab_sync_labware/data.py": tables(model)}
