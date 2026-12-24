"""The reference pages: one per labware type, plus vocabularies and reference points."""

from __future__ import annotations

from .drawings import drawings
from .model import Field, LabwareType, Model
from .text import NOTICE

KINDS = {
    "string": "text",
    "integer": "whole number",
    "number": "number",
    "boolean": "yes/no",
    "list": "list of text",
    "url": "web address",
}
UNITS = {"mm": "millimeters", "um": "micrometers", "uL": "microliters", "C": "degrees Celsius", "g": "grams"}


def _missing(f: Field) -> str:
    if f.key == "name":
        return "Required."
    if f.nullable:
        return "`null` when not published."
    if f.kind == "list":
        return "Empty list when left out."
    return "Empty text when left out." if f.default == "" else f"`{str(f.default).lower()}` when left out."


def _field(f: Field, figures: list[str], model: Model) -> list[str]:
    kind = KINDS[f.kind] + (f" in {UNITS[f.unit]}" if f.unit else "")
    out = [f"### {f.label}", "", f"`{f.key}` · {kind} · {_missing(f)}", "", f.description, ""]
    if f.measurement:
        out += [f"**Measured:** {f.measurement}", ""]
    if f.not_to_confuse:
        out += [f"**Careful:** {f.not_to_confuse}", ""]
    if f.standard:
        out += [f"**Standard:** {f.standard}.", ""]
    if f.vocabulary:
        values = next(v.values for v in model.vocabularies if v.name == f.vocabulary)
        out += [f"**Known values** (others are allowed): [see definitions](vocabularies.md#{f.vocabulary})", ""]
        out += [", ".join(f"`{x.value}`" for x in values), ""]
    if figures:
        out += [f"**Drawings:** {', '.join(figures)}", ""]
    return out


def _page(t: LabwareType, model: Model) -> dict[str, str]:
    figures = drawings(t)
    out = [f"<!-- {NOTICE} -->", "", f"# {t.title_plural}", "", t.description, ""]
    out += [
        "The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane."
    ]
    out += ["", "## Drawings", ""]
    links: dict[str, list[str]] = {}
    for i, d in enumerate(figures, 1):
        out += [
            f'<a id="drawing-{i}"></a>',
            "",
            f"**Drawing {i}. {d.title}**",
            "",
            f"![{d.title}](drawings/{d.name}.svg)",
            "",
        ]
        for key in d.keys:
            links.setdefault(key, []).append(f"[{i}](#drawing-{i})")
    fields = (*t.record_fields, *t.fields)
    for group in dict.fromkeys(f.group for f in fields):
        out += [f"## {group}", ""]
        for f in fields:
            if f.group == group:
                out += _field(f, links.get(f.key, []), model)
    files = {f"docs/drawings/{d.name}.svg": d.svg() for d in figures}
    return {**files, f"docs/{t.slug}.md": "\n".join(out).rstrip() + "\n"}


def _vocabularies(model: Model) -> str:
    out = [f"<!-- {NOTICE} -->", "", "# Known values", ""]
    out += [
        "These are the values the categorical fields normally hold. A record with another value is still valid.",
        "",
    ]
    for v in model.vocabularies:
        users = [
            f"[{t.title}: {f.label}]({t.slug}.md)" for t in model.types for f in t.fields if f.vocabulary == v.name
        ]
        family = any(x.family for x in v.values)
        out += [f"## {v.name}", "", f"{v.description} Used by {', '.join(users)}.", ""]
        out += ["| Value | Family | Meaning |", "|---|---|---|"] if family else ["| Value | Meaning |", "|---|---|"]
        out += [f"| `{x.value}` | {x.family + ' | ' if family else ''}{x.description} |" for x in v.values]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def _points(model: Model) -> str:
    out = [f"<!-- {NOTICE} -->", "", "# Reference points", ""]
    out += [
        (
            "The planes, edges and centers that measurements run between. Viewed from above, A1 is at the back left:"
            " X runs right as column numbers increase, Y runs from the back (row A) to the front, and Z runs up."
        ),
        "",
        "| Name | Meaning | Used by |",
        "|---|---|---|",
    ]
    for name, meaning in model.points.items():
        users = sorted(
            {f.label.split(" (")[0] for t in model.types for f in t.fields if name in (f.measured_from, f.measured_to)}
        )
        out.append(f"| `{name}` | {meaning} | {', '.join(users)} |")
    return "\n".join(out) + "\n"


def _index(model: Model) -> str:
    out = [f"<!-- {NOTICE} -->", "", "# Field reference", ""]
    out += [
        "What every field means and how it is measured, with drawings.",
        "",
        "| Page | Covers | Fields |",
        "|---|---|---|",
    ]
    out += [
        f"| [{t.title_plural}]({t.slug}.md) | {t.description} | {len(t.fields) + len(t.record_fields)} |"
        for t in model.types
    ]
    out += [
        "",
        "- [Known values](vocabularies.md): well opening shapes, skirt types, cap types and so on.",
        "- [Reference points](reference-points.md): the planes and edges that measurements run between.",
        "",
        "## Rules that apply everywhere",
        "",
        '- **`null` means the manufacturer did not publish the value.** It is not zero, and not "no".',
        "- **0 means there is none**, such as a flange height of 0 on a plate with no flange.",
        "- **Measure each item on its own** unless the field specifies an assembly. Measure loose lids open side down.",
        "- **Volumes are full to the brim** unless the field specifies a nominal, working or dead volume.",
        "- **Heights start at the resting plane**, the surface the item stands on.",
        "- **X runs along the columns' numbering (length), Y along the rows' lettering (width).**",
    ]
    return "\n".join(out) + "\n"


def files(model: Model) -> dict[str, str]:
    """Generated files, relative to the repository root."""
    out = {
        "docs/README.md": _index(model),
        "docs/vocabularies.md": _vocabularies(model),
        "docs/reference-points.md": _points(model),
    }
    for t in model.types:
        out |= _page(t, model)
    return out
