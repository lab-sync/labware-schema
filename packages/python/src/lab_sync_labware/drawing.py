"""Dimensioned drawings of labware records, to scale.

``draw_labware("plate", record, "cross-section")`` returns one SVG document. A drawing shows what the record says:
every dimension line carries the field's label and the record's own value, in a group marked ``data-field``.

Where the record leaves out a size the drawing needs, a typical one stands in. Its dimension is then drawn in the
note color, with the size it is drawn at and a question mark, in a group that is also marked ``data-assumed``. A
note under the drawing says what the mark means and names the stood-in fields that have no dimension in the view,
and all of them are listed in ``data-assumed`` on the ``<svg>`` element. An optional feature the record says nothing
about (a corner notch, a chimney, a perimeter wall, a flange projection, a lid) is left out without a note. Walls
that have no field of their own are drawn 1 mm thick.

``drawing.ts`` in the TypeScript package is this file line for line, and both give the same text for the same
record. Change them together: the drawings in ``fixtures/drawings`` are compared with both.
"""

from __future__ import annotations

import math
import re
from collections.abc import Mapping
from typing import Any

DRAWING_VIEWS: dict[str, tuple[str, ...]] = {
    "plate": ("top", "front", "side", "cross-section", "well-cross-section", "stacked"),
    "lid": ("top", "cross-section"),
    "tube": ("cross-section",),
    "tube_rack": ("top", "cross-section"),
    "pipette_tip": ("cross-section",),
    "pipette_tip_box": ("top", "cross-section"),
}
"""The views of each labware type. The first is the one to show when there is room for one."""

THEMES: dict[str, dict[str, str]] = {
    "light": {
        "background": "#ffffff",
        "ink": "#1f2937",
        "body": "#e5e7eb",
        "flange": "#cbd5e1",
        "shade": "#9ca3af",
        "cavity": "#ffffff",
        "lid": "#bfdbfe",
        "accent": "#fde68a",
        "dim": "#1d4ed8",
        "ext": "#93c5fd",
        "grey": "#6b7280",
        "note": "#b45309",
    },
    "dark": {
        "background": "#111827",
        "ink": "#e5e7eb",
        "body": "#374151",
        "flange": "#4b5563",
        "shade": "#6b7280",
        "cavity": "#111827",
        "lid": "#1e3a8a",
        "accent": "#92400e",
        "dim": "#93c5fd",
        "ext": "#1e40af",
        "grey": "#9ca3af",
        "note": "#fbbf24",
    },
}
"""Colors by role. Pass one of these names as ``theme``, or a mapping that replaces some colors of the light one."""

_LABELS: dict[str, dict[str, str]] = {}  # filled in at the end of the file

_BOTTOMS = {
    "flat": "flat",
    "conical": "conical",
    "pcr": "conical",
    "v": "conical",
    "pyramid": "conical",
    "patterned": "patterned",
    "spheroid": "spheroid",
    "round": "spheroid",
    "u": "spheroid",
    "c": "filleted_flat",
}
"""How each known bottom shape is drawn in section. Any other shape is drawn flat."""

