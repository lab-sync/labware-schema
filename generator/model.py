"""Load ``schema/`` into plain objects and refuse anything incomplete or inconsistent."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schema"
TYPE_ORDER = ("plate", "tube", "tube_rack", "pipette_tip_box", "pipette_tip", "lid")
"""Most specific first: a raw record's type is detected by trying them in this order."""
RECORD_KEYS = ("name", "description")
"""On every record, and kept out of the field tables: apps store them on the record itself."""


class SchemaError(Exception):
    """The schema files are incomplete or contradict each other."""


@dataclass(frozen=True)
class Field:
    """One field of a labware type."""

    key: str
    label: str
    group: str
    kind: str
    unit: str
    nullable: bool
    default: Any
    suggested: str
    inferable: bool
    vocabulary: str
    reference_list: str
    description: str
    measurement: str
    measured_from: str
    measured_to: str
    not_to_confuse: str
    standard: str

    @property
    def doc(self) -> list[str]:
        """The field's documentation as paragraphs, in the order every language shows them."""
        parts = [self.description]
        if self.measurement:
            parts.append(f"Measured: {self.measurement}")
        if self.not_to_confuse:
            parts.append(self.not_to_confuse)
        if self.standard:
            parts.append(f"Standard: {self.standard}.")
        return parts


@dataclass(frozen=True)
class LabwareType:
    """A labware type and its fields."""

    slug: str
    title: str
    title_plural: str
    description: str
    aliases: tuple[str, ...]
    detect_fields: tuple[str, ...]
    default_columns: tuple[str, ...]
    record_fields: tuple[Field, ...]
    fields: tuple[Field, ...]

    @property
    def references(self) -> tuple[tuple[str, str], ...]:
        """Each reference field and the list of compatible names it must draw from."""
        return tuple((f.key, f.reference_list) for f in self.fields if f.reference_list)

    @property
    def class_name(self) -> str:
        """``pipette_tip_box`` -> ``PipetteTipBoxDefinition``."""
        return "".join(p.capitalize() for p in self.slug.split("_")) + "Definition"


@dataclass(frozen=True)
class Value:
    """One known value of a categorical field."""

    value: str
    description: str
    family: str = ""


@dataclass(frozen=True)
class Vocabulary:
    """The known values of a categorical field."""

    name: str
    description: str
    values: tuple[Value, ...]


@dataclass(frozen=True)
class Constant:
    """A shared number."""

    name: str
    value: float
    description: str
    source: str


@dataclass(frozen=True)
class Model:
    """Everything under ``schema/``."""

    version: str
    types: tuple[LabwareType, ...]
    points: dict[str, str]
    vocabularies: tuple[Vocabulary, ...]
    constants: tuple[Constant, ...]
    well_grids: tuple[dict[str, Any], ...]
    well_grids_description: str


def _read(directory: Path, name: str) -> dict[str, Any]:
    return json.loads((directory / name).read_text(encoding="utf-8"))


def _field(key: str, spec: dict[str, Any]) -> Field:
    declared = spec["type"]
    nullable = isinstance(declared, list)
    base = declared[0] if nullable else declared
    kind = "list" if base == "array" else "url" if spec.get("format") == "uri" else base
    return Field(
        key=key,
        label=spec["x-label"],
        group=spec["x-group"],
        kind=kind,
        unit=spec.get("x-unit", ""),
        nullable=nullable,
        default=spec.get("default"),
        suggested=spec.get("x-suggested", ""),
        inferable=spec.get("x-inferable", False),
        vocabulary=spec.get("x-vocabulary", ""),
        reference_list=spec.get("x-reference-list", ""),
        description=spec["description"],
        measurement=spec.get("x-measurement", ""),
        measured_from=spec.get("x-from", ""),
        measured_to=spec.get("x-to", ""),
        not_to_confuse=spec.get("x-not", ""),
        standard=spec.get("x-standard", ""),
    )


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def _check(f: Field, where: str, points: dict[str, str], vocabularies: set[str]) -> list[str]:
    """What the meta-schema cannot say about one field."""
    out = []
    if f.unit == "mm" and not f.measured_from:
        out.append(f"{where}: a length needs x-from and x-to")
    out += [
        f"{where}: unknown reference point {p!r}" for p in (f.measured_from, f.measured_to) if p and p not in points
    ]
    if f.vocabulary and f.vocabulary not in vocabularies:
        out.append(f"{where}: unknown vocabulary {f.vocabulary!r}")
    label = _words(f.label.split("(")[0])
    if len(set(_words(f.description)) - set(label)) < 4:
        out.append(f"{where}: the description only repeats the label")
    suffix = {"mm": "_mm", "um": "_um", "uL": "_ul", "C": "_c", "g": "_g"}.get(f.unit)
    if suffix and not f.key.endswith(suffix):
        out.append(f"{where}: the key does not end in {suffix}")
    if f.nullable and f.default is not None:
        out.append(f"{where}: a nullable field defaults to null")
    if f.kind == "list" and f.default != []:
        out.append(f"{where}: a list defaults to an empty list")
    if not f.nullable and f.default is None and f.key != "name":
        out.append(f"{where}: a field that cannot be null needs a default")
    return out


