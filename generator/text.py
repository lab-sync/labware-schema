"""Small text helpers shared by the emitters."""

from __future__ import annotations

import json
import re
import textwrap

NOTICE = "Generated from schema/ by `python -m generator build`. Do not edit."


def js(value: object) -> str:
    """A JSON literal, which is also a valid string literal in Python, TypeScript, C# and Rust for plain text."""
    return json.dumps(value, ensure_ascii=False)


def wrap(text: str, prefix: str, width: int = 110) -> list[str]:
    """Wrap one paragraph, starting each line with ``prefix``."""
    return textwrap.wrap(
        text, width, initial_indent=prefix, subsequent_indent=prefix, break_long_words=False, break_on_hyphens=False
    )


def pascal(name: str) -> str:
    """``well_depth_mm`` -> ``WellDepthMm``; ``has_2d_barcode`` -> ``Has2dBarcode``."""
    return "".join(p[:1].upper() + p[1:] for p in re.split(r"[^A-Za-z0-9]+", name) if p)


def constant(name: str) -> str:
    """``semi-skirted`` -> ``SEMI_SKIRTED``; ``HighBase`` -> ``HIGH_BASE``; ``1-Piece-Base`` -> ``_1_PIECE_BASE``."""
    text = re.sub(r"(?<=[a-z])(?=[A-Z])", "_", name)
    return leading_digit(re.sub(r"[^A-Za-z0-9]+", "_", text).upper())


def leading_digit(name: str) -> str:
    """Make a name that starts with a digit a legal identifier."""
    return f"_{name}" if name[0].isdigit() else name


def singular(vocabulary: str) -> str:
    """``well_opening_shapes`` -> ``well_opening_shape``."""
    return vocabulary.removesuffix("s")
