"""How big a version step a schema change needs, compared with an earlier copy of ``schema/``."""

from __future__ import annotations

import re
from dataclasses import replace

from .model import Field, Model

LEVELS = ("none", "patch", "minor", "major")
BREAKING = ("label", "kind", "unit", "nullable", "default", "vocabulary", "measured_from", "measured_to")
"""A consumer's stored data, types or meaning depend on these."""
ADDITIVE = ("group", "suggested", "inferable")


def _fields(old: tuple[Field, ...], new: tuple[Field, ...], where: str) -> list[tuple[str, str]]:
    out = []
    before, after = {f.key: f for f in old}, {f.key: f for f in new}
    out += [("major", f"{where}.{k} was removed") for k in before if k not in after]
    out += [("minor", f"{where}.{k} was added") for k in after if k not in before]
    for key in before.keys() & after.keys():
        a, b = before[key], after[key]
        for level, names in (("major", BREAKING), ("minor", ADDITIVE)):
            for n in names:
                if getattr(a, n) != getattr(b, n):
                    out.append((level, f"{where}.{key}: {n} changed from {getattr(a, n)!r} to {getattr(b, n)!r}"))
        structure = {n: "" for n in (*BREAKING, *ADDITIVE)}
        if replace(a, **structure) != replace(b, **structure):
            out.append(("patch", f"{where}.{key}: wording changed"))
    return out


def changes(old: Model, new: Model) -> list[tuple[str, str]]:
    """Every difference, as the version step it needs and what it is."""
    out = []
    before, after = {t.slug: t for t in old.types}, {t.slug: t for t in new.types}
    out += [("major", f"{s} was removed") for s in before if s not in after]
    out += [("minor", f"{s} was added") for s in after if s not in before]
    for slug in before.keys() & after.keys():
        a, b = before[slug], after[slug]
        out += _fields((*a.record_fields, *a.fields), (*b.record_fields, *b.fields), slug)
        out += [("major", f"{slug}: alias {x!r} was removed") for x in a.aliases if x not in b.aliases]
        out += [("minor", f"{slug}: alias {x!r} was added") for x in b.aliases if x not in a.aliases]
        rest = {"record_fields": (), "fields": (), "aliases": ()}
        if replace(a, **rest) != replace(b, **rest):
            out.append(("minor", f"{slug}: title, detection or default columns changed"))
    for what, x, y in (
        ("vocabulary value", _values(old), _values(new)),
        ("constant", {c.name: c.value for c in old.constants}, {c.name: c.value for c in new.constants}),
        ("well grid", {g["wells"]: g for g in old.well_grids}, {g["wells"]: g for g in new.well_grids}),
    ):
        out += [("major", f"{what} {k} was removed or changed") for k in x if k not in y or x[k] != y[k]]
        out += [("minor", f"{what} {k} was added") for k in y if k not in x]
    if not out and _wording(old) != _wording(new):
        out.append(("patch", "wording changed"))
    return sorted(out, key=lambda c: (-LEVELS.index(c[0]), c[1]))


def _wording(model: Model) -> tuple[object, ...]:
    return model.points, model.vocabularies, model.constants, model.well_grids_description


def _values(model: Model) -> dict[str, tuple[object, ...]]:
    return {
        f"{v.name}/{x.value}": (x.family, x.feature_count, x.feature_layout)
        for v in model.vocabularies
        for x in v.values
    }


def _parse(version: str) -> tuple[int, int, int]:
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version)
    if not match:
        raise ValueError(f"{version!r} is not a major.minor.patch version")
    return int(match[1]), int(match[2]), int(match[3])


def lowest_version(old: str, level: str) -> str:
    """The lowest version allowed after ``old`` for a change of ``level``.

    Before 1.0.0 the minor number plays the major's part, as semantic versioning and Cargo have it.
    """
    major, minor, patch = _parse(old)
    if level == "none":
        return old
    if major == 0:
        return f"0.{minor + 1}.0" if level == "major" else f"0.{minor}.{patch + 1}"
    steps = {"major": (major + 1, 0, 0), "minor": (major, minor + 1, 0), "patch": (major, minor, patch + 1)}
    return ".".join(map(str, steps[level]))


def check(old: Model, new: Model) -> tuple[bool, str]:
    """Whether ``new``'s version is high enough, with a report to print."""
    found = changes(old, new)
    level = found[0][0] if found else "none"
    needed = lowest_version(old.version, level)
    good = _parse(new.version) >= _parse(needed)
    lines = [f"{lv}: {text}" for lv, text in found] or ["The schema has not changed."]
    lines.append(f"Since {old.version} this needs {needed} or later; VERSION says {new.version}.")
    return good, "\n".join(lines)