_PCR_TIP = 0.15  # the radius of the dome at the tip of a PCR well, as a share of the width of its cone
_SIZE = 12.0  # font size, px
_CHAR = 0.56  # width of an average character, as a share of the font size
_LINE = 15.0  # line height of a wrapped label
_SMALL = 26.0  # a dimension shorter than this gets its arrows on the outside
_TAIL = 14.0  # length of an outside arrow's tail
_LANE = 18.0  # between two vertical dimension lines side by side
_WALL = 1.0  # mm, a wall with no field of its own
_NOTCH = 4.0  # mm, the leg of a corner notch seen from above
_SPAN = 440.0  # px, the longest side of an item
_TALL = 420.0  # px, the most height an item is given
_HIGH = 1000.0  # px, the most height a panel is given with its dimensions
_NARROW = 640.0  # px, the least width of a sheet, so that text is the same size in most drawings
_WIDE = 800.0  # px, panels that would make a sheet wider than this go on a new row
_LISTED = 6  # the most assumed fields a sheet names in its note
_CONTROL = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _n(x: float) -> str:
    """A number with at most two decimals, the same in every language: halves round away from zero."""
    k = math.floor(abs(x) * 100 + 0.5)
    whole = k // 100
    frac = k % 100
    text = str(whole)
    if frac != 0:
        text += "." + (str(frac // 10) if frac % 10 == 0 else ("0" if frac < 10 else "") + str(frac))
    return "-" + text if x < 0 and k > 0 else text


def _root(x: float) -> float:
    """The square root of ``x``, by Heron's rule: sums and quotients only, so every language gives the same digits."""
    if x <= 0:
        return 0.0
    r = x if x > 1 else 1.0
    i = 0
    while i < 40:
        r = (r + x / r) / 2
        i += 1
    return r


def _n4(x: float) -> str:
    """A share of 1 with four decimals."""
    k = math.floor(x * 10000 + 0.5)
    return "1" if k >= 10000 else "0." + ("000" + str(k))[-4:]


def _esc(text: str) -> str:
    out = _CONTROL.sub("", text)
    return out.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def _tw(text: str) -> float:
    """The width a label is given when placing it."""
    return len(text) * _SIZE * _CHAR


def _number(v: Any) -> float | None:
    """A number a drawing can use. One that is not finite, or beyond 100 m either way, counts as missing."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    if not -100000 <= v <= 100000:  # also true of a NaN
        return None
    return float(v)


class _Rec:
    """A record, and the fields a typical value stood in for."""

    def __init__(self, slug: str, record: Mapping[str, Any], assume: Mapping[str, Any]) -> None:
        self.slug = slug
        self.record = record
        self.assume = assume
        self.assumed: dict[str, bool] = {}
        self.marked: dict[str, bool] = {}
        """The assumed fields that a dimension shows, with a question mark."""

    def opt(self, key: str) -> float | None:
        """The value, or ``None`` when the record has none. 0 counts as a value."""
        v = _number(self.record.get(key))
        return v if v is not None and v >= 0 else None

    def has(self, key: str) -> bool:
        return self.opt(key) is not None

    def stood(self, key: str) -> bool:
        """Whether a typical value stood in for ``key``."""
        return key in self.assumed

    def stand_in(self, key: str, fallback: float) -> float:
        """Note that ``key`` is missing and give the value drawn in its place."""
        self.assumed[key] = True
        v = _number(self.assume.get(key))
        return v if v is not None and v >= 0 else fallback

    def num(self, key: str, fallback: float) -> float:
        """A size, which has to be more than 0."""
        v = self.opt(key)
        if v is not None and v > 0:
            return v
        v = self.stand_in(key, fallback)
        return v if v > 0 else fallback

    def num0(self, key: str, fallback: float) -> float:
        """A size that may be 0."""
        v = self.opt(key)
        return v if v is not None else self.stand_in(key, fallback)

    def count(self, key: str, fallback: int, most: int) -> int:
        v = self.opt(key)
        if v is not None and v >= 1:
            return min(most, math.floor(v))
        self.assumed[key] = True
        return fallback

    def word(self, key: str) -> str:
        """A categorical value in lower case, or an empty string."""
        v = self.record.get(key)
        return v.strip(" \t\r\n").lower() if isinstance(v, str) else ""

    def kind(self, key: str, fallback: str) -> str:
        v = self.word(key)
        if v != "":
            return v
        self.assumed[key] = True
        return fallback

    def flag(self, key: str) -> bool:
        return self.record.get(key) is True

    def label(self, key: str) -> str:
        return _LABELS[self.slug].get(key, key)

    def value(self, key: str) -> str:
        v = self.opt(key)
        text = _n(v if v is not None else 0.0)
        return text + " µm" if key.endswith("_um") else text


Point = tuple[float, float]
Seg = list[float]
"""A step of an outline: ``[0, x, y]`` is a line to a point, ``[1, x, y, rx, ry, sweep]`` an arc to it."""


def _reversed(start: Point, segs: list[Seg]) -> list[Seg]:
    """The same outline walked from its end back to ``start``."""
    points: list[Point] = [start]
    for g in segs:
        points.append((g[1], g[2]))
    out: list[Seg] = []
    i = len(segs) - 1
    while i >= 0:
        g = segs[i]
        p = points[i]
        if g[0] == 1:
            out.append([1, p[0], p[1], g[3], g[4], 1 - g[5]])
        else:
            out.append([0, p[0], p[1]])
        i -= 1
    return out


def _path(start: Point, segs: list[Seg], closed: bool) -> str:
    d = "M" + _n(start[0]) + " " + _n(start[1])
    for g in segs:
        if g[0] == 1:
            d += " A" + _n(g[3]) + " " + _n(g[4]) + " 0 0 " + _n(g[5]) + " " + _n(g[1]) + " " + _n(g[2])
        else:
            d += " L" + _n(g[1]) + " " + _n(g[2])
    return d + "Z" if closed else d


def _points(start: Point, segs: list[Seg]) -> list[Point]:
    out: list[Point] = [start]
    for g in segs:
        out.append((g[1], g[2]))
    return out


def _wrap(label: str, value: str) -> list[str]:
    """A label on lines of about 14 characters, with the value after it."""
    lines = [""]
    for word in label.split(" "):
        if lines[-1] != "" and len(lines[-1]) + len(word) > 13:
            lines.append("")
        lines[-1] = (lines[-1] + " " + word).strip()
    if value != "":
        if len(lines[-1]) + len(value) <= 15:
            lines[-1] = lines[-1] + " " + value
        else:
            lines.append(value)
    return lines


class _Canvas:
    """One panel of a drawing. Coordinates are pixels, Y down. Dimensions find their own place around the shapes."""

    def __init__(self, rec: _Rec, pal: Mapping[str, str]) -> None:
        self.rec = rec
        self.pal = pal
        self.shapes: list[list[str]] = []  # each the element without its style, then the style
        self.exts: list[str] = []
        self.texts: list[str] = []
        self.dims: list[str] = []
        self.x0 = math.inf
        self.y0 = math.inf
        self.x1 = -math.inf
        self.y1 = -math.inf
        self.top: list[list[Any]] = []
        self.bottom: list[list[Any]] = []
        self.left: list[list[Any]] = []
        self.right: list[list[Any]] = []
        self.caption = ""
        self.scale = 0.0
        """Pixels per mm. A view sets it, so that a dimension can say the size a stood-in field is drawn at."""

    def grow(self, x: float, y: float) -> None:
        self.x0 = min(self.x0, x)
        self.y0 = min(self.y0, y)
        self.x1 = max(self.x1, x)
        self.y1 = max(self.y1, y)

    def _style(self, fill: str, width: float, dash: bool, field: str) -> str:
        out = ' fill="' + ("none" if fill == "none" else self.pal[fill]) + '" stroke="' + self.pal["ink"] + '"'
        out += ' stroke-width="' + _n(width) + '" stroke-linejoin="round"'
        if dash:
            out += ' stroke-dasharray="5 3"'
        if field != "":
            out += ' data-field="' + field + '"'
        return out

    def path(self, start: Point, segs: list[Seg], fill: str = "body", width: float = 1.2, dash: bool = False,
             closed: bool = True, field: str = "") -> None:  # fmt: skip
        """An outline, filled unless ``fill`` is ``none``."""
        for p in _points(start, segs):
            self.grow(p[0], p[1])
        self.shapes.append(['<path d="' + _path(start, segs, closed) + '"', self._style(fill, width, dash, field)])

    def poly(self, pts: list[Point], fill: str = "body", width: float = 1.2, dash: bool = False, closed: bool = True,
             field: str = "") -> None:  # fmt: skip
        segs: list[Seg] = []
        for p in pts[1:]:
            segs.append([0, p[0], p[1]])
        self.path(pts[0], segs, fill, width, dash, closed, field)

    def rect(self, x: float, y: float, w: float, h: float, fill: str = "body", width: float = 1.2,
             dash: bool = False) -> None:  # fmt: skip
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, width, dash)

    def rrect(self, x: float, y: float, w: float, h: float, r: float, fill: str = "body", width: float = 1.2,
              dash: bool = False) -> None:  # fmt: skip
        """A rectangle with rounded corners."""
        r = max(0.0, min(r, w / 2, h / 2))
        if r < 0.5:
            self.rect(x, y, w, h, fill, width, dash)
            return
        self.grow(x, y)
        self.grow(x + w, y + h)
        self.shapes.append(
            [
                '<rect x="' + _n(x) + '" y="' + _n(y) + '" width="' + _n(w) + '" height="' + _n(h) + '" rx="' + _n(r) + '"',
                self._style(fill, width, dash, ""),
            ]
        )  # fmt: skip

    def circle(self, x: float, y: float, r: float, fill: str = "cavity", width: float = 1.0) -> None:
        self.grow(x - r, y - r)
        self.grow(x + r, y + r)
        self.shapes.append(
            ['<circle cx="' + _n(x) + '" cy="' + _n(y) + '" r="' + _n(r) + '"', self._style(fill, width, False, "")]
        )

    def _stroke(self, x1: float, y1: float, x2: float, y2: float, color: str, dash: str) -> list[str]:
        """A thin line: the element without its style, then the style."""
        self.grow(x1, y1)
        self.grow(x2, y2)
        return [
            '<path d="M' + _n(x1) + " " + _n(y1) + " L" + _n(x2) + " " + _n(y2) + '"',
            ' stroke="' + self.pal[color] + '" stroke-width="1" fill="none"'
            + (' stroke-dasharray="' + dash + '"' if dash != "" else ""),
        ]  # fmt: skip

    def _line(self, x1: float, y1: float, x2: float, y2: float, color: str, dash: str) -> str:
        parts = self._stroke(x1, y1, x2, y2, color, dash)
        return parts[0] + parts[1] + "/>"

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str = "grey", dash: str = "") -> None:
        """A thin line."""
        self.shapes.append(self._stroke(x1, y1, x2, y2, color, dash))

    def plane(self, y: float, x1: float, x2: float, text: str = "Resting plane") -> None:
        """The surface an item stands on."""
        self.line(x1, y, x2, y, "grey", "10 4 2 4")
        if text != "":
            self.text(x2, y + 14, text, "end", "grey")

    def _text(self, x: float, y: float, text: str, anchor: str, color: str, bold: bool) -> str:
        w = _tw(text)
        left = x if anchor == "start" else (x - w if anchor == "end" else x - w / 2)
        self.grow(left, y - _SIZE * 0.85)
        self.grow(left + w, y + _SIZE * 0.25)
        weight = ' font-weight="600"' if bold else ""
        return (
            '<text x="' + _n(x) + '" y="' + _n(y) + '" text-anchor="' + anchor + '" fill="' + self.pal[color] + '"'
            + weight + ' stroke="' + self.pal["background"] + '" stroke-width="3" stroke-linejoin="round"'
            + ' paint-order="stroke">' + _esc(text) + "</text>"
        )  # fmt: skip

    def text(self, x: float, y: float, text: str, anchor: str = "middle", color: str = "ink",
             bold: bool = False) -> None:  # fmt: skip
        """Text with its baseline at ``y``."""
        self.texts.append(self._text(x, y, text, anchor, color, bold))

    def _arrow(self, x: float, y: float, dx: int, dy: int, color: str) -> str:
        """An arrow head at a point, pointing in the direction given."""
        a = 8
        b = 3
        points = (
            _n(x) + "," + _n(y) + " " + _n(x - dx * a + dy * b) + "," + _n(y - dy * a + dx * b) + " "
            + _n(x - dx * a - dy * b) + "," + _n(y - dy * a - dx * b)
        )  # fmt: skip
        return '<polygon points="' + points + '" fill="' + self.pal[color] + '"/>'

    # Dimensions. ``h`` and ``v`` wait for a free lane outside the shapes; ``h_at`` and ``v_at`` go where they are told.

    def _typical(self, key: str) -> bool:
        """Whether a dimension of ``key`` shows a typical value: one stood in for it, and the scale is known."""
        return self.scale > 0 and self.rec.stood(key)

    def _shown(self, key: str) -> bool:
        """Whether ``key`` gets a dimension: the record has it, or the drawing can say what stood in for it."""
        return self._typical(key) or self.rec.has(key)

    def _value(self, key: str, span: float) -> str:
        """What a dimension ``span`` px long says after its label: the record's value, or the size drawn and a ``?``."""
        if not self._typical(key):
            return self.rec.value(key)
        um = key.endswith("_um")
        return _n(span / self.scale * (1000 if um else 1)) + (" µm" if um else "") + "?"

    def _group(self, key: str) -> str:
        """The start of a dimension's group. One that shows a typical value is marked, and counted as shown."""
        if not self._typical(key):
            return '<g data-field="' + key + '">'
        self.rec.marked[key] = True
        return '<g data-field="' + key + '" data-assumed="true">'

    def h(self, key: str, x1: float, x2: float, ext1: float, ext2: float, side: str = "top",
          prefer: str = "right") -> None:  # fmt: skip
        """A horizontal dimension above or below the shapes, with extension lines from ``ext1`` and ``ext2``."""
        if self._shown(key) and x2 > x1:
            (self.top if side == "top" else self.bottom).append([key, x1, x2, ext1, ext2, prefer])

    def v(self, key: str, y1: float, y2: float, ext1: float, ext2: float, side: str = "right") -> None:
        """A vertical dimension left or right of the shapes, from ``y1`` (upper) to ``y2`` (lower)."""
        if self._shown(key) and y2 > y1:
            (self.left if side == "left" else self.right).append([key, y1, y2, ext1, ext2])

    def h_at(self, key: str, x1: float, x2: float, y: float, prefer: str = "right") -> None:
        if self._shown(key) and x2 > x1:
            self._h(key, x1, x2, y, None, None, prefer)

    def v_at(self, key: str, y1: float, y2: float, x: float, side: str = "right") -> None:
        if self._shown(key) and y2 > y1:
            self._v(key, y1, y2, x, None, None, side, x + 7 if side == "right" else x - 7, (y1 + y2) / 2)

    def note(self, key: str, x: float, y: float, tx: float, ty: float, anchor: str, value: bool = False,
             span: float = 0.0) -> None:  # fmt: skip
        """A field that is not a distance between two lines, pointed at with a leader.

        With ``value`` the note gives the field's value, which is ``span`` px in the drawing.
        """
        color = "note" if value and self._typical(key) else "dim"
        text = self.rec.label(key) + (" " + self._value(key, span) if value else "")
        out = self._group(key) if color == "note" else '<g data-field="' + key + '">'
        out += self._line(x, y, tx, ty, color, "")
        out += '<circle cx="' + _n(x) + '" cy="' + _n(y) + '" r="2.5" fill="' + self.pal[color] + '"/>'
        out += self._text(tx + (4 if anchor == "start" else -4), ty + 4, text, anchor, color, False)
        self.dims.append(out + "</g>")

    def _h_text(self, key: str, x1: float, x2: float) -> str:
        return self.rec.label(key) + " " + self._value(key, x2 - x1)

    def _h_span(self, key: str, x1: float, x2: float, prefer: str) -> list[float]:
        """The room a horizontal dimension takes along X: from, to, and whether its text sits between the arrows."""
        w = _tw(self._h_text(key, x1, x2))
        small = x2 - x1 < _SMALL
        if not small and w + 10 <= x2 - x1:
            return [x1 - 4, x2 + 4, 1]
        a = x1 - (_TAIL if small else 0)
        b = x2 + (_TAIL if small else 0)
        if prefer == "left":
            return [a - 10 - w, b + 4, 0]
        return [a - 4, b + 10 + w, 0]

    def _h(self, key: str, x1: float, x2: float, y: float, ext1: float | None, ext2: float | None,
           prefer: str) -> None:  # fmt: skip
        text = self._h_text(key, x1, x2)
        span = self._h_span(key, x1, x2, prefer)
        small = x2 - x1 < _SMALL
        # A typical value is drawn in the note color, its extension lines dotted.
        typical = self._typical(key)
        color = "note" if typical else "dim"
        faint = "note" if typical else "ext"
        dots = "1 3" if typical else ""
        if ext1 is not None and ext2 is not None:
            ext = self._group(key)
            for x, e in ((x1, ext1), (x2, ext2)):
                ext += self._line(x, e + (3 if y > e else -3), x, y + (4 if y > e else -4), faint, dots)
            self.exts.append(ext + "</g>")
        a = x1 - (_TAIL if small else 0)
        b = x2 + (_TAIL if small else 0)
        out = self._group(key) + self._line(a, y, b, y, color, "")
        out += self._arrow(x1, y, 1 if small else -1, 0, color) + self._arrow(x2, y, -1 if small else 1, 0, color)
        if span[2] == 1:
            out += self._text((x1 + x2) / 2, y - 5, text, "middle", color, False)
        elif prefer == "left":
            out += self._text(a - 6, y + 4, text, "end", color, False)
        else:
            out += self._text(b + 6, y + 4, text, "start", color, False)
        self.dims.append(out + "</g>")

    def _v_lines(self, key: str, y1: float, y2: float) -> list[str]:
        return _wrap(self.rec.label(key), self._value(key, y2 - y1))

    def _v(self, key: str, y1: float, y2: float, x: float, ext1: float | None, ext2: float | None, side: str,
           tx: float, ty: float) -> None:  # fmt: skip
        """A vertical dimension at ``x`` whose label starts at ``tx`` and is centered on ``ty``."""
        lines = self._v_lines(key, y1, y2)
        small = y2 - y1 < _SMALL
        typical = self._typical(key)
        color = "note" if typical else "dim"
        faint = "note" if typical else "ext"
        dots = "1 3" if typical else ""
        if ext1 is not None and ext2 is not None:
            ext = self._group(key)
            for y, e in ((y1, ext1), (y2, ext2)):
                ext += self._line(e + (3 if x > e else -3), y, x + (4 if x > e else -4), y, faint, dots)
            self.exts.append(ext + "</g>")
        a = y1 - (_TAIL if small else 0)
        b = y2 + (_TAIL if small else 0)
        out = self._group(key) + self._line(x, a, x, b, color, "")
        out += self._arrow(x, y1, 0, 1 if small else -1, color) + self._arrow(x, y2, 0, -1 if small else 1, color)
        at = min(max(ty, y1), y2)
        if abs(tx - x) > 8 or at != ty:
            # The label is not beside its line: a leader joins them.
            out += self._line(x, at, tx - 3 if side == "right" else tx + 3, ty, color, "2 2")
        anchor = "start" if side == "right" else "end"
        for i, text in enumerate(lines):
            out += self._text(tx, ty + 4 + (i - (len(lines) - 1) / 2) * _LINE, text, anchor, color, False)
        self.dims.append(out + "</g>")

    def finish(self) -> None:
        """Give every waiting dimension its place.

        Vertical ones stand close together in lanes, with their labels in one column beyond the last lane. A
        horizontal one takes the nearest lane to the shapes that has room for it and its label.
        """
        gx0 = self.x0
        gy0 = self.y0
        gx1 = self.x1
        gy1 = self.y1
        blocks: list[list[float]] = []  # the room each vertical dimension's label takes: left, top, right, bottom
        for side in ("left", "right"):
            waiting = _shortest_first(self.left if side == "left" else self.right, gy0, gy1, gx0, gx1)
            lanes: list[list[list[float]]] = []
            lane: list[int] = []
            order: list[int] = []
            i = 0
            while i < len(waiting):
                d = waiting[i]
                tail = _TAIL if d[2] - d[1] < _SMALL else 0.0
                k = 0
                while not _lane_free(lanes, k, d[1] - tail, d[2] + tail):
                    k += 1
                lanes[k].append([d[1] - tail, d[2] + tail])
                lane.append(k)
                j = len(order)
                while j > 0 and waiting[order[j - 1]][1] + waiting[order[j - 1]][2] > d[1] + d[2]:
                    j -= 1
                order.insert(j, i)
                i += 1
            wanted: list[float] = []
            heights: list[float] = []
            for i in order:
                wanted.append((waiting[i][1] + waiting[i][2]) / 2)
                heights.append(len(self._v_lines(waiting[i][0], waiting[i][1], waiting[i][2])) * _LINE)
            centers = _spread(wanted, heights)
            sign = 1.0 if side == "right" else -1.0
            edge = gx1 if side == "right" else gx0
            tx = edge + sign * (16 + (len(lanes) - 1) * _LANE + 7)
            for n, i in enumerate(order):
                d = waiting[i]
                width = 0.0
                for text in self._v_lines(d[0], d[1], d[2]):
                    width = max(width, _tw(text))
                blocks.append([min(tx, tx + sign * width), centers[n] - heights[n] / 2, max(tx, tx + sign * width),
                               centers[n] + heights[n] / 2])  # fmt: skip
                self._v(d[0], d[1], d[2], edge + sign * (16 + lane[i] * _LANE), d[3], d[4], side, tx, centers[n])
        for side in ("top", "bottom"):
            lanes = []
            for d in _shortest_first(self.top if side == "top" else self.bottom, gx0, gx1, gy0, gy1):
                span = self._h_span(d[0], d[1], d[2], d[5])
                k = 0
                y = 0.0
                while True:
                    y = gy0 - 16 - k * 26 if side == "top" else gy1 + 26 + k * 26
                    clear = _lane_free(lanes, k, span[0], span[1])
                    for block in blocks:
                        if (
                            span[0] < block[2] + 6
                            and block[0] - 6 < span[1]
                            and y - 18 < block[3]
                            and block[1] < y + 10
                        ):
                            clear = False
                    if clear or k > 12:
                        break
                    k += 1
                lanes[k].append([span[0], span[1]])
                self._h(d[0], d[1], d[2], y, d[3], d[4], d[5])


def _lane_free(lanes: list[list[list[float]]], i: int, lo: float, hi: float) -> bool:
    """Whether lane ``i`` has nothing between ``lo`` and ``hi``. A lane that was never used is added."""
    while len(lanes) <= i:
        lanes.append([])
    for taken in lanes[i]:
        if lo < taken[1] + 6 and taken[0] - 6 < hi:
            return False
    return True


def _shortest_first(dims: list[list[Any]], lo: float, hi: float, ext_lo: float, ext_hi: float) -> list[list[Any]]:
    """Dimensions in the order they take their lanes: a short one goes nearer the shapes than a long one.

    One that ends well outside the shapes, between ``lo`` and ``hi``, is left out: the record gives a position that
    is not on the item. Extension lines start no further out than the shapes reach.
    """
    out: list[list[Any]] = []
    for d in dims:
        if d[1] < lo - 60 or d[2] > hi + 60:
            continue
        d[3] = min(max(d[3], ext_lo), ext_hi)
        d[4] = min(max(d[4], ext_lo), ext_hi)
        j = len(out)
        while j > 0 and out[j - 1][2] - out[j - 1][1] > d[2] - d[1]:
            j -= 1
        out.insert(j, d)
    return out


def _spread(wanted: list[float], heights: list[float]) -> list[float]:
    """Where to center each label of a column: as near as can be to where it is wanted, without touching the next.

    ``wanted`` is in order from the top. Labels that would touch are moved together, as a group around its middle.
    """
    gap = 5.0
    groups: list[list[float]] = []  # first label, how many, height, sum of the tops its labels ask the group to have
    i = 0
    while i < len(wanted):
        cur = [float(i), 1.0, heights[i], wanted[i] - heights[i] / 2]
        while len(groups) > 0:
            prev = groups[len(groups) - 1]
            if prev[3] / prev[1] + prev[2] + gap <= cur[3] / cur[1]:
                break
            groups.pop()
            cur = [prev[0], prev[1] + cur[1], prev[2] + gap + cur[2], prev[3] + cur[3] - cur[1] * (prev[2] + gap)]
        groups.append(cur)
        i += 1
    out: list[float] = []
    for group in groups:
        y = group[3] / group[1]
        k = 0
        while k < group[1]:
            h = heights[math.floor(group[0]) + k]
            out.append(y + h / 2)
            y += h + gap
            k += 1
    return out


def _grouped(shapes: list[list[str]]) -> list[str]:
    """The shapes as elements. Neighbours with the same style share it in a group, which keeps a big grid small."""
    out: list[str] = []
    i = 0
    while i < len(shapes):
        j = i + 1
        while j < len(shapes) and shapes[j][1] == shapes[i][1]:
            j += 1
        if j - i < 3:
            out.append(shapes[i][0] + shapes[i][1] + "/>")
            i += 1
            continue
        out.append("<g" + shapes[i][1] + ">")
        while i < j:
            out.append(shapes[i][0] + "/>")
            i += 1
        out.append("</g>")
    return out


def _sheet(rec: _Rec, pal: Mapping[str, str], view: str, title: str, panels: list[_Canvas], caption: str) -> str:
    """The finished file: the panels in rows, then what was cut and what was assumed."""
    gap = 40.0
    pad = 14.0
    rows: list[list[_Canvas]] = [[]]
    widths: list[float] = [0.0]
    shrink: list[float] = []
    for c in panels:
        c.finish()
        # A record whose sizes make no sense together can ask for a huge panel. It is drawn smaller.
        if c.x1 < c.x0:
            c.grow(0, 0)
        k = min(1.0, 1.5 * _WIDE / max(1.0, c.x1 - c.x0), _HIGH / max(1.0, c.y1 - c.y0))
        shrink.append(k)
        w = (c.x1 - c.x0) * k
        if len(rows[len(rows) - 1]) > 0 and widths[len(rows) - 1] + gap + w > _WIDE:
            rows.append([])
            widths.append(0.0)
        widths[len(rows) - 1] += w + (gap if len(rows[len(rows) - 1]) > 0 else 0.0)
        rows[len(rows) - 1].append(c)
    full = _NARROW
    for w in widths:
        full = max(full, w)
    body: list[str] = []
    y = pad
    n = 0
    i = 0
    while i < len(rows):
        half = 0.0
        under = 0.0
        j = 0
        while j < len(rows[i]):
            c = rows[i][j]
            half = max(half, (c.y1 - c.y0) / 2 * shrink[n + j])
            if c.caption != "":
                under = 24.0
            j += 1
        x = pad + (full - widths[i]) / 2
        for c in rows[i]:
            k = shrink[n]
            move = "translate(" + _n(x - c.x0 * k) + " " + _n(y + half - (c.y0 + c.y1) / 2 * k) + ")"
            body.append('<g transform="' + move + (" scale(" + _n4(k) + ")" if k < 1 else "") + '">')
            body += _grouped(c.shapes)
            body += c.exts
            body += c.texts
            body += c.dims
            if c.caption != "":
                body.append(c._text((c.x0 + c.x1) / 2, c.y1 + 18, c.caption, "middle", "grey", False))
            body.append("</g>")
            x += (c.x1 - c.x0) * k + gap
            n += 1
        y += 2 * half + under + (gap / 2 if i < len(rows) - 1 else 0.0)
        i += 1
    notes = [(caption + " " if caption != "" else "") + "Dimensions in mm."]
    keys = sorted(rec.assumed)
    if len(keys) > 0:
        # The fields a dimension shows explain themselves with their mark. The others are named.
        names: list[str] = []
        more = 0
        for key in keys:
            if rec.marked.get(key) is True:
                continue
            if len(names) < _LISTED:
                names.append(rec.label(key))
            else:
                more += 1
        listed = ", ".join(names) + (" and " + str(more) + " more." if more > 0 else ".")
        if len(names) == len(keys) - more:
            notes.append("Not published, drawn with typical values: " + listed)
        else:
            notes.append(
                "? marks a size that is not published and is drawn with a typical value."
                + (" Also not published: " + listed if len(names) > 0 else "")
            )  # fmt: skip
    room = math.floor(full / (_SIZE * _CHAR))
    lines: list[list[str]] = []
    for n, note in enumerate(notes):
        line = ""
        for word in note.split(" "):
            if line != "" and len(line) + len(word) + 1 > room:
                lines.append([line, "note" if n == 1 else "grey"])
                line = ""
            line = (line + " " + word).strip()
        lines.append([line, "note" if n == 1 else "grey"])
    y += 12
    height = y + len(lines) * _LINE + pad
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + _n(full + 2 * pad) + " " + _n(height)
        + '" width="' + _n(full + 2 * pad) + '" height="' + _n(height)
        + '" font-family="Helvetica, Arial, sans-serif" font-size="' + _n(_SIZE) + '" role="img" data-labware="'
        + rec.slug + '" data-view="' + view + '" data-assumed="' + " ".join(keys) + '">',
        "<title>" + _esc(title) + "</title>",
        '<rect width="' + _n(full + 2 * pad) + '" height="' + _n(height) + '" fill="' + pal["background"] + '"/>',
    ]  # fmt: skip
    out += body
    y += _SIZE
    for item in lines:
        out.append(
            '<text x="' + _n(pad) + '" y="' + _n(y) + '" fill="' + pal[item[1]] + '">' + _esc(item[0]) + "</text>"
        )
        y += _LINE
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


# Shapes shared by several drawings.


def _grip(c: _Canvas, left: float, right: float, y: float) -> None:
    """Inward chevrons touch the two walls at the height a gripper takes hold."""
    for tip, outward in ((left, -1), (right, 1)):
        tail = tip + 12 * outward
        c.poly(
            [(tail, y - 11), (tip, y), (tail, y + 11), (tail, y + 7), (tip + 4 * outward, y), (tail, y - 7)], "shade"
        )
        c.line(tip + 26 * outward, y, tail, y, "grey", "8 3 2 3")


def _chamfered(x0: float, y0: float, x1: float, y1: float, leg: float, nw: bool, ne: bool, se: bool,
               sw: bool) -> list[Point]:  # fmt: skip
    """A rectangle seen from above with some corners cut, clockwise from the back left."""
    pts: list[Point] = []
    if nw:
        pts.append((x0, y0 + leg))
        pts.append((x0 + leg, y0))
    else:
        pts.append((x0, y0))
    if ne:
        pts.append((x1 - leg, y0))
        pts.append((x1, y0 + leg))
    else:
        pts.append((x1, y0))
    if se:
        pts.append((x1, y1 - leg))
        pts.append((x1 - leg, y1))
    else:
        pts.append((x1, y1))
    if sw:
        pts.append((x0 + leg, y1))
        pts.append((x0, y1 - leg))
    else:
        pts.append((x0, y1))
    return pts


def _row_name(index: int) -> str:
    """A, B ... Z, AA, AB ..."""
    out = ""
    k = index
    while True:
        out = chr(65 + k % 26) + out
        k = k // 26 - 1
        if k < 0:
            break
    return out


def _cup(cx: float, top: float, half_top: float, edge: float, half_edge: float, low: float, family: str, n: int,
         fillet: float) -> list[Seg]:  # fmt: skip
    """The inside of a well or tube in section, from its left rim at ``(cx - half_top, top)`` to its right rim.

    The walls run to ``edge``, where the shaped bottom begins, and the bottom reaches down to ``low``. ``fillet`` is
    the radius of the rounding at the bottom: at the corners of a filleted flat one, at the tip of a cone. A cone
    with none ends in a point.
    """
    left = cx - half_edge
    right = cx + half_edge
    segs: list[Seg] = []
    if family == "flat" or low - edge < 0.5:
        segs.append([0, left, low])
        segs.append([0, right, low])
    elif family == "spheroid":
        segs.append([0, left, edge])
        segs.append([1, right, edge, half_edge, low - edge, 0])
    elif family == "filleted_flat":
        f = min(fillet, half_edge, low - edge)
        segs.append([0, left, low - f])
        segs.append([1, left + f, low, f, f, 0])
        segs.append([0, right - f, low])
        segs.append([1, right, low - f, f, f, 0])
    elif family == "patterned":
        segs.append([0, left, edge])
        w = (right - left) / n
        i = 0
        while i < n:
            segs.append([0, left + (i + 0.5) * w, low])
            segs.append([0, left + (i + 1) * w, edge])
            i += 1
    else:
        segs.append([0, left, edge])
        drop = low - edge
        if fillet >= 0.5 and fillet < half_edge and fillet < drop:
            # The walls touch a circle of radius ``fillet`` that rests on ``low``. ``reach`` is how far from the
            # rim they touch it, ``across`` and ``down`` where that is from the circle's center.
            rise = drop - fillet
            span = half_edge * half_edge + rise * rise
            reach = _root(span - fillet * fillet)
            across = fillet * (fillet * half_edge + reach * rise) / span
            down = fillet * (reach * half_edge - fillet * rise) / span
            segs.append([0, cx - across, low - fillet + down])
            segs.append([1, cx + across, low - fillet + down, fillet, fillet, 0])
        else:
            segs.append([0, cx, low])
        segs.append([0, right, edge])
    segs.append([0, cx + half_top, top])
    return segs


class _Grid:
    """Where the wells, holes or tips of an item are, in mm from its back left corner."""

    def __init__(self, rec: _Rec, length: float, width: float) -> None:
        self.length = length
        self.width = width
        self.rows = rec.count("rows", 8, 64)
        self.columns = rec.count("columns", 12, 96)
        self.column_pitch = 0.0
        self.row_pitch = 0.0
        if self.columns > 1:
            self.column_pitch = rec.num("column_pitch_mm", 108.0 / self.columns * length / 127.76)
        if self.rows > 1:
            self.row_pitch = rec.num("row_pitch_mm", 72.0 / self.rows * width / 85.48)
        self.x = rec.num("a1_center_x_mm", (length - (self.columns - 1) * self.column_pitch) / 2)
        self.y = rec.num("a1_center_y_mm", (width - (self.rows - 1) * self.row_pitch) / 2)

    def on(self, col: int, row: int, length: float, width: float) -> bool:
        """Whether a position's center is on the item."""
        x = self.x + col * self.column_pitch
        y = self.y + row * self.row_pitch
        return x > 0 and x < length and y > 0 and y < width

    def room_x(self, length: float) -> float:
        """The room one position has along X."""
        return self.column_pitch if self.columns > 1 else length * 0.85

    def room_y(self, width: float) -> float:
        return self.row_pitch if self.rows > 1 else width * 0.85


def _grid_labels(c: _Canvas, g: _Grid, s: float, x0: float, y0: float) -> None:
    """Column numbers along the back and row letters down the left, as many as there is room for."""
    if g.rows * g.columns == 1:
        return
    step = 1
    while g.columns > 1 and g.column_pitch * s * step < 15:
        step *= 2
    i = 0
    while i < g.columns and (g.x + i * g.column_pitch) * s <= _SPAN:
        c.text((g.x + i * g.column_pitch) * s, y0 - 7, str(i + 1), "middle", "grey")
        i += step
    step = 1
    while g.rows > 1 and g.row_pitch * s * step < 13:
        step *= 2
    i = 0
    while i < g.rows and (g.y + i * g.row_pitch) * s <= _SPAN:
        c.text(x0 - 7, (g.y + i * g.row_pitch) * s + 4, _row_name(i), "end", "grey")
        i += step


def _grid_dims(c: _Canvas, g: _Grid, s: float, length: float, width: float, half_x: float, half_y: float) -> None:
    """Footprint, first position and pitch, around a view from above whose back left corner is at 0, 0."""
    ax = g.x * s
    ay = g.y * s
    c.h("a1_center_x_mm", 0, ax, 0, ay - half_y * s, "top", "left")
    if g.columns > 1:
        c.h("column_pitch_mm", ax, ax + g.column_pitch * s, ay - half_y * s, ay - half_y * s, "top")
    c.v("a1_center_y_mm", 0, ay, 0, ax - half_x * s, "left")
    if g.rows > 1:
        c.v("row_pitch_mm", ay, ay + g.row_pitch * s, ax - half_x * s, ax - half_x * s, "left")
    c.h("length_mm", 0, length * s, width * s, width * s, "bottom")
    c.v("width_mm", 0, width * s, length * s, length * s, "right")


def _lid_outline(c: _Canvas, x0: float, x1: float, top: float, bottom: float, wall: float, dash: bool) -> None:
    """A lid cut through the middle: a roof and two walls."""
    c.poly(
        [
            (x0, bottom),
            (x0, top),
            (x1, top),
            (x1, bottom),
            (x1 - wall, bottom),
            (x1 - wall, top + wall),
            (x0 + wall, top + wall),
            (x0 + wall, bottom),
        ],
        "none" if dash else "lid",
        1.2,
        dash,
    )


# Plates.


class _Plan:
    """A plate's outlines from above and its levels, in mm."""

    def __init__(self, rec: _Rec) -> None:
        skirt = rec.word("skirt_type")
        self.semi = skirt == "semi-skirted"
        self.deck = self.semi or skirt == "unskirted"
        self.length = rec.num("length_mm", 127.76)
        self.width = rec.num("width_mm", 85.48)
        if self.deck:
            self.top_length = min(self.length, rec.num("top_of_plate_length_mm", self.length))
            self.top_width = min(self.width, rec.num("top_of_plate_width_mm", self.width))
            self.flange_length = self.skirt_length = self.top_length
            self.flange_width = self.skirt_width = self.top_width
        else:
            self.flange_length = min(self.length, rec.num("top_of_flange_length_mm", self.length - 0.25))
            self.flange_width = min(self.width, rec.num("top_of_flange_width_mm", self.width - 0.25))
            self.skirt_length = min(self.flange_length, rec.num("skirt_above_flange_length_mm", self.length - 2.5))
            self.skirt_width = min(self.flange_width, rec.num("skirt_above_flange_width_mm", self.width - 2.5))
            self.top_length = min(self.skirt_length, rec.num("top_of_plate_length_mm", self.skirt_length - 0.5))
            self.top_width = min(self.skirt_width, rec.num("top_of_plate_width_mm", self.skirt_width - 0.5))
        self.wall_height = 0.0
        self.wall_thickness = 0.0
        self.chimney_height = 0.0
        self.chimney_thickness = 0.0
        h = rec.opt("perimeter_wall_height_mm")
        t = rec.opt("perimeter_wall_thickness_mm")
        if h is not None and t is not None and h > 0 and t > 0:
            self.wall_height = h
            self.wall_thickness = t
        h = rec.opt("well_chimney_height_mm")
        t = rec.opt("well_chimney_thickness_mm")
        if h is not None and t is not None and h > 0 and t > 0:
            self.chimney_height = h
            self.chimney_thickness = t
        self.nw = rec.flag("nw_corner_notch")
        self.ne = rec.flag("ne_corner_notch")
        self.se = rec.flag("se_corner_notch")
        self.sw = rec.flag("sw_corner_notch")


class _Levels:
    """A plate's heights above its resting plane, in mm."""

    def __init__(self, rec: _Rec, plan: _Plan) -> None:
        self.height = rec.num("height_mm", 14.35)
        rise = min(max(plan.wall_height, plan.chimney_height), self.height * 0.8)
        self.deck = self.height - rise
        self.well_top = min(self.height, self.deck + plan.chimney_height)
        self.flange = 0.0
        self.skirt_bottom = 0.0
        self.drop = 0.0
        if plan.deck:
            self.deck_thickness = min(rec.num("deck_thickness_mm", 1.0), self.deck)
            self.skirt_bottom = self.deck - self.deck_thickness
            if plan.semi:
                self.drop = min(rec.num0("semi_skirt_drop_mm", self.deck * 0.5), self.deck)
                self.skirt_bottom = min(self.skirt_bottom, self.deck - self.drop)
        else:
            self.flange = min(rec.num0("flange_height_mm", 2.41), self.deck * 0.9)
            self.deck_thickness = min(rec.num("deck_thickness_mm", 1.2), self.deck - self.flange)
        self.under = self.deck - self.deck_thickness
        self.projection = 0.0
        self.projection_length = 0.0
        h = rec.opt("flange_center_projection_height_mm")
        w = rec.opt("flange_center_projection_length_mm")
        if not plan.deck and h is not None and w is not None and h > self.flange and w > 0:
            self.projection = min(h, self.deck)
            self.projection_length = min(w, plan.flange_length)
        self.notch_bottom = 0.0
        if plan.nw or plan.ne or plan.se or plan.sw:
            lowest = self.skirt_bottom if plan.deck else self.flange
            self.notch_bottom = max(0.0, self.height - rec.num0("notch_depth_mm", self.height - lowest))


class _Opening:
    """A well seen from above: its opening, and what is on its floor."""

    def __init__(self, rec: _Rec, plan: _Plan, g: _Grid) -> None:
        self.shape = rec.kind("well_opening_shape", "circular")
        room_x = g.room_x(plan.top_length)
        room_y = g.room_y(plan.top_width)
        fits = self.shape != "rectangular"
        self.length = rec.num("well_length_mm", min(room_x, room_y) * 0.75 if fits else room_x * 0.75)
        width = rec.opt("well_width_mm")
        if width is not None and width > 0:
            self.width = width
        elif fits:
            self.width = self.length
        else:
            self.width = rec.stand_in("well_width_mm", room_y * 0.75)
        self.length = min(self.length, plan.top_length)
        self.width = min(self.width, plan.top_width)
        self.patterned = _BOTTOMS.get(rec.word("well_bottom_shape"), "flat") == "patterned"
        self.feature = rec.word("floor_feature_shape")


class _Well:
    """One well of a plate, in mm. Heights are above the plate's resting plane."""

    def __init__(self, rec: _Rec, plan: _Plan, lv: _Levels, g: _Grid) -> None:
        o = _Opening(rec, plan, g)
        self.shape = o.shape
        self.length = o.length
        self.width = o.width
        self.bottom = rec.kind("well_bottom_shape", "flat")
        self.family = _BOTTOMS.get(self.bottom, "flat")
        self.top = lv.well_top
        depth = rec.opt("well_depth_mm")
        floor = rec.opt("well_bottom_elevation_mm")
        if depth is not None and depth > 0:
            self.depth = min(depth, self.top)
        elif floor is not None and floor < self.top:
            self.depth = self.top - floor
        else:
            self.depth = rec.stand_in("well_depth_mm", self.top * 0.75)
        self.inside = self.top - self.depth
        thickness = rec.opt("well_bottom_thickness_um")
        clearance = rec.opt("well_bottom_clearance_mm")
        if thickness is not None and thickness > 0:
            self.floor = thickness / 1000
        elif clearance is not None and clearance < self.inside:
            self.floor = self.inside - clearance
        else:
            self.floor = rec.stand_in("well_bottom_thickness_um", 1000.0) / 1000
        self.outside = max(0.0, self.inside - self.floor)
        wall = rec.num("well_wall_thickness_mm", _WALL)
        if g.columns > 1:
            wall = min(wall, (g.column_pitch - self.length - 0.3) / 2)
        if g.rows > 1:
            wall = min(wall, (g.row_pitch - self.width - 0.3) / 2)
        self.wall = max(0.2, wall)
        self.edge_length = min(self.length, rec.num("well_bottom_edge_length_mm", self.length))
        self.edge_width = min(self.width, rec.num("well_bottom_edge_width_mm", self.width))
        self.features_x = 1
        self.features_y = 1
        if self.family == "patterned":
            if o.feature != "row_trough":
                self.features_x = rec.count("floor_columns", 1, 96)
            if o.feature != "column_trough":
                self.features_y = rec.count("floor_rows", 1, 64)
        self.fillet = 0.0
        if self.family == "filleted_flat":
            self.fillet = min(rec.num("well_bottom_fillet_radius_mm", min(self.edge_length * 0.2, 1.5)), self.depth)
        elif self.bottom == "pcr":
            # The cone of a PCR well is closed by a small dome. No field holds its radius.
            self.fillet = min(self.edge_length, self.edge_width) * _PCR_TIP
        if self.family == "flat":
            self.transition = self.depth
        else:
            if self.family == "filleted_flat":
                rise = self.fillet
            elif self.family == "patterned":
                rise = min(self.edge_length / self.features_x / 2, self.depth * 0.25)
            elif self.family == "spheroid":
                rise = min(self.edge_length / 2, self.depth * 0.5)
            elif self.bottom == "pcr":
                rise = self.depth * 0.65
            else:
                rise = min(self.edge_length / 2, self.depth * 0.4)
            self.transition = min(self.depth, rec.num("well_bottom_transition_depth_mm", self.depth - rise))

    def across(self, along_x: bool, room: float) -> list[float]:
        """Opening, bottom edge and features across a cut, with the opening no wider than ``room``."""
        opening = self.length if along_x else self.width
        edge = self.edge_length if along_x else self.edge_width
        if room > 0:
            opening = min(opening, room - 0.2)
        return [opening, min(edge, opening), self.features_x if along_x else self.features_y]


def _well_inside(w: _Well, cx: float, s: float, opening: float, edge: float, n: float) -> list[Seg]:
    """A well's inside in section, around ``cx``, from its left rim. The resting plane is at y = 0."""
    return _cup(
        cx, -w.top * s, opening / 2 * s, -(w.top - w.transition) * s, edge / 2 * s, -w.inside * s, w.family,
        math.floor(n), w.fillet * s,
    )  # fmt: skip


def _well_outside(w: _Well, under: float, cx: float, s: float, opening: float, edge: float, n: float) -> list[Seg]:
    """The outside of a well that hangs under the deck, from the deck's underside on its left. Empty if it does not."""
    if w.outside >= under - 0.15:
        return []
    # The rounding inside, a wall further out. A cone that ends in a point inside does so outside too.
    fillet = w.fillet + w.wall if w.family == "filleted_flat" or w.fillet > 0 else 0.0
    return _cup(
        cx, -under * s, (opening / 2 + w.wall) * s, -min(under, w.top - w.transition) * s, (edge / 2 + w.wall) * s,
        -w.outside * s, w.family, math.floor(n), fillet * s,
    )  # fmt: skip


def _plate_top(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    plan = _Plan(rec)
    g = _Grid(rec, plan.length, plan.width)
    s = min(_SPAN / plan.length, 400 / plan.width)
    c.scale = s
    length = plan.length * s
    width = plan.width * s
    leg = min(_NOTCH, plan.top_width * 0.2) * s
    if not plan.deck:
        c.rrect(0, 0, length, width, min(3.18, plan.width * 0.1) * s, "flange")
        w = rec.opt("flange_center_projection_length_mm")
        h = rec.opt("flange_center_projection_height_mm")
        flange = rec.opt("flange_height_mm")
        if w is not None and h is not None and w > 0 and h > (flange if flange is not None else 0.0):
            # The raised part of the flange, on both long sides.
            band = (plan.width - plan.skirt_width) / 2 * s
            x = (plan.length - min(w, plan.flange_length)) / 2 * s
            if band >= 1.5:
                c.rect(x, 0, length - 2 * x, band, "shade", 0.8)
                c.rect(x, width - band, length - 2 * x, band, "shade", 0.8)
        x = (plan.length - plan.skirt_length) / 2 * s
        y = (plan.width - plan.skirt_width) / 2 * s
        c.poly(_chamfered(x, y, length - x, width - y, leg, plan.nw, plan.ne, plan.se, plan.sw))
    x0 = (plan.length - plan.top_length) / 2 * s
    y0 = (plan.width - plan.top_width) / 2 * s
    x1 = length - x0
    y1 = width - y0
    c.poly(_chamfered(x0, y0, x1, y1, leg, plan.nw, plan.ne, plan.se, plan.sw))
    for key, on, a, b in (
        ("nw_corner_notch", plan.nw, (x0, y0 + leg), (x0 + leg, y0)),
        ("ne_corner_notch", plan.ne, (x1 - leg, y0), (x1, y0 + leg)),
        ("se_corner_notch", plan.se, (x1, y1 - leg), (x1 - leg, y1)),
        ("sw_corner_notch", plan.sw, (x0 + leg, y1), (x0, y1 - leg)),
    ):
        if on:
            c.poly([a, b], "none", 2.4, False, False, key)
    if plan.wall_thickness > 0:
        t = plan.wall_thickness * s
        c.rect(x0 + t, y0 + t, x1 - x0 - 2 * t, y1 - y0 - 2 * t, "none", 0.8)
    w = _Opening(rec, plan, g)
    thin = 1.0 if g.room_x(plan.top_length) * s >= 12 else 0.6
    ring = plan.chimney_thickness * s
    row = 0
    while row < g.rows:
        col = 0
        while col < g.columns:
            if g.on(col, row, plan.length, plan.width):
                _opening(c, (g.x + col * g.column_pitch) * s, (g.y + row * g.row_pitch) * s, w, s, ring, thin)
            col += 1
        row += 1
    _floor_pattern(c, rec, g, w, s)
    _grid_labels(c, g, s, 0, 0)
    _grid_dims(c, g, s, plan.length, plan.width, w.length / 2, w.width / 2)
    c.caption = "From above, row A at the back"
    return [c]


def _opening(c: _Canvas, x: float, y: float, w: _Opening | _Well, s: float, ring: float, thin: float) -> None:
    """One well opening from above, with its chimney around it."""
    a = w.length / 2 * s
    b = w.width / 2 * s
    if w.shape == "circular":
        r = min(a, b)
        if ring > 0:
            c.circle(x, y, r + ring, "body", thin)
        c.circle(x, y, r, "cavity", thin)
    elif w.shape == "diamond":
        if ring > 0:
            k = ring * 1.41
            c.poly([(x, y - b - k), (x + a + k, y), (x, y + b + k), (x - a - k, y)], "body", thin)
        c.poly([(x, y - b), (x + a, y), (x, y + b), (x - a, y)], "cavity", thin)
    else:
        radius = c.rec.opt("well_opening_corner_radius_mm")
        r = radius * s if radius is not None else 0.0
        if ring > 0:
            c.rrect(x - a - ring, y - b - ring, 2 * (a + ring), 2 * (b + ring), r + ring if r > 0 else 0, "body", thin)
        c.rrect(x - a, y - b, 2 * a, 2 * b, r, "cavity", thin)


def _floor_pattern(c: _Canvas, rec: _Rec, g: _Grid, w: _Opening, s: float) -> None:
    """The features on the floor of each cavity of a reservoir, and where they are in a single cavity."""
    if not w.patterned:
        return
    columns = 1 if w.feature == "row_trough" else rec.count("floor_columns", 1, 96)
    rows = 1 if w.feature == "column_trough" else rec.count("floor_rows", 1, 64)
    pitch_x = rec.opt("floor_column_pitch_mm")
    pitch_y = rec.opt("floor_row_pitch_mm")
    px = (pitch_x if pitch_x is not None and pitch_x > 0 and columns > 1 else w.length / columns) * s
    py = (pitch_y if pitch_y is not None and pitch_y > 0 and rows > 1 else w.width / rows) * s
    first_x = rec.opt("floor_first_center_x_mm")
    first_y = rec.opt("floor_first_center_y_mm")
    if min(px, py) < 5:
        return
    row = 0
    while row < g.rows:
        col = 0
        while col < g.columns:
            if not g.on(col, row, g.length, g.width):
                col += 1
                continue
            left = (g.x + col * g.column_pitch - w.length / 2) * s
            top = (g.y + row * g.row_pitch - w.width / 2) * s
            fx = left + (first_x * s if first_x is not None else px / 2)
            fy = top + (first_y * s if first_y is not None else py / 2)
            i = 0
            while i < rows:
                j = 0
                while j < columns:
                    x = fx + j * px
                    y = fy + i * py
                    hx = min(px / 2, x - left, left + w.length * s - x)
                    hy = min(py / 2, y - top, top + w.width * s - y)
                    if hx <= 0 or hy <= 0:
                        pass
                    elif w.feature == "row_trough":
                        c.line(left, y, left + w.length * s, y, "shade")
                    elif w.feature == "column_trough":
                        c.line(x, top, x, top + w.width * s, "shade")
                    else:
                        c.line(x - hx, y - hy, x + hx, y + hy, "shade")
                        c.line(x - hx, y + hy, x + hx, y - hy, "shade")
                        c.circle(x, y, 1.5, "shade", 0.5)
                    j += 1
                i += 1
            if g.rows * g.columns == 1:
                c.h("floor_first_center_x_mm", left, fx, top, fy, "top", "left")
                c.v("floor_first_center_y_mm", top, fy, left, fx, "left")
                if columns > 1:
                    c.h("floor_column_pitch_mm", fx, fx + px, fy, fy, "top")
                if rows > 1:
                    c.v("floor_row_pitch_mm", fy, fy + py, fx, fx, "left")
            col += 1
        row += 1


def _edge(lv: _Levels, base: float, top: float, z: float) -> float:
    """How far in from the footprint a skirt's outside face is at height ``z``, given its insets at both ends."""
    if lv.height - lv.flange <= 0:
        return top
    return base + (top - base) * (z - lv.flange) / (lv.height - lv.flange)


def _elevation(c: _Canvas, rec: _Rec, plan: _Plan, lv: _Levels, g: _Grid, along_x: bool, s: float, x0: float,
               z0: float, lid: bool) -> list[float]:  # fmt: skip
    """A plate from outside, standing ``z0`` mm above the plane with its left end at ``x0`` px.

    From the front the length runs across; from the left end the width does, with row A on the left.
    Returns the px of the top face's two ends.
    """
    size = plan.length if along_x else plan.width
    flange = (size - (plan.flange_length if along_x else plan.flange_width)) / 2
    skirt = (size - (plan.skirt_length if along_x else plan.skirt_width)) / 2
    top = (size - (plan.top_length if along_x else plan.top_width)) / 2
    count = g.columns if along_x else g.rows
    first = g.x if along_x else g.y
    pitch = g.column_pitch if along_x else g.row_pitch

    def x(v: float) -> float:
        return x0 + v * s

    def y(z: float) -> float:
        return -(z0 + z) * s

    body_top = lv.height if plan.wall_thickness > 0 else lv.deck
    if plan.deck:
        w = _Well(rec, plan, lv, g)
        cut = w.across(along_x, pitch)
        i = 0
        while i < count:
            cx = x(first + i * pitch)
            outside = _well_outside(w, lv.under, cx, s, cut[0], cut[1], cut[2])
            if (
                len(outside) > 0
                and first + i * pitch - cut[0] / 2 >= top
                and first + i * pitch + cut[0] / 2 <= size - top
            ):
                shifted: list[Seg] = []
                for seg in outside:
                    moved = list(seg)
                    moved[2] = seg[2] - z0 * s
                    shifted.append(moved)
                c.path((cx - (cut[0] / 2 + w.wall) * s, y(lv.under)), shifted)
            i += 1
        c.poly([(x(top), y(lv.skirt_bottom)), (x(top), y(body_top)), (x(size - top), y(body_top)),
                (x(size - top), y(lv.skirt_bottom))])  # fmt: skip
    else:
        pts: list[Point] = [(x(0), y(0)), (x(flange), y(lv.flange))]
        if lv.projection > 0 and along_x:
            mid = size / 2
            half = lv.projection_length / 2
            pts += [(x(mid - half), y(lv.flange)), (x(mid - half), y(lv.projection)), (x(mid + half), y(lv.projection)),
                    (x(mid + half), y(lv.flange))]  # fmt: skip
        pts += [(x(size - flange), y(lv.flange)), (x(size), y(0))]
        c.poly([(x(skirt), y(lv.flange)), (x(top), y(body_top)), (x(size - top), y(body_top)),
                (x(size - skirt), y(lv.flange))])  # fmt: skip
        c.poly(pts, "flange")
    if plan.chimney_thickness > 0 and plan.wall_thickness == 0:
        o = _Opening(rec, plan, g)
        half = (o.length if along_x else o.width) / 2 + plan.chimney_thickness
        i = 0
        while i < count:
            cx = first + i * pitch
            if cx - half >= top and cx + half <= size - top:
                c.rect(x(cx - half), y(lv.height), 2 * half * s, (lv.height - lv.deck) * s, "body", 0.8)
            i += 1
    # Corner notches: the two this side shows, shaded as far down as they reach.
    left = plan.sw if along_x else plan.nw
    right = plan.se if along_x else plan.sw
    leg = min(_NOTCH, plan.top_width * 0.2)
    low = max(lv.notch_bottom, lv.skirt_bottom if plan.deck else lv.flange)
    for on, sign, at in ((left, 1, 0.0), (right, -1, size)):
        if on and low < body_top:
            a = _edge(lv, skirt, top, body_top)
            b = _edge(lv, skirt, top, low)
            c.poly([(x(at + sign * a), y(body_top)), (x(at + sign * (a + leg)), y(body_top)),
                    (x(at + sign * (a + leg)), y(low)), (x(at + sign * b), y(low))], "shade", 0.8)  # fmt: skip
    if lid:
        lidded = rec.opt("lidded_height_mm")
        if lidded is not None and lidded > lv.height:
            bottom = max(lv.skirt_bottom if plan.deck else lv.flange + 0.8, lv.height - 6.5)
            _lid_outline(c, x(top - 1.4), x(size - top + 1.4), y(lidded), y(bottom), _WALL * s, True)
    return [x(top), x(size - top)]


def _plate_side(rec: _Rec, pal: Mapping[str, str], along_x: bool) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    plan = _Plan(rec)
    lv = _Levels(rec, plan)
    g = _Grid(rec, plan.length, plan.width)
    lidded = rec.opt("lidded_height_mm")
    lid = lidded is not None and lidded > lv.height
    s = min(_SPAN / max(plan.length, plan.width), _TALL / (lidded if lidded is not None and lid else lv.height))
    c.scale = s
    size = (plan.length if along_x else plan.width) * s
    axis = "length" if along_x else "width"
    c.plane(0, -60, size + 60)
    ends = _elevation(c, rec, plan, lv, g, along_x, s, 0, 0, True)
    top = -lv.height * s
    flange = -lv.flange * s
    f = (size - (plan.flange_length if along_x else plan.flange_width) * s) / 2
    k = (size - (plan.skirt_length if along_x else plan.skirt_width) * s) / 2
    if plan.deck:
        c.h("top_of_plate_" + axis + "_mm", ends[0], ends[1], top, top, "top")
    else:
        c.h("top_of_plate_" + axis + "_mm", ends[0], ends[1], top, top, "top")
        c.h("skirt_above_flange_" + axis + "_mm", k, size - k, flange, flange, "top")
        c.h("top_of_flange_" + axis + "_mm", f, size - f, flange, flange, "top")
    if along_x and lv.projection > 0:
        half = lv.projection_length / 2 * s
        c.h("flange_center_projection_length_mm", size / 2 - half, size / 2 + half, -lv.projection * s,
            -lv.projection * s, "top")  # fmt: skip
    c.h(axis + "_mm", 0, size, 0, 0, "bottom")
    grip = rec.opt("default_grip_offset_mm")
    if grip is not None and grip > 0 and grip < lv.height and along_x:
        inset = _edge(lv, k / s, ends[0] / s, max(grip, lv.flange)) * s if not plan.deck else ends[0]
        _grip(c, inset, size - inset, -grip * s)
        c.v("default_grip_offset_mm", -grip * s, 0, inset - 26, 0, "left")
    if lid and along_x and lidded is not None:
        pads = rec.opt("default_lid_grip_offset_mm")
        if pads is not None and pads > 0 and pads < lidded:
            _grip(c, ends[0] - 1.4 * s, ends[1] + 1.4 * s, -pads * s)
            c.v("default_lid_grip_offset_mm", -pads * s, 0, ends[0] - 1.4 * s - 26, 0, "left")
    if not plan.deck and lv.flange > 0:
        c.v("flange_height_mm", flange, 0, size - f, size, "right")
    if along_x and lv.projection > 0:
        c.v("flange_center_projection_height_mm", -lv.projection * s, 0, size / 2 + lv.projection_length / 2 * s, size,
            "right")  # fmt: skip
    if lv.drop > 0:
        c.v("semi_skirt_drop_mm", -lv.deck * s, -lv.skirt_bottom * s, ends[0], ends[0], "left")
    if plan.nw or plan.ne or plan.se or plan.sw:
        c.v("notch_depth_mm", top, -lv.notch_bottom * s, ends[0], ends[0], "left")
    c.v("height_mm", top, 0, ends[1], size, "right")
    if lid and lidded is not None:
        c.v("lidded_height_mm", -lidded * s, 0, ends[1] + 1.4 * s, size, "right")
    if along_x:
        c.caption = "From the front" + (", lid dashed" if lid else "")
    else:
        c.text(0, 28, "Back, row A", "start", "grey")
        c.text(size, 28, "Front", "end", "grey")
        c.caption = "From the left end" + (", lid dashed" if lid else "")
    return [c]


def _section(c: _Canvas, rec: _Rec, plan: _Plan, lv: _Levels, g: _Grid, w: _Well, s: float, stub: float) -> None:
    """A plate cut along its length through the first row. The resting plane is at y = 0.

    With ``stub`` above 0 only one well is drawn, with that much deck either side of it and the cut ends left open.
    """
    size = plan.length
    top = (size - plan.top_length) / 2
    skirt = (size - plan.skirt_length) / 2
    flange = (size - plan.flange_length) / 2
    cut = w.across(True, g.column_pitch)
    half = cut[0] / 2
    ring = plan.chimney_thickness

    def x(v: float) -> float:
        return v * s

    def y(z: float) -> float:
        return -z * s

    centers: list[float] = []
    if stub > 0:
        centers.append(0.0)
        left = -half - ring - stub
        right = half + ring + stub
    else:
        left = top + (plan.wall_thickness if plan.wall_thickness > 0 else _WALL)
        right = size - left
        i = 0
        while i < g.columns:
            cx = g.x + i * g.column_pitch
            if cx - half - ring >= left and cx + half + ring <= right:
                centers.append(cx)
            i += 1
    # Down the outside on the left, across the top, and up the outside on the right.
    segs: list[Seg] = []
    if stub > 0:
        start: Point = (x(left), y(lv.under))
        segs.append([0, x(left), y(lv.deck)])
    elif plan.deck:
        start = (x(top), y(lv.skirt_bottom))
        segs.append([0, x(top), y(lv.height if plan.wall_thickness > 0 else lv.deck)])
    else:
        start = (x(0), y(0))
        segs.append([0, x(flange), y(lv.flange)])
        segs.append([0, x(skirt), y(lv.flange)])
        segs.append([0, x(top), y(lv.height if plan.wall_thickness > 0 else lv.deck)])
    if stub == 0 and plan.wall_thickness > 0:
        segs.append([0, x(left), y(lv.height)])
        segs.append([0, x(left), y(lv.deck)])
    for cx in centers:
        if ring > 0:
            segs.append([0, x(cx - half - ring), y(lv.deck)])
            segs.append([0, x(cx - half - ring), y(w.top)])
        segs.append([0, x(cx - half), y(w.top)])
        segs += _well_inside(w, x(cx), s, cut[0], cut[1], cut[2])
        if ring > 0:
            segs.append([0, x(cx + half + ring), y(w.top)])
            segs.append([0, x(cx + half + ring), y(lv.deck)])
    if stub > 0:
        segs.append([0, x(right), y(lv.deck)])
        segs.append([0, x(right), y(lv.under)])
    else:
        if plan.wall_thickness > 0:
            segs.append([0, x(right), y(lv.deck)])
            segs.append([0, x(right), y(lv.height)])
        segs.append([0, x(size - top), y(lv.height if plan.wall_thickness > 0 else lv.deck)])
        if plan.deck:
            segs.append([0, x(size - top), y(lv.skirt_bottom)])
            if lv.skirt_bottom < lv.under:
                segs.append([0, x(size - top - _WALL), y(lv.skirt_bottom)])
                segs.append([0, x(size - top - _WALL), y(lv.under)])
        else:
            step = min(_WALL, skirt - flange)
            inner = min(lv.flange + step, lv.under)
            segs.append([0, x(size - skirt), y(lv.flange)])
            segs.append([0, x(size - flange), y(lv.flange)])
            segs.append([0, x(size), y(0)])
            segs.append([0, x(size - _WALL), y(0)])
            segs.append([0, x(size - flange - _WALL), y(min(lv.flange, lv.under))])
            segs.append([0, x(size - skirt - _WALL), y(inner)])
            segs.append([0, x(size - top - _WALL), y(lv.under)])
    # Back along the underside, round the outside of each well.
    i = len(centers) - 1
    while i >= 0:
        cx = centers[i]
        outside = _well_outside(w, lv.under, x(cx), s, cut[0], cut[1], cut[2])
        if len(outside) > 0:
            segs.append([0, x(cx + half + w.wall), y(lv.under)])
            segs += _reversed((x(cx - half - w.wall), y(lv.under)), outside)
        i -= 1
    if stub == 0:
        if plan.deck:
            if lv.skirt_bottom < lv.under:
                segs.append([0, x(top + _WALL), y(lv.under)])
                segs.append([0, x(top + _WALL), y(lv.skirt_bottom)])
        else:
            step = min(_WALL, skirt - flange)
            segs.append([0, x(top + _WALL), y(lv.under)])
            segs.append([0, x(skirt + _WALL), y(min(lv.flange + step, lv.under))])
            segs.append([0, x(flange + _WALL), y(min(lv.flange, lv.under))])
            segs.append([0, x(_WALL), y(0)])
    c.path(start, segs)


def _plate_cross_section(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    plan = _Plan(rec)
    lv = _Levels(rec, plan)
    g = _Grid(rec, plan.length, plan.width)
    w = _Well(rec, plan, lv, g)
    s = min(_SPAN / max(plan.length, plan.width), _TALL / lv.height)
    c.scale = s
    size = plan.length * s
    c.plane(0, -60, size + 60)
    _section(c, rec, plan, lv, g, w, s, 0)
    top = (plan.length - plan.top_length) / 2 * s
    first = g.x * s
    last = (g.x + (g.columns - 1) * g.column_pitch) * s
    half = w.across(True, g.column_pitch)[0] / 2 * s
    c.h("a1_center_x_mm", 0, first, 0 if not plan.deck else -lv.deck * s, -w.top * s, "top", "left")
    if g.columns > 1:
        c.h("column_pitch_mm", first, first + g.column_pitch * s, -w.top * s, -w.top * s, "top")
    c.h("length_mm", 0, size, 0, 0, "bottom")
    if plan.wall_thickness > 0:
        c.v("perimeter_wall_height_mm", -lv.height * s, -lv.deck * s, top, top, "left")
    if plan.chimney_thickness > 0:
        c.v("well_chimney_height_mm", -w.top * s, -lv.deck * s, first - half, top, "left")
    if lv.drop > 0:
        c.v("semi_skirt_drop_mm", -lv.deck * s, -lv.skirt_bottom * s, top, top, "left")
    c.v("well_bottom_clearance_mm", -w.outside * s, 0, first, 0, "left")
    c.v("well_bottom_elevation_mm", -w.inside * s, 0, first, 0, "left")
    c.v("well_depth_mm", -w.top * s, -w.inside * s, last + half, size, "right")
    if not plan.deck and lv.flange > 0:
        c.v("flange_height_mm", -lv.flange * s, 0, size, size, "right")
    c.v("height_mm", -lv.height * s, 0, size - top, size, "right")
    c.caption = "Cut along the length through row A"
    return [c]


def _plate_well(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    plan = _Plan(rec)
    lv = _Levels(rec, plan)
    g = _Grid(rec, plan.length, plan.width)
    w = _Well(rec, plan, lv, g)
    cut = w.across(True, g.column_pitch)
    stub = max(1.5, min(4.0, cut[0] * 0.3))
    reach = cut[0] + 2 * (plan.chimney_thickness + stub)
    s = min(60.0, 300 / reach, 320 / lv.height)
    c.scale = s
    half = cut[0] / 2 * s
    edge = cut[1] / 2 * s
    out = (cut[0] / 2 + plan.chimney_thickness + stub) * s
    top = -w.top * s
    turn = -(w.top - w.transition) * s
    inside = -w.inside * s
    outside = -w.outside * s
    c.plane(0, -out - 30, out + 30)
    _section(c, rec, plan, lv, g, w, s, stub)
    c.h("well_length_mm", -half, half, top, top, "top")
    if plan.chimney_thickness > 0:
        c.h("well_chimney_thickness_mm", -half - plan.chimney_thickness * s, -half, top, top, "top", "left")
    if w.family != "flat" or cut[1] < cut[0]:
        c.h_at("well_bottom_edge_length_mm", -edge, edge, turn)
    hangs = w.outside < lv.under - 0.15
    if hangs:
        mid = (turn - lv.under * s) / 2
        c.h_at("well_wall_thickness_mm", -half - w.wall * s, -half, mid, "left")
    if w.family == "filleted_flat":
        # The radius the corner is drawn with: no more than half the bottom edge, or the room under the walls.
        f = min(w.fillet * s, edge, inside - turn)
        c.note("well_bottom_fillet_radius_mm", -edge + f * 0.3, inside - f * 0.3, -edge + f + 16, inside - f - 22,
               "start", True, f)  # fmt: skip
    if plan.chimney_thickness > 0:
        c.v("well_chimney_height_mm", top, -lv.deck * s, -half - plan.chimney_thickness * s, -out, "left")
    c.v("deck_thickness_mm", -lv.deck * s, -lv.under * s, -out, -out, "left")
    c.v("well_bottom_thickness_um", inside, outside, 0, -out, "left")
    c.v("well_bottom_clearance_mm", outside, 0, 0, -out, "left")
    if w.family != "flat":
        c.v("well_bottom_transition_depth_mm", top, turn, half, out, "right")
    c.v("well_depth_mm", top, inside, half, out, "right")
    c.v("well_bottom_elevation_mm", inside, 0, 0, out, "right")
    c.caption = "One well, cut through the middle"

    # The same well from above, with the outline of where its shaped bottom begins.
    p = _Canvas(rec, pal)
    s = min(s, 300 / (max(w.length, w.width) + 2 * plan.chimney_thickness))
    p.scale = s
    a = w.length / 2 * s
    b = w.width / 2 * s
    _opening(p, 0, 0, w, s, plan.chimney_thickness * s, 1.2)
    ea = w.edge_length / 2 * s
    eb = w.edge_width / 2 * s
    inner = w.edge_length < w.length - 0.05 or w.edge_width < w.width - 0.05
    if inner:
        if w.shape == "circular":
            r = min(ea, eb)
            p.path((-r, 0), [[1, r, 0, r, r, 1], [1, -r, 0, r, r, 1]], "none", 1.0, True)
        elif w.shape == "diamond":
            p.poly([(0, -eb), (ea, 0), (0, eb), (-ea, 0)], "none", 1.0, True)
        else:
            p.rect(-ea, -eb, 2 * ea, 2 * eb, "none", 1.0, True)
        p.v_at("well_bottom_edge_width_mm", -eb, eb, 0, "right")
    square = w.shape == "rectangular" or w.shape == "square"
    p.h("well_length_mm", -a, a, -b if square else 0, -b if square else 0, "top")
    p.v("well_width_mm", -b, b, a if square else 0, a if square else 0, "right")
    radius = rec.opt("well_opening_corner_radius_mm")
    if radius is not None and radius > 0 and w.shape != "circular" and w.shape != "diamond":
        k = radius * s * 0.29
        p.note("well_opening_corner_radius_mm", -a + k, b - k, -a - 10, b + 26, "start", True, radius * s)
    p.caption = "From above" + (", dashed where the bottom begins" if inner else "")
    return [c, p]


def _plate_stacked(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    plan = _Plan(rec)
    lv = _Levels(rec, plan)
    g = _Grid(rec, plan.length, plan.width)
    pitch = rec.num("stack_pitch_mm", max(lv.height - 1.3, lv.height * 0.5))
    lidded = rec.opt("lidded_height_mm")
    step = rec.opt("lidded_stack_pitch_mm")
    lids = (lidded is not None and lidded > lv.height) or (step is not None and step > 0)
    tall = lv.height
    rise = 0.0
    if lids:
        tall = lidded if lidded is not None and lidded > lv.height else rec.stand_in("lidded_height_mm", lv.height + 2)
        rise = step if step is not None and step > 0 else rec.stand_in("lidded_stack_pitch_mm", tall - 0.5)
    s = min(_SPAN / max(plan.length, plan.width), _TALL / max(2 * pitch + lv.height, rise + tall))
    c.scale = s
    size = plan.length * s
    c.plane(0, -30, size + 30)
    i = 2
    ends = [0.0, 0.0]
    while i >= 0:
        ends = _elevation(c, rec, plan, lv, g, True, s, 0, i * pitch, False)
        i -= 1
    c.v("stack_pitch_mm", -2 * pitch * s, -pitch * s, size, size, "right")
    c.v("stack_pitch_mm", -pitch * s, 0, size, size, "right")
    c.v("height_mm", -(2 * pitch + lv.height) * s, -2 * pitch * s, ends[0], 0, "left")
    c.caption = "Three plates, no lids"
    panels = [c]
    if lids:
        p = _Canvas(rec, pal)
        p.scale = s
        p.plane(0, -30, size + 30)
        i = 1
        while i >= 0:
            ends = _elevation(p, rec, plan, lv, g, True, s, 0, i * rise, False)
            bottom = max(lv.skirt_bottom if plan.deck else lv.flange + 0.8, lv.height - 6.5)
            _lid_outline(p, ends[0] - 1.4 * s, ends[1] + 1.4 * s, -(i * rise + tall) * s, -(i * rise + bottom) * s,
                         _WALL * s, False)  # fmt: skip
            i -= 1
        p.v("lidded_stack_pitch_mm", -rise * s, 0, size, size, "right")
        p.v("lidded_height_mm", -(rise + tall) * s, -rise * s, ends[0] - 1.4 * s, 0, "left")
        p.caption = "Two plates with lids"
        panels.append(p)
    return panels


# Lids.


def _lid_top(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    length = rec.num("length_mm", 127.76)
    width = rec.num("width_mm", 85.48)
    inner_length = min(length, rec.num("inner_length_mm", length - 2 * _WALL))
    inner_width = min(width, rec.num("inner_width_mm", width - 2 * _WALL))
    s = min(_SPAN / length, 400 / width)
    c.scale = s
    leg = min(_NOTCH, width * 0.2) * s
    nw = rec.flag("nw_corner_notch")
    ne = rec.flag("ne_corner_notch")
    se = rec.flag("se_corner_notch")
    sw = rec.flag("sw_corner_notch")
    x1 = length * s
    y1 = width * s
    c.poly(_chamfered(0, 0, x1, y1, leg, nw, ne, se, sw), "lid")
    for key, on, a, b in (
        ("nw_corner_notch", nw, (0.0, leg), (leg, 0.0)),
        ("ne_corner_notch", ne, (x1 - leg, 0.0), (x1, leg)),
        ("se_corner_notch", se, (x1, y1 - leg), (x1 - leg, y1)),
        ("sw_corner_notch", sw, (leg, y1), (0.0, y1 - leg)),
    ):
        if on:
            c.poly([a, b], "none", 2.4, False, False, key)
    x = (length - inner_length) / 2 * s
    y = (width - inner_width) / 2 * s
    c.rect(x, y, x1 - 2 * x, y1 - 2 * y, "none", 1.0, True)
    c.h("inner_length_mm", x, x1 - x, y, y, "top")
    c.h("length_mm", 0, x1, y1, y1, "bottom")
    c.v("inner_width_mm", y, y1 - y, x, x, "left")
    c.v("width_mm", 0, y1, x1, x1, "right")
    c.caption = "From above as it sits on the item, opening dashed"
    return [c]


def _lid_cross_section(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    length = rec.num("length_mm", 127.76)
    height = rec.num("height_mm", 8.0)
    inner_length = min(length - 0.4, rec.num("inner_length_mm", length - 2 * _WALL))
    depth = min(height - 0.2, rec.num("inner_depth_mm", height - _WALL))
    pitch = rec.opt("stack_pitch_mm")
    s = min(_SPAN / length, _TALL / (height + (pitch if pitch is not None else 0.0)))
    c.scale = s
    x1 = length * s
    wall = (length - inner_length) / 2 * s
    top = -height * s
    roof = -depth * s
    c.plane(0, -60, x1 + 60, "Lid resting plane")
    if pitch is not None and pitch > 0:
        c.poly(
            [(0, -pitch * s), (0, top - pitch * s), (x1, top - pitch * s), (x1, -pitch * s)], "none", 1.0, True, False
        )
        c.v("stack_pitch_mm", top - pitch * s, top, x1, x1, "right")
    c.poly([(0, 0), (0, top), (x1, top), (x1, 0), (x1 - wall, 0), (x1 - wall, roof), (wall, roof), (wall, 0)], "lid")
    grip = rec.opt("default_grip_offset_mm")
    if grip is not None and grip > 0 and grip < height:
        _grip(c, 0, x1, -grip * s)
        c.v("default_grip_offset_mm", -grip * s, 0, -26, 0, "left")
    c.h("length_mm", 0, x1, top, top, "top")
    c.h("inner_length_mm", wall, x1 - wall, 0, 0, "bottom")
    c.v("height_mm", top, 0, 0, 0, "left")
    c.v("inner_depth_mm", roof, 0, x1 / 2, x1, "right")
    c.caption = "Cut along the length, open side down" + (", the next lid of a stack dashed" if pitch else "")
    return [c]


# Tubes.


def _tube_cup(cx: float, top: float, half: float, edge: float, low: float, family: str, tip_half: float,
              tip_high: float) -> list[Seg]:  # fmt: skip
    """A tube's wall and bottom in section, inside or outside, from ``(cx - half, top)`` round to ``(cx + half, top)``.

    The wall runs straight to ``edge``, where the shaped bottom begins, and the bottom reaches down to ``low``.
    A conical bottom ends in a rounded tip ``tip_half`` wide on each side of the axis and ``tip_high`` tall.
    """
    left = cx - half
    right = cx + half
    segs: list[Seg] = []
    if family == "spheroid" and low - edge >= 0.5:
        segs.append([0, left, edge])
        segs.append([1, right, edge, half, low - edge, 0])
    elif family == "conical" and low - edge >= 0.5:
        segs.append([0, left, edge])
        if tip_half >= 0.5 and tip_high >= 0.5:
            segs.append([0, cx - tip_half, low - tip_high])
            segs.append([1, cx + tip_half, low - tip_high, tip_half, tip_high, 0])
        else:
            segs.append([0, cx, low])
        segs.append([0, right, edge])
    else:
        segs.append([0, left, low])
        segs.append([0, right, low])
    segs.append([0, right, top])
    return segs


def _tube_cross_section(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    bore = rec.opt("inner_diameter_mm")
    outer = rec.num("outer_diameter_mm", bore + 2 * _WALL * 0.9 if bore is not None and bore > 0 else 10.0)
    height = rec.num("height_mm", outer * 4)
    inner = min(outer - 0.3, rec.num("inner_diameter_mm", outer - 2 * _WALL * 0.9))
    skirt = min(rec.opt("skirt_height_mm") or 0.0, height * 0.6)
    family = _BOTTOMS.get(rec.kind("bottom_shape", "round"), "flat")
    if family == "patterned":
        family = "conical"
    elif family != "spheroid" and family != "conical":
        family = "flat"
    depth = min(height - 0.2, rec.num("inner_depth_mm", height - max(skirt, 0.0) - _WALL))
    # The shaped bottom: how tall it is, and the tip a conical one ends in. A narrow tube tapers over a longer way.
    # On a tube that stands on a skirt it begins where the skirt ends.
    micro = inner <= 11.5
    bulge = 0.0
    tip = 0.0
    tip_high = 0.0
    if family != "flat":
        standing = skirt - (height - depth)
        if skirt > 0 and standing > 0:
            typical = standing
        elif family == "spheroid":
            typical = min(inner / 2, depth * 0.5)
        else:
            typical = min(inner * (1.8 if micro else 0.8), depth * 0.5)
        # A depth of 0 is a bottom that begins at the rim.
        bulge = depth - rec.num0("bottom_transition_depth_mm", depth - min(typical, depth * 0.9))
    bulge = max(0.0, min(bulge, depth))
    if family == "conical" and bulge > 0:
        tip = min(inner, rec.num0("bottom_inner_diameter_mm", inner * (0.36 if micro else 0.25))) / 2
        tip_high = min(tip, bulge * 0.5)
    collar_high = min(rec.opt("collar_height_mm") or 0.0, height * 0.3)
    collar = max(outer, rec.num("collar_outer_diameter_mm", outer + 1.2)) if collar_high > 0 else outer
    cap_top = rec.opt("height_with_cap_mm")
    rise = rec.opt("cap_projection_above_rim_mm")
    cap_width = rec.opt("cap_outer_diameter_mm")
    widest = rec.opt("outer_diameter_with_cap_mm")
    across = rec.opt("width_with_hinge_mm")
    capped = rec.flag("has_cap") or (cap_top is not None and cap_top > height) or (rise is not None and rise > 0)
    # How the cap closes: a lid on a hinge with a plug in the bore, a plug under a head, or a cup over the rim.
    style = ""
    if capped:
        kind = rec.word("cap_type")
        hinge = rec.record.get("has_cap_hinge")
        if hinge is True:
            style = "hinged"
        elif kind == "snap" and hinge is not False:
            rec.assumed["has_cap_hinge"] = True
            style = "hinged"
        elif kind == "push" or rec.word("thread_type") == "internal":
            style = "plug"
        else:
            style = "over"
    septum = capped and rec.word("cap_type")[:6] == "septum"
    top = height
    if capped:
        if cap_top is not None and cap_top > height:
            top = cap_top
        elif rise is not None and rise > 0:
            top = height + rise
        else:
            top = height + rec.stand_in("cap_projection_above_rim_mm", 2.0 if style == "hinged" else 3.0)
    if cap_width is not None and cap_width > 0:
        cap = cap_width
    elif widest is not None and widest > outer:
        cap = widest
    elif style == "hinged" and across is not None and across > 0:
        # The width across cap and hinge is known: the cap leaves room for the hinge.
        cap = rec.stand_in("cap_outer_diameter_mm", min(collar + 1.6, max(outer, across - 1.0)))
    elif style == "hinged":
        cap = rec.stand_in("cap_outer_diameter_mm", collar + 1.6)
    elif style == "plug":
        cap = rec.stand_in("cap_outer_diameter_mm", collar)
    elif capped:
        cap = rec.stand_in("cap_outer_diameter_mm", collar + 2.4)
    else:
        cap = outer
    reach = cap / 2
    if style == "hinged":
        if across is not None and across > 0:
            reach = across - cap / 2
        else:
            reach = rec.stand_in("width_with_hinge_mm", cap + max(2.0, outer * 0.45)) - cap / 2
        reach = max(reach, cap / 2 + 1.0)
    s = min(34.0, 380 / top, 200 / max(outer, collar, cap, cap / 2 + reach))
    c.scale = s
    ro = outer / 2 * s
    ri = inner / 2 * s
    rt = collar / 2 * s
    rim = -height * s
    neck = rim + collar_high * s
    low = -(height - depth) * s
    turn = low - bulge * s
    thick = -low  # of the floor
    # A shaped bottom too low to see is drawn flat, inside and outside alike.
    drawn = family if bulge * s >= 0.5 else "flat"
    c.plane(0, -max(ro, rt) - 40, max(ro, rt) + 40, "")
    inside = _tube_cup(0, rim, ri, turn, low, drawn, tip * s, tip_high * s)
    segs: list[Seg] = []
    if collar_high > 0:
        segs.append([0, -rt, neck])
        segs.append([0, -ro, neck])
    if skirt > 0:
        ring = -skirt * s
        floor = min(0.0, low + _WALL * s)
        under = floor - low
        segs.append([0, -ro, 0])
        segs.append([0, -ri, 0])
        # The hollow under the tube ends a wall below the shaped bottom, or at the top of the skirt if that is lower.
        edge = min(max(ring, turn + _WALL * s), floor - tip_high * s - under)
        hollow = max(ring, edge)
        segs.append([0, -ri, hollow])
        segs += _tube_cup(0, hollow, ri, edge, floor, drawn, min(tip * s + under, ri), tip_high * s + under)
        segs.append([0, ri, 0])
        segs.append([0, ro, 0])
        segs.append([0, ro, neck])
    else:
        segs += _tube_cup(0, neck, ro, max(neck, turn), 0, drawn, min(tip * s + thick, ro), tip_high * s + thick)
    if collar_high > 0:
        segs.append([0, rt, neck])
        segs.append([0, rt, rim])
    segs.append([0, ri, rim])
    segs += _reversed((-ri, rim), inside)
    c.path((-rt, rim), segs)
    if capped:
        rc = cap / 2 * s
        up = -top * s
        dent = min(ri, rc) * 0.45 if septum else 0.0
        if style == "over":
            roof = min(_WALL * 1.2, (top - height) * 0.6) * s
            hang = min(outer * 0.45 + 2.0, height * 0.2) * s
            pts: list[Point] = [(-rc, rim + hang), (-rc, up)]
            if dent > 0:
                pts += [(-dent, up), (-dent, up + roof * 0.5), (dent, up + roof * 0.5), (dent, up)]
            pts += [(rc, up), (rc, rim + hang), (rt, rim + hang), (rt, up + roof), (-rt, up + roof), (-rt, rim + hang)]
            c.poly(pts, "lid")
        elif style == "plug":
            plug = min(inner * 0.6 + 1.0, depth * 0.25) * s
            pts = [(-rc, rim), (-rc, up)]
            if dent > 0:
                pts += [(-dent, up), (-dent, up + (rim - up) * 0.5), (dent, up + (rim - up) * 0.5), (dent, up)]
            pts += [(rc, up), (rc, rim), (ri, rim), (ri, rim + plug), (-ri, rim + plug), (-ri, rim)]
            c.poly(pts, "lid")
        else:
            plug = min(inner * 0.45, depth * 0.15) * s
            wall = min(0.7 * s, ri * 0.3)
            band = min(0.6, (top - height) * 0.5) * s
            xh = reach * s
            join = neck + (0.0 if collar_high > 0 else 1.5 * s)
            c.poly([(-rc, rim), (-rc, up), (rc, up), (rc, rim), (ri, rim), (ri, rim + plug), (ri - wall, rim + plug),
                    (ri - wall, rim), (-ri + wall, rim), (-ri + wall, rim + plug), (-ri, rim + plug), (-ri, rim)], "lid")  # fmt: skip
            c.poly([(rc, up), (xh, up), (xh, join + band), (ro, join + band), (ro, join), (xh - band, join),
                    (xh - band, up + band), (rc, up + band)], "lid")  # fmt: skip
            c.h("width_with_hinge_mm", -rc, xh, up, up, "top")
        c.h("cap_outer_diameter_mm", -rc, rc, up, up, "top")
        if widest is not None:
            half = widest / 2 * s
            c.h("outer_diameter_with_cap_mm", -half, half, up, up, "top")
        c.v("cap_projection_above_rim_mm", up, rim, rc, rt, "right")
        c.v("height_with_cap_mm", up, 0, rc, ro, "right")
    if collar_high > 0:
        c.h("collar_outer_diameter_mm", -rt, rt, rim, rim, "top")
        c.v("collar_height_mm", rim, neck, -rt, -rt, "left")
    c.h("inner_diameter_mm", -ri, ri, rim, rim, "top")
    c.h("outer_diameter_mm", -ro, ro, 0 if skirt > 0 or drawn == "flat" else max(neck, turn), 0, "bottom")
    if drawn == "conical":
        c.h("bottom_inner_diameter_mm", -tip * s, tip * s, low - tip_high * s, low - tip_high * s, "bottom")
    c.v("height_mm", rim, 0, -rt, -ro if skirt > 0 or drawn == "flat" else 0, "left")
    c.v("inner_depth_mm", rim, low, ri, 0, "left")
    if family != "flat":
        c.v("bottom_transition_depth_mm", rim, turn, rt, ro, "right")
    if skirt > 0:
        c.v("skirt_height_mm", -skirt * s, 0, ro, ro, "right")
    c.caption = "Cut through the middle" + (", cap closed" if capped else "")
    return [c]


# Tube racks and tip boxes.


def _base(c: _Canvas, s: float, size: float, top: float, flange: float, step: float) -> None:
    """A rack or box from the front: a body on a flange that is ``step`` mm wider on each side."""
    if flange > 0:
        c.poly([(0, 0), (0, -flange * s), (step * s, -flange * s), (step * s, -top * s), ((size - step) * s, -top * s),
                ((size - step) * s, -flange * s), (size * s, -flange * s), (size * s, 0)])  # fmt: skip
    else:
        c.rect(0, -top * s, size * s, top * s)


def _grid_top(rec: _Rec, pal: Mapping[str, str], rack: bool) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    length = rec.num("length_mm", 127.76)
    width = rec.num("width_mm", 85.48)
    g = _Grid(rec, length, width)
    s = min(_SPAN / length, 400 / width)
    c.scale = s
    room = min(g.room_x(length), g.room_y(width))
    c.rrect(0, 0, length * s, width * s, min(3.18, width * 0.1) * s, "flange")
    c.rect(1.5 * s, 1.5 * s, (length - 3) * s, (width - 3) * s)
    shape = "circular"
    if rack:
        shape = rec.word("hole_shape") or "circular"
        a = rec.num("hole_opening_length_mm", room * 0.75)
        across = rec.opt("hole_opening_width_mm")
        b = across if across is not None and across > 0 and shape == "rectangular" else a
    else:
        a = b = rec.num("hole_diameter_mm", room * 0.7)
    # Holes are drawn no wider than the room a position has, whatever the record says.
    a = min(a, g.room_x(length) - 0.4)
    b = min(b, g.room_y(width) - 0.4)
    thin = 1.0 if g.room_x(length) * s >= 12 else 0.6
    row = 0
    while row < g.rows:
        col = 0
        while col < g.columns:
            x = (g.x + col * g.column_pitch) * s
            y = (g.y + row * g.row_pitch) * s
            if not g.on(col, row, length, width):
                pass
            elif shape == "circular":
                c.circle(x, y, a / 2 * s, "cavity", thin)
            else:
                c.rect(x - a / 2 * s, y - b / 2 * s, a * s, b * s, "cavity", thin)
            col += 1
        row += 1
    _grid_labels(c, g, s, 0, 0)
    _grid_dims(c, g, s, length, width, a / 2, b / 2)
    last = (g.x + (g.columns - 1) * g.column_pitch) * s
    below = (g.y + (g.rows - 1) * g.row_pitch) * s
    key = "hole_opening_length_mm" if rack else "hole_diameter_mm"
    c.h(key, last - a / 2 * s, last + a / 2 * s, g.y * s - b / 2 * s, g.y * s - b / 2 * s, "top")
    if rack and shape == "rectangular":
        c.v("hole_opening_width_mm", below - b / 2 * s, below + b / 2 * s, last + a / 2 * s, last + a / 2 * s, "right")
    c.caption = "From above, row A at the back"
    return [c]


def _rack_cross_section(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    length = rec.num("length_mm", 127.76)
    width = rec.num("width_mm", 85.48)
    height = rec.num("height_mm", 40.0)
    g = _Grid(rec, length, width)
    flange = min(rec.num0("flange_height_mm", 2.41), height * 0.5)
    hole = min(rec.num("hole_opening_length_mm", g.room_x(length) * 0.75), g.room_x(length) - 0.2)
    depth = min(rec.num("hole_depth_mm", height * 0.8), height)
    rim = rec.opt("seated_rim_z_mm")
    cap = rec.opt("seated_cap_top_z_mm")
    stands = rec.opt("tube_protrusion_mm")
    lidded = rec.opt("lidded_height_mm")
    tube_top = cap if cap is not None else (height + stands if stands is not None else rim)
    tube_rim = rim if rim is not None else tube_top
    highest = max(height, tube_top or 0.0, lidded or 0.0)
    s = min(_SPAN / length, 330 / highest)
    c.scale = s
    size = length * s
    top = -height * s
    c.plane(0, -60, size + 60)
    _base(c, s, length, height, flange, 1.5)
    floor = -(height - depth) * s
    i = 0
    while i < g.columns:
        x = (g.x + i * g.column_pitch) * s
        if x - hole / 2 * s > 1.5 * s and x + hole / 2 * s < size - 1.5 * s:
            c.poly([(x - hole / 2 * s, top), (x - hole / 2 * s, floor), (x + hole / 2 * s, floor),
                    (x + hole / 2 * s, top)], "cavity", 1.0, False, False)  # fmt: skip
        i += 1
    first = g.x * s
    last = (g.x + (g.columns - 1) * g.column_pitch) * s
    if tube_top is not None and tube_rim is not None and tube_top > height - depth:
        # The reference tube, seated in the first position: it stands on the floor of its hole, on a cone as tall
        # as half its width, or as the tube itself where that is shorter.
        half = (hole - 0.6) / 2 * s
        cone = max(0.0, min(half, floor + tube_rim * s))
        c.poly([(first - half, -tube_rim * s), (first - half, floor - cone), (first, floor), (first + half, floor - cone),
                (first + half, -tube_rim * s)], "cavity")  # fmt: skip
        if tube_top > tube_rim:
            c.rect(first - half - 1.5, -tube_top * s, 2 * half + 3, (tube_top - tube_rim) * s + 5, "lid")
        c.v("seated_rim_z_mm", -tube_rim * s, 0, first - half, 0, "left")
        c.v("seated_cap_top_z_mm", -tube_top * s, 0, first - half, 0, "left")
        c.v("tube_protrusion_mm", -tube_top * s, top, first + half, size, "right")
    if lidded is not None and lidded > height:
        c.poly([(3.0, top + 14), (3.0, -lidded * s), (size - 3, -lidded * s), (size - 3, top + 14)], "none", 1.0, True,
               False)  # fmt: skip
    grip = rec.opt("default_grip_offset_mm")
    if grip is not None and grip > 0 and grip < height:
        inset = 1.5 * s if grip > flange else 0.0
        _grip(c, inset, size - inset, -grip * s)
        c.v("default_grip_offset_mm", -grip * s, 0, inset - 26, 0, "left")
    c.h("hole_opening_length_mm", last - hole / 2 * s, last + hole / 2 * s, top, top, "top")
    c.h("a1_center_x_mm", 0, first, 0, top, "top", "left")
    c.h("length_mm", 0, size, 0, 0, "bottom")
    c.v("hole_depth_mm", top, floor, last + hole / 2 * s, size, "right")
    if flange > 0:
        c.v("flange_height_mm", -flange * s, 0, size, size, "right")
    c.v("height_mm", top, 0, size - 1.5 * s, size, "right")
    if lidded is not None and lidded > height:
        c.v("lidded_height_mm", -lidded * s, 0, size - 3, size, "right")
    c.caption = "Cut along the length through row A" + (
        ", lid dashed" if lidded is not None and lidded > height else ""
    )
    return [c]


def _box_cross_section(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    length = rec.num("length_mm", 127.76)
    width = rec.num("width_mm", 85.48)
    g = _Grid(rec, length, width)
    loaded = rec.opt("height_mm")
    deck_known = rec.opt("tip_deck_height_mm")
    stands = rec.opt("tip_protrusion_mm")
    if deck_known is not None and deck_known > 0:
        deck = deck_known
    elif loaded is not None and stands is not None and loaded > stands:
        deck = loaded - stands
    else:
        deck = rec.stand_in("tip_deck_height_mm", loaded * 0.77 if loaded is not None and loaded > 0 else 50.0)
    if loaded is not None and loaded > deck:
        height = loaded
    elif stands is not None:
        height = deck + stands
    else:
        height = deck + rec.stand_in("tip_protrusion_mm", deck * 0.3)
    flange = min(rec.num0("flange_height_mm", 2.41), deck * 0.5)
    hole = min(rec.num("hole_diameter_mm", g.room_x(length) * 0.7), g.room_x(length) - 0.4)
    below = rec.opt("hole_depth_mm")
    reach = min(below if below is not None and below > 0 else deck * 0.85, deck - _WALL)
    lidded = rec.opt("lidded_height_mm")
    layers = 1
    pitch = rec.opt("layer_pitch_mm")
    if rec.word("container_format") == "stacked_tips" and pitch is not None and pitch > 0:
        layers = rec.count("tip_layer_count", 1, 12)
    highest = max(height, lidded or 0.0)
    s = min(_SPAN / length, 330 / highest)
    c.scale = s
    size = length * s
    c.plane(0, -60, size + 60)
    step = 1.5
    wall = 1.5
    # The shell: walls, floor and the deck the tips hang from, with a hole at each position.
    segs: list[Seg] = []
    seated: list[float] = []
    if flange > 0:
        segs.append([0, 0, -flange * s])
        segs.append([0, step * s, -flange * s])
    segs.append([0, step * s, -deck * s])
    i = 0
    while i < g.columns:
        x = (g.x + i * g.column_pitch) * s
        if x - hole / 2 * s > (step + wall) * s and x + hole / 2 * s < size - (step + wall) * s:
            seated.append(x)
            segs.append([0, x - hole / 2 * s, -deck * s])
            segs.append([0, x - hole / 2 * s, -(deck - wall) * s])
            segs.append([0, x + hole / 2 * s, -(deck - wall) * s])
            segs.append([0, x + hole / 2 * s, -deck * s])
        i += 1
    segs.append([0, (length - step) * s, -deck * s])
    if flange > 0:
        segs.append([0, (length - step) * s, -flange * s])
        segs.append([0, size, -flange * s])
    segs.append([0, size, 0])
    c.path((0, 0), segs)
    c.rect(
        (step + wall) * s, -(deck - wall) * s, (length - 2 * step - 2 * wall) * s, (deck - 2 * wall) * s, "cavity", 1.0
    )
    # The deck and the height are the top layer's, so the other layers sit under it, lowest drawn first.
    layer = layers - 1
    while layer >= 0:
        down = layer * (pitch if pitch is not None else 0.0)
        low = min(reach, deck - down - _WALL)
        for x in seated if low > 0 else []:
            r = hole / 2 * s
            if layer > 0:
                c.poly([(x - r - 6, -(deck - down) * s), (x + r + 6, -(deck - down) * s)], "none", 1.2, False, False)
            c.poly([(x - r - 1.5, -(height - down) * s), (x + r + 1.5, -(height - down) * s), (x + r, -(deck - down) * s),
                    (x + 1.2, -(deck - down - low) * s), (x - 1.2, -(deck - down - low) * s), (x - r, -(deck - down) * s)],
                   "cavity", 0.8)  # fmt: skip
        layer -= 1
    if lidded is not None and lidded > height:
        c.poly([(3.0, -deck * s + 14), (3.0, -lidded * s), (size - 3, -lidded * s), (size - 3, -deck * s + 14)], "none",
               1.0, True, False)  # fmt: skip
    grip = rec.opt("default_grip_offset_mm")
    if grip is not None and grip > 0 and grip < deck:
        inset = step * s if grip > flange else 0.0
        _grip(c, inset, size - inset, -grip * s)
        c.v("default_grip_offset_mm", -grip * s, 0, inset - 26, 0, "left")
    first = g.x * s
    last = (g.x + (g.columns - 1) * g.column_pitch) * s
    c.h("hole_diameter_mm", last - hole / 2 * s, last + hole / 2 * s, -height * s, -height * s, "top")
    c.h("a1_center_x_mm", 0, first, 0, -height * s, "top", "left")
    c.h("length_mm", 0, size, 0, 0, "bottom")
    c.v("tip_protrusion_mm", -height * s, -deck * s, first, 0, "left")
    if layers > 1 and pitch is not None and pitch < deck:
        c.v("layer_pitch_mm", -deck * s, -(deck - pitch) * s, step * s, first - hole / 2 * s - 6, "left")
    c.v("hole_depth_mm", -deck * s, -(deck - reach) * s, last, size, "right")
    if flange > 0:
        c.v("flange_height_mm", -flange * s, 0, size, size, "right")
    c.v("tip_deck_height_mm", -deck * s, 0, size - step * s, size, "right")
    c.v("height_mm", -height * s, 0, last + hole / 2 * s, size, "right")
    if lidded is not None and lidded > height:
        c.v("lidded_height_mm", -lidded * s, 0, size - 3, size, "right")
    c.caption = "Cut along the length through row A, tips seated" + (
        ", lid dashed" if lidded is not None and lidded > height else ""
    )
    return [c]


# Pipette tips.


def _tip_cross_section(rec: _Rec, pal: Mapping[str, str]) -> list[_Canvas]:
    c = _Canvas(rec, pal)
    length = rec.num("length_mm", 50.0)
    wide = rec.num("shaft_outer_diameter_mm", max(4.0, min(8.5, length * 0.09)))
    bore = min(wide - 0.2, rec.num("shaft_inner_diameter_mm", wide - 1.6))
    narrow = min(wide, rec.num("tip_outer_diameter_mm", max(0.7, wide * 0.12)))
    orifice = min(narrow - 0.05, rec.num("tip_inner_diameter_mm", narrow * 0.55))
    s = min(40.0, 400 / length, 150 / wide)
    c.scale = s
    collar = min(length * 0.16, wide * 2.2) * s
    end = length * s
    for side in (-1, 1):
        c.poly([(side * wide / 2 * s, 0), (side * bore / 2 * s, 0), (side * bore / 2 * s * 0.92, collar),
                (side * orifice / 2 * s, end), (side * narrow / 2 * s, end), (side * wide / 2 * s * 0.95, collar)],
               "shade")  # fmt: skip
    c.line(0, -12, 0, end + 12, "grey", "10 3 2 3")
    if rec.flag("has_filter"):
        a = bore / 2 * s * 0.93
        b = bore / 2 * s * 0.9
        c.poly([(-a, collar * 0.75), (a, collar * 0.75), (b, collar * 1.1), (-b, collar * 1.1)], "accent")
        c.note("has_filter", a * 0.5, collar * 0.92, wide / 2 * s + 46, collar * 0.92, "start")
    c.h("shaft_inner_diameter_mm", -bore / 2 * s, bore / 2 * s, 0, 0, "top")
    c.h("shaft_outer_diameter_mm", -wide / 2 * s, wide / 2 * s, 0, 0, "top")
    c.h("tip_inner_diameter_mm", -orifice / 2 * s, orifice / 2 * s, end, end, "bottom")
    c.h("tip_outer_diameter_mm", -narrow / 2 * s, narrow / 2 * s, end, end, "bottom")
    c.v("length_mm", 0, end, -wide / 2 * s, -narrow / 2 * s, "left")
    mounted = rec.opt("mounted_length_mm")
    if mounted is not None and mounted > 0 and mounted <= length:
        datum = end - mounted * s
        c.line(-wide / 2 * s - 22, datum, wide / 2 * s + 22, datum, "grey", "8 3 2 3")
        c.text(-wide / 2 * s - 26, datum + 4, "Head datum", "end", "grey")
        c.v("mounted_length_mm", datum, end, wide / 2 * s + 22, narrow / 2 * s, "right")
    c.caption = "Cut through the middle, wide end up"
    return [c]


def _render(slug: str, record: Mapping[str, Any], view: str, theme: Any, assume: Mapping[str, Any] | None) -> list[Any]:
    if slug not in DRAWING_VIEWS:
        raise ValueError("Unknown labware type: " + slug)
    name = view if view != "" else DRAWING_VIEWS[slug][0]
    if name not in DRAWING_VIEWS[slug]:
        raise ValueError("Unknown view of " + slug + ": " + name)
    pal = dict(THEMES["light"])
    if isinstance(theme, str):
        if theme not in THEMES:
            raise ValueError("Unknown theme: " + theme)
        pal = dict(THEMES[theme])
    else:
        for key in theme:
            pal[key] = theme[key]
        if "background" in theme and "cavity" not in theme:
            pal["cavity"] = theme["background"]
    rec = _Rec(slug, record, assume if assume is not None else {})
    caption = ""
    if slug == "plate":
        if name == "top":
            panels = _plate_top(rec, pal)
        elif name == "front":
            panels = _plate_side(rec, pal, True)
        elif name == "side":
            panels = _plate_side(rec, pal, False)
        elif name == "cross-section":
            panels = _plate_cross_section(rec, pal)
        elif name == "well-cross-section":
            panels = _plate_well(rec, pal)
        else:
            panels = _plate_stacked(rec, pal)
    elif slug == "lid":
        panels = _lid_top(rec, pal) if name == "top" else _lid_cross_section(rec, pal)
    elif slug == "tube":
        panels = _tube_cross_section(rec, pal)
    elif slug == "tube_rack":
        panels = _grid_top(rec, pal, True) if name == "top" else _rack_cross_section(rec, pal)
    elif slug == "pipette_tip":
        panels = _tip_cross_section(rec, pal)
    else:
        panels = _grid_top(rec, pal, False) if name == "top" else _box_cross_section(rec, pal)
    if len(panels) == 1:
        caption = panels[0].caption + "."
        panels[0].caption = ""
    else:
        caption = ""
    item = record.get("name")
    title = _TITLES[slug] + (" " + item if isinstance(item, str) and item != "" else "") + ": " + name
    return [_sheet(rec, pal, name, title, panels, caption), sorted(rec.assumed)]


_TITLES = {
    "plate": "Plate",
    "lid": "Lid",
    "tube": "Tube",
    "tube_rack": "Tube rack",
    "pipette_tip": "Pipette tip",
    "pipette_tip_box": "Pipette tip box",
}


def _plain(record: Any) -> Mapping[str, Any]:
    return record.model_dump() if hasattr(record, "model_dump") else record


def draw_labware(
    slug: str,
    record: Any,
    view: str = "",
    *,
    theme: str | Mapping[str, str] = "light",
    assume: Mapping[str, float] | None = None,
) -> str:
    """One view of a record as an SVG document.

    Args:
        slug: The labware type, such as ``plate``.
        record: A definition from this package, or a mapping with the same keys.
        view: One of ``DRAWING_VIEWS[slug]``. Empty for the first.
        theme: ``light``, ``dark``, or a mapping from the color roles in ``THEMES`` to replace in the light theme.
        assume: Values to draw for fields the record leaves out, by key, in place of this module's typical ones.
            The drawing still says that they were not published.
    """
    return _render(slug, _plain(record), view, theme, assume)[0]


def assumed_fields(slug: str, record: Any, view: str = "") -> list[str]:
    """Keys of the fields a typical value stands in for, in one view or, without ``view``, in any of them."""
    keys: dict[str, bool] = {}
    for name in DRAWING_VIEWS.get(slug, ()) if view == "" else (view,):
        for key in _render(slug, _plain(record), name, "light", None)[1]:
            keys[key] = True
    return sorted(keys)


_LABELS.update(
    {
        "plate": {
            "length_mm": "Length",
            "width_mm": "Width",
            "height_mm": "Height",
            "flange_height_mm": "Flange Height",
            "flange_center_projection_length_mm": "Flange Center Projection Length",
            "flange_center_projection_height_mm": "Flange Center Projection Height",
            "lidded_height_mm": "Lidded Height",
            "well_bottom_clearance_mm": "Well Bottom Clearance",
            "skirt_type": "Skirt Type",
            "semi_skirt_drop_mm": "Semi-Skirt Drop",
            "top_of_flange_length_mm": "Top of Flange Length",
            "top_of_flange_width_mm": "Top of Flange Width",
            "skirt_above_flange_length_mm": "Skirt Above Flange Length",
            "skirt_above_flange_width_mm": "Skirt Above Flange Width",
            "top_of_plate_length_mm": "Top of Plate Length",
            "top_of_plate_width_mm": "Top of Plate Width",
            "deck_thickness_mm": "Deck Thickness",
            "rows": "Rows",
            "columns": "Columns",
            "a1_center_x_mm": "A1 Center X",
            "a1_center_y_mm": "A1 Center Y",
            "row_pitch_mm": "Row Pitch",
            "column_pitch_mm": "Column Pitch",
            "well_opening_shape": "Well Opening Shape",
            "well_length_mm": "Well Length",
            "well_width_mm": "Well Width",
            "well_opening_corner_radius_mm": "Well Opening Corner Radius",
            "well_depth_mm": "Well Depth",
            "well_bottom_shape": "Well Bottom Shape",
            "well_bottom_edge_length_mm": "Well Bottom Edge Length",
            "well_bottom_edge_width_mm": "Well Bottom Edge Width",
            "well_bottom_transition_depth_mm": "Well Bottom Transition Depth",
            "well_bottom_fillet_radius_mm": "Well Bottom Fillet Radius",
            "well_bottom_thickness_um": "Well Bottom Thickness",
            "well_wall_thickness_mm": "Well Wall Thickness",
            "well_bottom_elevation_mm": "Well Bottom Elevation",
            "floor_feature_shape": "Floor Feature Shape",
            "floor_rows": "Floor Rows",
            "floor_columns": "Floor Columns",
            "floor_first_center_x_mm": "Floor First Center X",
            "floor_first_center_y_mm": "Floor First Center Y",
            "floor_row_pitch_mm": "Floor Row Pitch",
            "floor_column_pitch_mm": "Floor Column Pitch",
            "stack_pitch_mm": "Stack Pitch",
            "lidded_stack_pitch_mm": "Lidded Stack Pitch",
            "default_grip_offset_mm": "Default Grip Offset",
            "default_lid_grip_offset_mm": "Default Lid Grip Offset",
            "nw_corner_notch": "NW Corner Notch",
            "ne_corner_notch": "NE Corner Notch",
            "sw_corner_notch": "SW Corner Notch",
            "se_corner_notch": "SE Corner Notch",
            "notch_depth_mm": "Notch Depth",
            "well_chimney_height_mm": "Well Chimney Height",
            "well_chimney_thickness_mm": "Well Chimney Thickness",
            "perimeter_wall_height_mm": "Perimeter Wall Height",
            "perimeter_wall_thickness_mm": "Perimeter Wall Thickness",
        },
        "lid": {
            "length_mm": "Length",
            "width_mm": "Width",
            "height_mm": "Height",
            "inner_length_mm": "Inner Length",
            "inner_width_mm": "Inner Width",
            "inner_depth_mm": "Inner Depth",
            "stack_pitch_mm": "Stack Pitch",
            "default_grip_offset_mm": "Default Grip Offset",
            "nw_corner_notch": "NW Corner Notch",
            "ne_corner_notch": "NE Corner Notch",
            "sw_corner_notch": "SW Corner Notch",
            "se_corner_notch": "SE Corner Notch",
            "notch_depth_mm": "Notch Depth",
        },
        "tube": {
            "height_mm": "Height",
            "height_with_cap_mm": "Height With Cap",
            "outer_diameter_mm": "Outer Diameter",
            "outer_diameter_with_cap_mm": "Outer Diameter With Cap",
            "inner_diameter_mm": "Inner Diameter",
            "inner_depth_mm": "Inner Depth",
            "bottom_transition_depth_mm": "Bottom Transition Depth",
            "bottom_inner_diameter_mm": "Bottom Inner Diameter",
            "skirt_height_mm": "Skirt Height",
            "bottom_shape": "Bottom Shape",
            "collar_height_mm": "Collar Height",
            "collar_outer_diameter_mm": "Collar Outer Diameter",
            "has_cap": "Has Cap",
            "has_cap_hinge": "Cap Hinge",
            "cap_projection_above_rim_mm": "Cap Projection Above Rim",
            "cap_outer_diameter_mm": "Cap Outer Diameter",
            "width_with_hinge_mm": "Width With Hinge",
        },
        "tube_rack": {
            "length_mm": "Length",
            "width_mm": "Width",
            "height_mm": "Height",
            "flange_height_mm": "Flange Height",
            "stack_pitch_mm": "Stack Pitch",
            "lidded_height_mm": "Lidded Height",
            "rows": "Rows",
            "columns": "Columns",
            "a1_center_x_mm": "A1 Center X",
            "a1_center_y_mm": "A1 Center Y",
            "row_pitch_mm": "Row Pitch",
            "column_pitch_mm": "Column Pitch",
            "hole_shape": "Hole Shape",
            "hole_opening_length_mm": "Hole Opening Length",
            "hole_opening_width_mm": "Hole Opening Width",
            "hole_depth_mm": "Hole Depth",
            "tube_protrusion_mm": "Tube Protrusion",
            "seated_rim_z_mm": "Seated Rim Z",
            "seated_cap_top_z_mm": "Seated Cap Top Z",
            "default_grip_offset_mm": "Default Grip Offset",
        },
        "pipette_tip": {
            "length_mm": "Length",
            "mounted_length_mm": "Mounted Length",
            "shaft_outer_diameter_mm": "Shaft Outer Diameter",
            "shaft_inner_diameter_mm": "Shaft Inner Diameter",
            "tip_outer_diameter_mm": "Tip Outer Diameter",
            "tip_inner_diameter_mm": "Tip Inner Diameter",
            "has_filter": "Has Filter",
        },
        "pipette_tip_box": {
            "container_format": "Container Format",
            "tip_layer_count": "Tip Layer Count",
            "length_mm": "Length",
            "width_mm": "Width",
            "tip_deck_height_mm": "Tip Deck Height",
            "height_mm": "Height",
            "lidded_height_mm": "Lidded Height",
            "flange_height_mm": "Flange Height",
            "stack_pitch_mm": "Stack Pitch",
            "layer_pitch_mm": "Layer Pitch",
            "rows": "Rows",
            "columns": "Columns",
            "a1_center_x_mm": "A1 Center X",
            "a1_center_y_mm": "A1 Center Y",
            "row_pitch_mm": "Row Pitch",
            "column_pitch_mm": "Column Pitch",
            "hole_diameter_mm": "Hole Diameter",
            "hole_depth_mm": "Hole Depth",
            "tip_protrusion_mm": "Tip Protrusion",
            "default_grip_offset_mm": "Default Grip Offset",
        },
    }
)
