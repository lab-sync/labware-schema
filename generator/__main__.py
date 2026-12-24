"""Build the packages and reference pages from ``schema/``.

build           write every generated file
check           fail if any generated file is missing, stale or left over
compat DIR      fail if VERSION is too low for what changed since the release checked out in DIR
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from . import compat, emit_csharp, emit_docs, emit_python, emit_rust, emit_typescript
from .model import ROOT, SCHEMA_DIR, Model, SchemaError, load

EMITTERS = {"python": emit_python, "typescript": emit_typescript, "csharp": emit_csharp, "rust": emit_rust}
SCHEMA_COPIES = {
    "python": "packages/python/src/lab_sync_labware/schema",
    "typescript": "packages/typescript/schema",
    "csharp": "packages/csharp/schema",
    "rust": "packages/rust/schema",
}
VERSIONED = {
    "packages/python/pyproject.toml": (r'(?m)^version = "[^"]*"', 'version = "{}"', 1),
    "packages/typescript/package.json": (r'"version": "[^"]*"', '"version": "{}"', 1),
    "packages/typescript/package-lock.json": (r'"version": "[^"]*"', '"version": "{}"', 2),
    "packages/csharp/src/LabSync.Labware/LabSync.Labware.csproj": (
        r"<Version>[^<]*</Version>",
        "<Version>{}</Version>",
        1,
    ),
    "packages/rust/Cargo.toml": (r'(?m)^version = "[^"]*"', 'version = "{}"', 1),
}
"""Hand-written files that carry the version: what to look for, what to write, and how many times from the top."""
ONLY_GENERATED = (*SCHEMA_COPIES.values(), "docs")
"""Directories with nothing but generated files, where a leftover is a mistake."""


def outputs(model: Model) -> dict[str, str]:
    """Every generated file, by path from the repository root."""
    out = emit_docs.files(model)
    schemas = {p.name: p.read_text(encoding="utf-8") for p in sorted(SCHEMA_DIR.glob("*.json"))}
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    for language, emitter in EMITTERS.items():
        base = f"packages/{language}"
        out |= {f"{base}/{name}": text for name, text in emitter.files(model).items()}
        out |= {f"{SCHEMA_COPIES[language]}/{name}": s for name, s in schemas.items() if name != "meta.schema.json"}
        out[f"{base}/LICENSE"] = license_text
    for name, (pattern, replacement, count) in VERSIONED.items():
        text = (ROOT / name).read_text(encoding="utf-8")
        out[name], found = re.subn(pattern, replacement.format(model.version), text, count=count)
        if found != count:
            raise ValueError(f"{name}: found {found} of the {count} places that hold the version")
    return out


def sync(model: Model, *, write: bool) -> list[str]:
    """The files that differ from what ``model`` gives, written or deleted when ``write`` is set."""
    wanted = outputs(model)
    stale = []
    for name, text in wanted.items():
        path = ROOT / name
        if path.exists() and path.read_bytes() == text.encode():
            continue
        stale.append(name)
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode())
    for directory in ONLY_GENERATED:
        for path in (ROOT / directory).rglob("*"):
            name = path.relative_to(ROOT).as_posix()
            if path.is_file() and name not in wanted:
                stale.append(name)
                if write:
                    path.unlink()
    return stale


def main(argv: list[str] | None = None) -> int:
    """Run the command line."""
    parser = argparse.ArgumentParser(
        prog="generator", description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("command", choices=("build", "check", "compat"))
    parser.add_argument("directory", nargs="?", type=Path, help="for compat: a checkout of the last release")
    args = parser.parse_args(argv)
    try:
        model = load()
    except SchemaError as e:
        print(f"schema/ has problems:\n{e}", file=sys.stderr)
        return 1
    if args.command == "compat":
        if args.directory is None:
            parser.error("compat needs the directory of the last release")
        good, report = compat.check(load(args.directory / "schema", strict=False), model)
        print(report)
        return 0 if good else 1
    stale = sync(model, write=args.command == "build")
    if args.command == "check" and stale:
        print("Out of date, run `python -m generator build`:\n" + "\n".join(stale), file=sys.stderr)
        return 1
    print(f"{len(stale)} files updated" if args.command == "build" else "Everything is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