def load(directory: Path = SCHEMA_DIR, *, strict: bool = True) -> Model:
    """Read and check the schema files.

    An earlier release is read with ``strict`` off, since today's rules need not fit it.

    Raises:
        SchemaError: Listing every problem found.
    """
    meta = jsonschema.Draft202012Validator(_read(SCHEMA_DIR, "meta.schema.json") if strict else {})
    common = _read(directory, "common.schema.json")["$defs"]
    points = _read(directory, "reference-points.json")["points"]
    raw_vocabularies = _read(directory, "vocabularies.json")["vocabularies"]
    problems: list[str] = []
    types = []
    for slug in TYPE_ORDER:
        filename = f"{slug}.schema.json"
        if not (directory / filename).is_file():
            if strict:
                raise SchemaError(f"Missing schema for {slug}: {filename}")
            # A previous release may predate this labware type.
            continue
        doc = _read(directory, filename)
        jsonschema.Draft202012Validator.check_schema(doc)
        fields = []
        for key, prop in doc["properties"].items():
            spec = prop
            if "$ref" in prop:
                prefix, _, name = prop["$ref"].rpartition("/")
                if prefix != "common.schema.json#/$defs" or name != key or name not in common:
                    problems.append(f"{slug}.{key}: bad reference {prop['$ref']!r}")
                    continue
                spec = common[name]
            errors = [f"{slug}.{key}: {e.message}" for e in meta.iter_errors(spec)]
            problems += errors
            if not errors:
                fields.append(_field(key, spec))
                problems += _check(fields[-1], f"{slug}.{key}", points, set(raw_vocabularies))
        keys = [f.key for f in fields]
        lists = {f.key for f in fields if f.kind == "list"}
        for f in fields:
            if not f.reference_list:
                continue
            if f.kind != "string" or f.default != "" or f.key in RECORD_KEYS:
                problems.append(f"{slug}.{f.key}: x-reference-list requires a text field defaulting to empty text")
            if f.reference_list not in lists:
                problems.append(
                    f"{slug}.{f.key}: x-reference-list must name a list on this type, got {f.reference_list!r}"
                )
        labels = [f.label for f in fields]
        problems += [f"{slug}: label {x!r} is used twice" for x in sorted({x for x in labels if labels.count(x) > 1})]
        for keyword in ("x-detect-fields", "x-default-columns"):
            problems += [f"{slug}: {keyword} names unknown field {k!r}" for k in doc[keyword] if k not in keys]
        types.append(
            LabwareType(
                slug=slug,
                title=doc["title"],
                title_plural=doc["x-title-plural"],
                description=doc["description"],
                aliases=tuple(doc["x-aliases"]),
                detect_fields=tuple(doc["x-detect-fields"]),
                default_columns=tuple(doc["x-default-columns"]),
                record_fields=tuple(f for f in fields if f.key in RECORD_KEYS),
                fields=tuple(f for f in fields if f.key not in RECORD_KEYS),
            )
        )
    used = {p for t in types for f in t.fields for p in (f.measured_from, f.measured_to)}
    problems += [f"reference point {p!r} is never used" for p in points if p not in used]
    if not strict:
        # Earlier releases embedded reservoir layouts in the known bottom shapes.
        for value in raw_vocabularies["well_bottom_shapes"]["values"]:
            value.pop("feature_count", None)
            value.pop("feature_layout", None)
    vocabularies = tuple(
        Vocabulary(name, v["description"], tuple(Value(**x) for x in v["values"]))
        for name, v in raw_vocabularies.items()
    )
    used_vocabularies = {f.vocabulary for t in types for f in t.fields}
    problems += [f"vocabulary {v.name!r} is never used" for v in vocabularies if v.name not in used_vocabularies]
    if problems and strict:
        raise SchemaError("\n".join(problems))
    constants = _read(directory, "constants.json")
    return Model(
        version=(directory.parent / "VERSION").read_text(encoding="utf-8").strip(),
        types=tuple(types),
        points=points,
        vocabularies=vocabularies,
        constants=tuple(Constant(name=k, **v) for k, v in constants["constants"].items()),
        well_grids=tuple(constants["well_grids"]["grids"]),
        well_grids_description=constants["well_grids"]["description"],
    )
