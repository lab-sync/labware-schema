"""A small canvas for dimensioned drawings. Every dimension names the field it shows."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from xml.sax.saxutils import escape

INK, FILL, SHADE, BLUE, GREY, LIQUID = "#1f2937", "#e5e7eb", "#9ca3af", "#1d4ed8", "#6b7280", "#ffffff"
SIZE = 13
CHAR = 0.56
"""Width of an average character of the label font, as a share of its size."""
SMALL = 26
"""A dimension shorter than this gets its arrows on the outside."""


@dataclass
class Drawing:
    """One drawing. Coordinates are pixels, Y down."""

    name: str
    title: str
    width: int
    height: int
    labels: Mapping[str, str]
    parts: list[str] = field(default_factory=list)
    keys: set[str] = field(default_factory=set)
    boxes: list[tuple[str, float, float, float, float]] = field(default_factory=list)

    def poly(
        self, points: list[tuple[float, float]], fill: str = FILL, dash: bool = False, closed: bool = True
    ) -> None:
        """An outline, filled unless ``fill`` is ``none``."""
        d = "M" + " L".join(f"{x:g} {y:g}" for x, y in points) + ("Z" if closed else "")
        self.path(d, fill, dash)

    def path(self, d: str, fill: str = FILL, dash: bool = False) -> None:
        """A free path."""
        style = ' stroke-dasharray="6 4"' if dash else ""
        self.parts.append(
            f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"{style}/>'
        )

    def rect(self, x: float, y: float, w: float, h: float, fill: str = FILL, dash: bool = False) -> None:
        """A rectangle."""
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, dash)

    def circle(self, x: float, y: float, r: float, fill: str = LIQUID, dash: bool = False) -> None:
        """A circle."""
        style = ' stroke-dasharray="4 3"' if dash else ""
        self.parts.append(
            f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" stroke="{INK}" stroke-width="1.2"{style}/>'
        )

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str = GREY, dash: str = "") -> None:
        """A thin line."""
        style = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" stroke="{color}" stroke-width="1" fill="none"{style}/>'
        )

    def plane(self, y: float, x1: float, x2: float, text: str = "Resting plane") -> None:
        """The surface an item stands on."""
        self.line(x1, y, x2, y, GREY, "10 4 2 4")
        if text:
            self.text(x2, y + 15, text, "end", GREY)

    def text(self, x: float, y: float, text: str, anchor: str = "middle", color: str = INK, bold: bool = False) -> None:
        """Text with its baseline at ``y``."""
        w = len(text) * SIZE * CHAR
        left = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        self.boxes.append((text, left, y - SIZE * 0.8, left + w, y + SIZE * 0.2))
        weight = ' font-weight="600"' if bold else ""
        self.parts.append(
            f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" fill="{color}"{weight}'
            f' stroke="#ffffff" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{escape(text)}</text>'
        )

    def _label(self, key: str) -> list[str]:
        label = self.labels[key].split(" (")[0]
        words, lines = label.split(), [""]
        for word in words:
            if lines[-1] and len(lines[-1]) + len(word) > 13:
                lines.append("")
            lines[-1] = f"{lines[-1]} {word}".strip()
        return lines

    def _arrow(self, x: float, y: float, dx: int, dy: int) -> str:
        """An arrow head at a point, pointing in the direction given."""
        a, b = 8, 3
        points = f"{x:g},{y:g} {x - dx * a + dy * b:g},{y - dy * a + dx * b:g} {x - dx * a - dy * b:g},{y - dy * a - dx * b:g}"
        return f'<polygon points="{points}" fill="{BLUE}"/>'

    def _begin(self, key: str) -> None:
        self.keys.add(key)
        self.parts.append(f'<g data-field="{key}">')

    def h(self, key: str, x1: float, x2: float, y: float, ext1: float | None = None, ext2: float | None = None,
          side: str = "above") -> None:  # fmt: skip
        """A horizontal dimension at ``y``, with extension lines to the feature. Label above, below, left or right."""
        self._begin(key)
        for x, ext in ((x1, ext1), (x2, ext2 if ext2 is not None else ext1)):
            if ext is not None:
                self.line(x, ext + (3 if y > ext else -3), x, y + (5 if y > ext else -5), "#93c5fd")
        small = x2 - x1 < SMALL
        a, b = (x1 - 20, x2 + 20) if small else (x1, x2)
        self.line(a, y, b, y, BLUE)
        self.parts += [self._arrow(x1, y, 1 if small else -1, 0), self._arrow(x2, y, -1 if small else 1, 0)]
        label = " ".join(self._label(key))
        if side in ("left", "right"):
            lines = self._label(key)
            x, anchor = (a - 5, "end") if side == "left" else (b + 5, "start")
            for i, text in enumerate(lines):
                self.text(x, y + 4 + (i - (len(lines) - 1) / 2) * 15, text, anchor, BLUE)
        else:
            self.text((x1 + x2) / 2, y - 6 if side == "above" else y + 16, label, "middle", BLUE)
        self.parts.append("</g>")

    def v(self, key: str, y1: float, y2: float, x: float, ext1: float | None = None, ext2: float | None = None,
          side: str = "right") -> None:  # fmt: skip
        """A vertical dimension at ``x`` from ``y1`` (upper) to ``y2`` (lower). Label on the left or right."""
        self._begin(key)
        for y, ext in ((y1, ext1), (y2, ext2 if ext2 is not None else ext1)):
            if ext is not None:
                self.line(ext + (3 if x > ext else -3), y, x + (5 if x > ext else -5), y, "#93c5fd")
        small = y2 - y1 < SMALL
        self.line(x, y1 - 20 if small else y1, x, y2 + 20 if small else y2, BLUE)
        self.parts += [self._arrow(x, y1, 0, 1 if small else -1), self._arrow(x, y2, 0, -1 if small else 1)]
        lines = self._label(key)
        tx, anchor = (x + 7, "start") if side == "right" else (x - 7, "end")
        for i, text in enumerate(lines):
            self.text(tx, (y1 + y2) / 2 + 4 + (i - (len(lines) - 1) / 2) * 15, text, anchor, BLUE)
        self.parts.append("</g>")

    def note(self, key: str, x: float, y: float, tx: float, ty: float, anchor: str) -> None:
        """A field that is not a distance, pointed at with a line."""
        self._begin(key)
        self.line(x, y, tx, ty, BLUE)
        self.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="3" fill="{BLUE}"/>')
        self.text(tx + {"start": 4, "end": -4}[anchor], ty + 4, self.labels[key].split(" (")[0], anchor, BLUE)
        self.parts.append("</g>")

    def problems(self) -> list[str]:
        """Labels that leave the canvas or run into each other."""
        out = []
        for i, (text, x1, y1, x2, y2) in enumerate(self.boxes):
            if x1 < 0 or y1 < 0 or x2 > self.width or y2 > self.height:
                out.append(f"{self.name}: {text!r} leaves the canvas")
            for other, a1, b1, a2, b2 in self.boxes[i + 1 :]:
                if x1 < a2 and a1 < x2 and y1 < b2 and b1 < y2:
                    out.append(f"{self.name}: {text!r} overlaps {other!r}")
        return out

    def svg(self) -> str:
        """The finished file."""
        return "\n".join(
            [
                (
                    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" width="{self.width}"'
                    f' height="{self.height}" font-family="Helvetica, Arial, sans-serif" font-size="{SIZE}" role="img">'
                ),
                f"<title>{escape(self.title)}</title>",
                f'<rect width="{self.width}" height="{self.height}" fill="#ffffff"/>',
                *self.parts,
                "</svg>",
                "",
            ]
        )
