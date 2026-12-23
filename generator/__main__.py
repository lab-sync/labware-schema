"""``python -m generator build`` writes the generated files; ``check`` fails if any is missing or stale."""

from __future__ import annotations

import argparse
import sys

from . import emit_csharp
from . import emit_python
from . import emit_rust
from . import emit_typescript
from .model import ROOT
from .model import SCHEMA_DIR
from .model import Model
from .model import SchemaError
from .model import load

EMITTERS = {"python": emit_python, "typescript": emit_typescript, "csharp": emit_csharp, "rust": emit_rust}
SCHEMA_COPIES = {
    "python": "src/lab_sync_labware/schema",
    "typescript": "schema",
    "csharp": "schema",
    "rust": "schema",
}


def outputs(model: Model) -> dict[str, str]:
    """Every generated file, by path from the repository root."""
    out: dict[str, str] = {}
    schemas = {p.name: p.read_text(encoding="utf-8") for p in sorted(SCHEMA_DIR.glob("*.json"))}
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    for language, emitter in EMITTERS.items():
        base = f"packages/{language}"
        out |= {f"{base}/{name}": text for name, text in emitter.files(model).items()}
        out |= {f"{base}/{SCHEMA_COPIES[language]}/{name}": s for name, s in schemas.items() if name != "meta.schema.json"}
        out[f"{base}/LICENSE"] = license_text
    return out


def main(argv: list[str] | None = None) -> int:
    """Run the command line."""
    parser = argparse.ArgumentParser(prog="generator", description=__doc__)
    parser.add_argument("command", choices=("build", "check"))
    args = parser.parse_args(argv)
    try:
        model = load()
    except SchemaError as e:
        print(f"schema/ has problems:\n{e}", file=sys.stderr)
        return 1
    stale = []
    for name, text in outputs(model).items():
        path = ROOT / name
        if path.exists() and path.read_text(encoding="utf-8") == text:
            continue
        stale.append(name)
        if args.command == "build":
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    if args.command == "check" and stale:
        print("Out of date, run `python -m generator build`:\n" + "\n".join(stale), file=sys.stderr)
        return 1
    print(f"{len(stale)} written" if args.command == "build" else "Everything is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
