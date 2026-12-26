"""The labeled drawings on the reference pages. Schematic, not to scale."""

from __future__ import annotations

from collections.abc import Mapping

from .model import LabwareType
from .svg import FILL, GREY, LIQUID, SHADE, Drawing

Labels = Mapping[str, str]
FLANGE, FLANGE_INK = "#fed7aa", "#c2410c"
SKIRT, SKIRT_INK = "#bbf7d0", "#15803d"
"""Fill and text colors that tell the flange and the skirt apart on the parts drawing."""


def _grip_markers(d: Drawing, left: float, right: float, y: float) -> None:
    """Inward chevrons touch the two walls at the measured grip height."""
    for tip, outward in ((left, -1), (right, 1)):
        tail = tip + 14 * outward
        d.poly(
            [(tail, y - 13), (tip, y), (tail, y + 13), (tail, y + 8), (tip + 5 * outward, y), (tail, y - 8)],
            SHADE,
        )
        d.line(tip + 34 * outward, y, tail, y, GREY, "8 3 2 3")


def _body(d: Drawing, x: float, base: float, w: float, flange: float, top: float, fill: str = FILL) -> None:
    """Outline of a flanged item from the front: ``x`` and ``w`` at the base, ``flange`` and ``top`` as levels."""
    r = x + w
    d.poly(
        [
            (x, base),
            (x + 6, flange),
            (x + 22, flange),
            (x + 30, top),
            (r - 30, top),
            (r - 22, flange),
            (r - 6, flange),
            (r, base),
        ],
        fill,
    )


def _plate_parts(labels: Labels) -> Drawing:
    """One sheet that names the parts the other drawings measure: the flange in orange, the skirt in green."""
    d = Drawing("plate-parts", "The parts of a plate: flange, skirt, top deck and wells", 1010, 1290, labels)

    def name(key: str) -> str:
        return labels[key].split(" (")[0]

    # A skirted plate in section: the skirt runs from the top deck down to the flange.
    d.text(30, 40, "A. Skirted plate, cut along its length", "start", bold=True)
    d.text(30, 60, f"The skirt reaches the flange, so {name('semi_skirt_drop_mm')} is 0.", "start", SKIRT_INK)
    left, right, deck, flange, base, wall = 110, 790, 250, 470, 520, 12
    d.plane(base, 40, 990)
    wells = [left + 92 + i * 135 for i in range(4)]
    outline: list[tuple[float, float]] = [(left + 34, deck)]
    for x in wells:
        outline += [(x, deck), (x + 6, 440), (x + 84, 440), (x + 90, deck)]
    outline += [(right - 34, deck), (right - 44, deck + wall)]
    for x in reversed(wells):
        outline += [(x + 100, deck + wall), (x + 94, 450), (x - 4, 450), (x - 10, deck + wall)]
    d.poly([*outline, (left + 44, deck + wall)])
    for s, x in ((1, left), (-1, right)):
        d.poly(
            [(x + s * 24, flange), (x + s * 34, deck), (x + s * 44, deck + wall), (x + s * 34, flange + wall)], SKIRT
        )
        d.poly(
            [
                (x, base),
                (x + s * 6, flange),
                (x + s * 24, flange),
                (x + s * 34, flange + wall),
                (x + s * 15, flange + wall),
                (x + s * 10, base),
            ],
            FLANGE,
        )
    d.h("top_of_flange_length_mm", left + 6, right - 6, 105, flange)
    d.h("skirt_above_flange_length_mm", left + 24, right - 24, 150, flange)
    d.h("top_of_plate_length_mm", left + 34, right - 34, 195, deck)
    d.h("length_mm", left, right, 565, base, side="below")
    d.v("flange_height_mm", flange, base, right + 35, right - 6, right)
    d.v("height_mm", deck, base, right + 150, right - 34, right)
    d.text(left + 16, 360, "skirt", "end", SKIRT_INK, bold=True)
    d.text(right - 16, 360, "skirt", "start", SKIRT_INK, bold=True)
    d.text(left - 12, 500, "flange", "end", FLANGE_INK, bold=True)
    d.text((wells[0] + 90 + wells[1]) / 2, deck - 8, "top deck", color=GREY)
    for x in wells[:2]:
        d.text(x + 45, 350, "well", color=GREY)

    # The same plate from the front: the flange can rise at the center of a long side.
    d.text(
        30,
        655,
        "B. The same plate from the front: the flange can rise at the center of a long side",
        "start",
        bold=True,
    )
    x, r, top, flange, raised, base = 250, 750, 725, 855, 801, 885
    center = (x + r) / 2
    d.plane(base, 40, 990)
    d.poly([(x + 22, flange), (x + 30, top), (r - 30, top), (r - 22, flange)], SKIRT)
    d.poly(
        [
            (x, base),
            (x + 6, flange),
            (center - 66, flange),
            (center - 66, raised),
            (center + 66, raised),
            (center + 66, flange),
            (r - 6, flange),
            (r, base),
        ],
        FLANGE,
    )
    d.h("flange_center_projection_length_mm", center - 66, center + 66, 700, raised)
    d.v("flange_height_mm", flange, base, x - 37, x + 6, x, side="left")
    d.v("flange_center_projection_height_mm", raised, base, r + 35, center + 66, r)
    d.text(x + 110, 790, "skirt", color=SKIRT_INK, bold=True)
    d.text(x + 110, 875, "flange", color=FLANGE_INK, bold=True)

    # A semi-skirted plate in section: the skirt hangs from the deck and there is no flange.
    d.text(30, 965, "C. Semi-skirted PCR plate, cut through its edge", "start", bold=True)
    deck, under, skirt, base = 1020, 1032, 1140, 1250
    d.plane(base, 40, 990)
    wells = [350, 580]
    outline = [(260, deck)]
    for x in wells:
        outline += [(x, deck), (x + 8, 1120), (x + 40, 1240), (x + 70, 1240), (x + 102, 1120), (x + 110, deck)]
    outline += [(780, deck), (780, under)]
    for x in reversed(wells):
        outline += [(x + 120, under), (x + 112, 1122), (x + 78, base), (x + 32, base), (x - 2, 1122), (x - 10, under)]
    d.poly([*outline, (272, under)])
    d.poly([(260, skirt), (260, deck), (272, under), (272, skirt)], SKIRT)
    d.v("semi_skirt_drop_mm", deck, skirt, 220, 260, side="left")
    d.v("deck_thickness_mm", deck, under, 810, 780)
    # The right wall of the second well, a little below the deck.
    d.h("well_wall_thickness_mm", 684, 695, 1090, side="right")
    d.text(310, deck - 8, "top deck", color=GREY)
    d.text(266, skirt + 18, "semi-skirt", color=SKIRT_INK, bold=True)
    for x in wells:
        d.text(x + 55, 1090, "well", color=GREY)
    d.text(800, 1190, "No flange at the base:", "start", FLANGE_INK)
    d.text(800, 1208, f"{name('flange_height_mm')} is 0.", "start", FLANGE_INK)
    return d


def _plate_side(labels: Labels, name: str, title: str, axis: str) -> Drawing:
    d = Drawing(name, title, 860, 420, labels)
    x, r = (240, 620) if axis == "length" else (290, 570)
    base, flange, top = 335, 285, 165
    d.plane(base, 110, 850)
    _body(d, x, base, r - x, flange, top)
    d.h(f"top_of_plate_{axis}_mm", x + 30, r - 30, 130, top)
    d.h(f"skirt_above_flange_{axis}_mm", x + 22, r - 22, 95, flange)
    d.h(f"top_of_flange_{axis}_mm", x + 6, r - 6, 60, flange)
    d.h(f"{axis}_mm", x, r, 375, base, side="below")
    if axis == "length":
        _grip_markers(d, x + 26, r - 26, 225)
        d.v("default_grip_offset_mm", 225, base, 185, x - 5, x, side="left")
        d.v("flange_height_mm", flange, base, 655, r - 6, r)
        d.v("height_mm", top, base, 740, r - 30, r)
    return d


def _plate_flange_projection(labels: Labels) -> Drawing:
    d = Drawing(
        "plate-flange-projection", "Front view of the centered flange projection on a long side", 900, 295, labels
    )
    x, r, base, flange, raised = 170, 710, 250, 220, 166
    center = (x + r) / 2
    left, right = center - 66, center + 66
    d.plane(base, 40, 870)
    _body(d, x, base, r - x, flange, 82)
    # The raised center is continuous with the flange on either side.
    d.poly(
        [
            (x, base),
            (x + 6, flange),
            (left, flange),
            (left, raised),
            (right, raised),
            (right, flange),
            (r - 6, flange),
            (r, base),
        ],
        SHADE,
    )
    d.line(center, 68, center, base + 12, GREY, "10 3 2 3")
    d.h("flange_center_projection_length_mm", left, right, 47, raised)
    d.v("flange_height_mm", flange, base, 133, x + 6, x, side="left")
    d.v("flange_center_projection_height_mm", raised, base, 745, right, r)
    return d


def _grid_top(labels: Labels, name: str, title: str) -> Drawing:
    d = Drawing(name, title, 860, 530, labels)
    s, x, y = 4.2, 170, 80
    w, h = 127.76 * s, 85.48 * s
    d.rect(x, y, w, h)
    d.rect(x + 9, y + 9, w - 18, h - 18, LIQUID)
    ax, ay, p = x + 14.38 * s, y + 11.24 * s, 9 * s
    for row in range(8):
        for col in range(12):
            d.circle(ax + col * p, ay + row * p, 13, FILL)
    d.text(ax, ay + 4, "A1", bold=True)
    d.text(ax + 11 * p, ay + 4, "A12")
    d.text(ax, ay + 7 * p + 4, "H1")
    d.h("a1_center_x_mm", x, ax, y - 25, y, ay - 13)
    d.v("a1_center_y_mm", y, ay, x - 30, x, ax - 13, side="left")
    d.h("column_pitch_mm", ax + 5 * p, ax + 6 * p, y - 25, ay - 13)
    d.v("row_pitch_mm", ay + 4 * p, ay + 5 * p, x - 30, ax - 13, side="left")
    d.h("length_mm", x, x + w, y + h + 28, y + h, side="below")
    d.v("width_mm", y, y + h, x + w + 28, x + w)
    d.text(x + w / 2, 20, "Back (row A side)", color=GREY)
    d.text(x + w / 2, y + h + 72, "Front", color=GREY)
    return d


def _notch_labels(d: Drawing, x: int, y: int, w: int, h: int, n: int, inset: int = 0) -> None:
    """Point to the midpoint of each chamfer, allowing for a wider flange underneath."""
    m = inset + n / 2
    d.note("nw_corner_notch", x + m, y + m, x - 12, y - 14, "end")
    d.note("sw_corner_notch", x + m, y + h - m, x - 12, y + h + 14, "end")
    d.note("ne_corner_notch", x + w - m, y + m, x + w + 12, y - 14, "start")
    d.note("se_corner_notch", x + w - m, y + h - m, x + w + 12, y + h + 14, "start")


def _plate_notches(labels: Labels) -> Drawing:
    d = Drawing("plate-notches", "Corner notches, from above and from the front", 860, 330, labels)
    x, y, w, h, n = 150, 60, 260, 175, 22
    d.rect(x, y, w, h)
    a, b, c, e = x + 9, y + 9, x + w - 9, y + h - 9
    d.poly([(a + n, b), (c - n, b), (c, b + n), (c, e - n), (c - n, e), (a + n, e), (a, e - n), (a, b + n)], LIQUID)
    d.circle(a + 32, b + 32, 11, FILL)
    d.text(a + 32, b + 36, "A1", bold=True)
    _notch_labels(d, x, y, w, h, n, inset=9)
    d.text(x + w / 2, 300, "From above", color=GREY)
    fx, fr, base, flange, top = 590, 750, 235, 200, 90
    d.plane(base, 560, 800, "")
    d.poly([(fx, base), (fx + 5, flange), (fr - 5, flange), (fr, base)])
    d.poly([(fx + 14, flange), (fx + 14, top), (fr - 14, top), (fr - 14, flange)])
    d.poly([(fx + 14, flange), (fx + 14, top), (fx + 32, top), (fx + 32, flange)], SHADE)
    d.poly([(fr - 14, flange), (fr - 14, top), (fr - 32, top), (fr - 32, flange)], SHADE)
    d.v("notch_depth_mm", top, flange, 772, fr - 14, fr - 5)
    d.text((fx + fr) / 2, 300, "From the front, notches shaded", color=GREY)
    return d


def _plate_well(labels: Labels) -> Drawing:
    d = Drawing("plate-well", "One well, cut through the middle and from above", 1020, 480, labels)
    top, edge, tip, under, base = 90, 260, 335, 353, 415
    x, r, inset = 150, 400, 22
    mid = (x + r) / 2
    d.plane(base, 40, 600)
    d.poly([(x - 45, top), (x, top), (x + inset, edge), (mid, tip), (r - inset, edge), (r, top), (r + 45, top), (r + 45, top + 16),
            (r + 16, top + 16), (r - inset + 16, edge + 8), (mid + 20, under), (mid - 20, under), (x + inset - 16, edge + 8),
            (x - 16, top + 16), (x - 45, top + 16)])  # fmt: skip
    d.h("well_length_mm", x, r, 55, top)
    d.h("well_bottom_edge_length_mm", x + inset, r - inset, edge)
    d.v("well_bottom_transition_depth_mm", top, edge, 485, r + 45, r - inset + 14)
    d.v("well_depth_mm", top, tip, 590, r + 45, mid)
    d.v("well_bottom_thickness_um", tip, under, 105, mid, mid - 20, side="left")
    d.v("well_bottom_clearance_mm", under, base, 340, mid + 20, side="right")
    d.text(mid, 465, "Cut through the well", color=GREY)
    u, v, w, h = 710, 140, 190, 170
    d.rect(u, v, w, h, LIQUID)
    d.poly([(u + 22, v + 28), (u + w - 22, v + 28), (u + w - 22, v + h - 28), (u + 22, v + h - 28)], "none", dash=True)
    d.h("well_length_mm", u, u + w, 100, v)
    d.v("well_width_mm", v, v + h, 935, u + w)
    d.v("well_bottom_edge_width_mm", v + 28, v + h - 28, u + 38, None, None, side="right")
    d.h("well_bottom_edge_length_mm", u + 22, u + w - 22, 340, v + h - 28, side="below")
    d.text(u + w / 2, 400, "The same well from above.", color=GREY)
    d.text(u + w / 2, 418, "Dashed: where the shaped bottom begins", color=GREY)
    return d


def _plate_shapes(labels: Labels) -> Drawing:
    d = Drawing("plate-well-shapes", "Well Length and Well Width for each well opening shape", 910, 230, labels)
    for i, shape in enumerate(("circular", "square", "rectangular", "diamond")):
        c, m = 155 + i * 215, 105
        a, b = (62, 38) if shape == "rectangular" else (40, 40)
        if shape == "circular":
            d.circle(c, m, 40)
        elif shape == "diamond":
            d.poly([(c, m - 40), (c + 40, m), (c, m + 40), (c - 40, m)], LIQUID)
        else:
            d.rect(c - a, m - b, 2 * a, 2 * b, LIQUID)
        d.h("well_length_mm", c - a, c + a, 45, m if shape in ("circular", "diamond") else m - b)
        d.v("well_width_mm", m - b, m + b, c - a - 12, c if shape in ("circular", "diamond") else c - a, side="left")
        d.text(c, 180, shape, bold=True)
        d.text(c, 198, {"circular": "diameter", "diamond": "corner to corner"}.get(shape, "side to side"), color=GREY)
    return d


def _plate_elevation(labels: Labels) -> Drawing:
    d = Drawing("plate-elevation", "Inside floor elevations across a flat-bottom plate", 840, 305, labels)
    base, nominal, low, high = 240, 158, 178, 138
    d.plane(base, 40, 805)
    # Exaggerate the difference between the two extreme wells on the same plate.
    d.path(
        "M180 240 V50 H220 V158 H320 V50 H360 V178 H460 V50 H500 V138 H600 V50 H640 V240 H625 V65 "
        "H615 V153 H485 V65 H475 V193 H345 V65 H335 V173 H205 V65 H195 V240 Z"
    )
    for c, y, label in ((270, nominal, "Nominal"), (410, low, "Lowest"), (550, high, "Highest")):
        d.text(c, 22, label, color=GREY)
        d.line(c, 32, c, y, GREY, "8 3 2 3")
    d.v("well_bottom_elevation_mm", nominal, base, 142, 270, 180, side="left")
    d.v("well_bottom_elevation_variation_mm", high, low, 688, 550, 410)
    d.text(410, 285, "Inside floors on one plate, with the differences exaggerated", color=GREY)
    return d


def _plate_radii(labels: Labels) -> Drawing:
    d = Drawing("plate-radii", "Well bottom fillet in section and opening corner from above", 860, 280, labels)
    # Radius to the tangent point on the wall. The flat center of a C-bottom remains visible.
    d.path(
        "M80 35 H95 V163 A42 42 0 0 0 137 205 H293 A42 42 0 0 0 335 163 V35 H350 V163 "
        "A57 57 0 0 1 293 220 H137 A57 57 0 0 1 80 163 Z"
    )
    d.line(137, 153, 137, 205, GREY, "5 3")
    d.h("well_bottom_fillet_radius_mm", 95, 137, 163, side="right")
    d.text(215, 255, "C-bottom in section", color=GREY)
    d.rect(495, 25, 300, 205)
    d.path(
        "M552 40 H738 A42 42 0 0 1 780 82 V173 A42 42 0 0 1 738 215 "
        "H552 A42 42 0 0 1 510 173 V82 A42 42 0 0 1 552 40 Z",
        LIQUID,
    )
    d.line(552, 40, 552, 92, GREY, "5 3")
    d.h("well_opening_corner_radius_mm", 510, 552, 82, side="right")
    d.text(645, 255, "Rounded rectangle from above", color=GREY)
    return d


def _plate_floor(labels: Labels) -> Drawing:
    d = Drawing("plate-floor", "One reservoir cavity with a patterned floor, from above", 820, 415, labels)
    x, y, pitch = 220, 100, 64
    d.rect(x - 18, y - 18, 6 * pitch + 36, 4 * pitch + 36)
    d.rect(x, y, 6 * pitch, 4 * pitch, LIQUID)
    for row in range(4):
        for col in range(6):
            a, b = x + col * pitch, y + row * pitch
            d.line(a, b, a + pitch, b + pitch, SHADE)
            d.line(a, b + pitch, a + pitch, b, SHADE)
            d.circle(a + pitch / 2, b + pitch / 2, 2, GREY)
    cx, cy = x + pitch / 2, y + pitch / 2
    d.h("floor_first_center_x_mm", x, cx, 50, y, cy, side="left")
    d.v("floor_first_center_y_mm", y, cy, 165, x, cx, side="left")
    d.h("floor_column_pitch_mm", cx, cx + pitch, 50, cy, side="right")
    d.v("floor_row_pitch_mm", cy, cy + pitch, 165, cx, side="left")
    d.text(x + 3 * pitch, 401, "One opening, with a dot at the center of each floor feature", color=GREY)
    return d


def _plate_chimneys(labels: Labels) -> Drawing:
    d = Drawing("plate-chimneys", "Raised rims, cut through the edge of the plate", 930, 420, labels)
    deck, rim, wall, base = 190, 140, 100, 365
    d.plane(base, 130, 900)
    # Perimeter wall followed by the deck with two collared wells.
    outline: list[tuple[float, float]] = [(190, base), (190, wall), (208, wall), (208, deck)]
    for x in (290, 550):
        outline += [
            (x, deck),
            (x, rim),
            (x + 16, rim),
            (x + 22, 300),
            (x + 108, 300),
            (x + 114, rim),
            (x + 130, rim),
            (x + 130, deck),
        ]
    outline += [(720, deck), (720, deck + 14)]
    for x in (550, 290):
        outline += [(x + 126, deck + 14), (x + 120, 314), (x + 10, 314), (x + 4, deck + 14)]
    d.poly([*outline, (208, deck + 14), (208, base)])
    d.v("perimeter_wall_height_mm", wall, deck, 160, 190, side="left")
    d.h("perimeter_wall_thickness_mm", 190, 208, 65, wall, side="right")
    d.h("well_chimney_thickness_mm", 404, 420, 115, rim, side="right")
    d.v("well_chimney_height_mm", rim, deck, 445, 420, None)
    d.v("well_depth_mm", rim, 300, 755, 680, 658)
    d.v("height_mm", wall, base, 850, 212, 780)
    d.text(249, deck - 6, "top deck", color=GREY)
    d.text(355, 340, "well", color=GREY)
    d.text(615, 340, "well", color=GREY)
    return d


def _plate_semi_skirt(labels: Labels) -> Drawing:
    d = Drawing("plate-semi-skirt", "A semi-skirted plate, cut through its edge", 930, 420, labels)
    deck, under, skirt, base = 130, 142, 250, 360
    d.plane(base, 130, 900)
    # The skirt hangs from the deck's edge; the wells hang under the deck as tubes and reach the resting plane.
    wells = (290, 520)
    outline: list[tuple[float, float]] = [(200, skirt), (200, deck)]
    for x in wells:
        outline += [(x, deck), (x + 8, 230), (x + 40, 350), (x + 70, 350), (x + 102, 230), (x + 110, deck)]
    outline += [(720, deck), (720, under)]
    for x in reversed(wells):
        outline += [(x + 120, under), (x + 112, 232), (x + 78, base), (x + 32, base), (x - 2, 232), (x - 10, under)]
    d.poly([*outline, (212, under), (212, skirt)])
    d.v("semi_skirt_drop_mm", deck, skirt, 160, 200, side="left")
    d.v("deck_thickness_mm", deck, under, 750, 720)
    # The left wall of the second well, a little below the deck.
    d.h("well_wall_thickness_mm", 515, 526, 200, side="left")
    d.v("height_mm", deck, base, 860, 724, 602)
    d.text(250, deck - 6, "top deck", color=GREY)
    d.text(206, skirt + 18, "semi-skirt", color=GREY)
    d.text(345, 200, "well", color=GREY)
    d.text(575, 200, "well", color=GREY)
    return d


def _lid(d: Drawing, x: float, w: float, top: float, bottom: float, dash: bool = False) -> None:
    d.poly([(x, bottom), (x, top), (x + w, top), (x + w, bottom), (x + w - 5, bottom), (x + w - 5, top + 5), (x + 5, top + 5), (x + 5, bottom)],
           "#bfdbfe", dash)  # fmt: skip


def _plate_lids(labels: Labels) -> Drawing:
    d = Drawing("plate-lids", "Lids: height, gripping and lifting", 860, 340, labels)
    base, flange, top = 285, 250, 170
    d.plane(base, 60, 810)
    for x in (190, 560):
        _body(d, x, base, 170, flange, top)
    _lid(d, 213, 124, top - 8, top + 24)
    _grip_markers(d, 213, 337, 178)
    d.v("lidded_height_mm", top - 8, base, 400, 337, 360)
    d.v("default_lid_grip_offset_mm", 178, base, 135, 180, 190, side="left")
    _lid(d, 583, 124, top - 8, top + 24, dash=True)
    _lid(d, 583, 124, 82, 114)
    d.v("lid_lift_height_mm", 82, top - 8, 750, 707)
    d.text(275, 325, "Lid seated and gripped", color=GREY)
    d.text(645, 325, "Lid raised (dashed: seated)", color=GREY)
    return d


def _lid_opening(labels: Labels) -> Drawing:
    d = Drawing("lid-opening", "Loose lid from below, showing the clear opening and outside spans", 820, 420, labels)
    x, y, w, h, wall = 166, 68, 458, 278, 16
    d.rect(x, y, w, h, "#bfdbfe")
    d.rect(x + wall, y + wall, w - 2 * wall, h - 2 * wall, LIQUID)
    d.h("length_mm", x, x + w, 35, y)
    d.v("width_mm", y, y + h, x - 36, x, side="left")
    d.h("inner_length_mm", x + wall, x + w - wall, y + h + 32, y + h - wall, side="below")
    d.v("inner_width_mm", y + wall, y + h - wall, x + w + 36, x + w - wall)
    d.text(x + w / 2, y + h / 2, "Lower opening", color=GREY)
    return d


def _lid_notches(labels: Labels) -> Drawing:
    d = Drawing("lid-notches", "Lid corner notches in the orientation of the covered item", 980, 330, labels)
    x, y, w, h, n = 150, 60, 260, 175, 22
    r, bottom = x + w, y + h
    d.poly(
        [
            (x + n, y),
            (r - n, y),
            (r, y + n),
            (r, bottom - n),
            (r - n, bottom),
            (x + n, bottom),
            (x, bottom - n),
            (x, y + n),
        ],
        "#bfdbfe",
    )
    _notch_labels(d, x, y, w, h, n)
    d.text(x + w / 2, 32, "Back (row A side)", color=GREY)
    d.text(x + 26, y + 36, "A1 below", "start", GREY)
    d.text(x + w / 2, 262, "Front", color=GREY)
    d.text(x + w / 2, 300, "From above", color=GREY)

    fx, top, base = 585, 108, 188
    d.plane(base, fx - 32, fx + w + 55, "")
    d.rect(fx, top, w, base - top, "#bfdbfe")
    for side in (fx, fx + w - n):
        d.rect(side, top, n, base - top, SHADE)
    d.v("notch_depth_mm", top, base, fx + w + 30, fx + w)
    d.text(fx + w / 2, 300, "From the front, full-height notches shaded", color=GREY)
    return d


def _lid_stack(labels: Labels) -> Drawing:
    d = Drawing(
        "lid-stack", "A loose lid and a stack of identical nesting lids, cut through the middle", 940, 340, labels
    )
    single, stack = 140, 510
    base, height, pitch, width, wall, inset = 275, 98, 72, 280, 10, 18
    d.plane(base, 40, 910)
    # The lower rim of each lid rests on the shoulder of the one below it.
    for x, count in ((single, 1), (stack, 3)):
        r = x + width
        a, b = x + inset, r - inset
        for i in range(count):
            bottom = base - i * pitch
            step, top = bottom - pitch, bottom - height
            d.poly(
                [
                    (x, bottom),
                    (x, step),
                    (a, step),
                    (a, top),
                    (b, top),
                    (b, step),
                    (r, step),
                    (r, bottom),
                    (r - wall, bottom),
                    (r - wall, step + wall),
                    (b - wall, step + wall),
                    (b - wall, top + wall),
                    (a + wall, top + wall),
                    (a + wall, step + wall),
                    (x + wall, step + wall),
                    (x + wall, bottom),
                ],
                "#bfdbfe",
            )
    d.v("height_mm", base - height, base, single - 35, single + inset, single, side="left")
    d.v("inner_depth_mm", base - height + wall, base, single + width / 2)
    for bottom in (base, base - pitch):
        d.v("stack_pitch_mm", bottom - pitch, bottom, stack + width + 35, stack + width)
    d.text(single + width / 2, 319, "Loose lid", color=GREY)
    d.text(stack + width / 2, 319, "Three stacked lids", color=GREY)
    return d


def _lid_grip(labels: Labels) -> Drawing:
    d = Drawing("lid-grip", "Grip height of a loose lid resting open side down", 760, 190, labels)
    left, right, top, grip, base = 208, 636, 42, 94, 146
    d.plane(base, 55, 722, "Lid resting plane")
    _lid(d, left, right - left, top, base)
    _grip_markers(d, left, right, grip)
    d.line(left + 8, grip, right - 8, grip, GREY, "8 3 2 3")
    d.text((left + right) / 2, grip - 8, "Center of gripper pads", color=GREY)
    d.v("default_grip_offset_mm", grip, base, 135, left - 34, left, side="left")
    return d


def _stack(labels: Labels, name: str, title: str, *, lidded: bool = False, tips: bool = False) -> Drawing:
    d = Drawing(name, title, 900 if lidded else 560, 380, labels)
    base, h, add = 320, 100, 78
    d.plane(base, 60, 850 if lidded else 510)
    for i in range(3):
        y = base - i * add
        _body(d, 200, y, 170, y - 30, y - (add if tips else h))
    if tips:
        # Seated tips stand above the deck, inside the box above.
        for i in range(3):
            y = base - (i + 1) * add
            for c in (255, 285, 315):
                d.poly([(c - 9, y - 22), (c + 9, y - 22), (c + 7, y), (c - 7, y)], LIQUID, dash=i < 2)
    top = base - 2 * add
    d.v("stack_pitch_mm", base - add, base, 410, 370)
    d.v("stack_pitch_mm", top, base - add, 410, 370)
    d.v("height_mm", top - h, top, 165, 230, 200, side="left")
    d.text(285, 362, "Without lids", color=GREY)
    if lidded:
        above = base - 90
        for y in (base, above):
            _body(d, 580, y, 170, y - 30, y - h)
            _lid(d, 603, 124, y - h - 8, y - h + 20)
        d.v("lidded_stack_pitch_mm", above, base, 772, 750)
        d.v("lidded_height_mm", above - h - 8, above, 550, 603, 580, side="left")
        d.text(665, 362, "With lids", color=GREY)
    return d


def _tube(labels: Labels) -> Drawing:
    d = Drawing("tube-section", "A tube without and with its cap, cut through the middle", 900, 500, labels)
    base, rim, skirt = 400, 130, 335
    d.plane(base, 60, 850, "")
    for x in (260, 590):
        r, m = x + 90, x + 45
        d.poly([(x, base), (x, rim), (x + 9, rim), (x + 9, 320), (m, 378), (r - 9, 320), (r - 9, rim), (r, rim), (r, base), (r - 9, base),
                (r - 9, skirt), (m + 6, 392), (m - 6, 392), (x + 9, skirt), (x + 9, base)])  # fmt: skip
    d.h("inner_diameter_mm", 269, 341, 95, rim)
    d.h("outer_diameter_mm", 260, 350, 435, base, side="below")
    d.v("height_mm", rim, base, 210, 260, side="left")
    d.v("inner_depth_mm", rim, 378, 365, 350, 305)
    d.v("skirt_height_mm", skirt, base, 390, 350)
    d.text(305, 485, "Cap removed", color=GREY)
    x = 590
    d.poly(
        [
            (x - 14, 180),
            (x - 14, 85),
            (x + 104, 85),
            (x + 104, 180),
            (x + 92, 180),
            (x + 92, 126),
            (x - 2, 126),
            (x - 2, 180),
        ],
        "#bfdbfe",
    )
    d.h("cap_outer_diameter_mm", x - 14, x + 104, 50, 85)
    d.h("outer_diameter_with_cap_mm", x - 14, x + 104, 435, 180, side="below")
    d.v("height_with_cap_mm", 85, base, 545, x - 14, x, side="left")
    d.v("cap_projection_above_rim_mm", 85, rim, 735, x + 104, x + 92)
    d.text(635, 485, "Cap closed", color=GREY)
    return d


def _tube_collar(labels: Labels) -> Drawing:
    d = Drawing("tube-collar", "A tube with a collar and a hinged cap, cut through the middle", 960, 520, labels)
    base, rim, collar, edge, tip = 420, 120, 142, 260, 400
    d.plane(base, 60, 910, "")
    for m in (300, 700):
        d.poly([(m - 56, rim), (m - 56, collar), (m - 45, collar), (m - 45, edge), (m - 20, base), (m + 20, base), (m + 45, edge),
                (m + 45, collar), (m + 56, collar), (m + 56, rim), (m + 36, rim), (m + 36, edge), (m + 12, tip), (m - 12, tip),
                (m - 36, edge), (m - 36, rim)])  # fmt: skip
    d.h("collar_outer_diameter_mm", 244, 356, 85, rim)
    d.v("collar_height_mm", rim, collar, 205, 244, side="left")
    d.v("bottom_transition_depth_mm", rim, edge, 395, 356, 345)
    d.h("bottom_inner_diameter_mm", 288, 312, 455, tip, side="below")
    d.text(300, 505, "Cap removed", color=GREY)
    m = 700
    # The lid with its plug in the bore, the tab for opening it and the hinge that joins it to the collar.
    d.poly([(m - 68, 98), (m + 60, 98), (m + 60, rim), (m + 36, rim), (m + 36, 150), (m + 29, 150), (m + 29, rim),
            (m - 29, rim), (m - 29, 150), (m - 36, 150), (m - 36, rim), (m - 60, rim), (m - 60, 104), (m - 68, 104)], "#bfdbfe")  # fmt: skip
    d.poly([(m + 60, 98), (m + 98, 98), (m + 98, 146), (m + 56, 146), (m + 56, 138), (m + 90, 138), (m + 90, 106),
            (m + 60, 106)], "#bfdbfe")  # fmt: skip
    d.h("width_with_hinge_mm", m - 68, m + 98, 60, 98)
    d.note("has_cap_hinge", m + 94, 122, m + 125, 190, "start")
    d.text(m, 505, "Cap closed", color=GREY)
    return d


def _rack_side(labels: Labels) -> Drawing:
    d = Drawing("tube_rack-side", "Rack from the front, with the right half cut open", 930, 420, labels)
    x, r, base, flange, top = 250, 630, 335, 295, 165
    d.plane(base, 110, 900)
    d.poly(
        [
            (x, base),
            (x, flange),
            (x + 14, flange),
            (x + 14, top),
            (r - 14, top),
            (r - 14, flange),
            (r, flange),
            (r, base),
        ]
    )
    for c in (485, 555):
        d.rect(c, top, 40, 115, LIQUID)
    # A capped tube seated in the second hole.
    d.poly([(559, 135), (591, 135), (591, 262), (575, 279), (559, 262)])
    d.rect(557, 122, 36, 26, "#bfdbfe")
    d.line(445, top, 445, base, GREY, "10 3 2 3")
    d.poly([(x + 6, 185), (x + 6, 100), (r - 6, 100), (r - 6, 185)], "none", dash=True, closed=False)
    d.text(330, 118, "lid (dashed)", color=GREY)
    _grip_markers(d, x + 14, r - 14, 225)
    d.v("default_grip_offset_mm", 225, base, 195, x - 16, x, side="left")
    d.h("hole_opening_length_mm", 485, 525, 140, top, side="left")
    d.text(440, 65, "For a round hole, the opening length along X is its diameter.", color=GREY)
    d.v("hole_depth_mm", top, 280, 475, 485, side="left")
    d.v("tube_protrusion_mm", 122, top, 655, 593, r - 14)
    d.v("flange_height_mm", flange, base, 655, r)
    d.v("height_mm", top, base, 755, r - 14, r)
    d.v("lidded_height_mm", 100, base, 820, r - 6, r)
    d.h("length_mm", x, r, 375, base, side="below")
    return d


def _rack_fit(labels: Labels) -> Drawing:
    d = Drawing("tube_rack-fit", "Rack opening and seated tube heights without a rack lid", 960, 345, labels)
    d.rect(50, 92, 220, 180)
    d.rect(80, 122, 160, 120, LIQUID)
    d.h("hole_opening_length_mm", 80, 240, 63, 122)
    d.v("hole_opening_width_mm", 122, 242, 294, 240)

    # The same tube seated twice, with and without its cap.
    base, rim, cap = 275, 81, 48
    d.plane(base, 418, 890)
    d.rect(535, 140, 240, base - 140)
    for x in (565, 685):
        d.rect(x - 4, 140, 68, 115, LIQUID)
        d.rect(x, rim, 60, 255 - rim)
        d.rect(x + 8, rim, 44, 244 - rim, LIQUID)
    d.rect(678, cap, 74, 58, "#bfdbfe")
    d.v("seated_rim_z_mm", rim, base, 492, 565, 535, side="left")
    d.v("seated_cap_top_z_mm", cap, base, 803, 752, 775)
    d.text(160, 320, "Opening from above", color=GREY)
    d.text(655, 320, "Reference tube seated in the rack", color=GREY)
    return d


def _tip(labels: Labels) -> Drawing:
    d = Drawing("pipette_tip-section", "A tip, cut through the middle", 760, 470, labels)
    m, top, end = 330, 110, 380
    d.poly([(m - 50, top), (m - 38, top), (m - 30, 190), (m - 14, end), (m - 26, end), (m - 44, 190)], SHADE)
    d.poly([(m + 50, top), (m + 38, top), (m + 30, 190), (m + 14, end), (m + 26, end), (m + 44, 190)], SHADE)
    d.poly([(m - 32, 172), (m + 32, 172), (m + 30, 190), (m - 30, 190)], "#fde68a")
    d.line(m, top - 15, m, end + 15, GREY, "10 3 2 3")
    d.note("has_filter", m + 12, 181, 470, 181, "start")
    d.h("shaft_inner_diameter_mm", m - 38, m + 38, 80, top)
    d.h("shaft_outer_diameter_mm", m - 50, m + 50, 45, top)
    d.h("tip_inner_diameter_mm", m - 14, m + 14, 405, end, side="below")
    d.h("tip_outer_diameter_mm", m - 26, m + 26, 440, end, side="below")
    d.v("length_mm", top, end, 220, m - 50, m - 26, side="left")
    d.text(m + 70, top + 6, "Wide end, fits on the pipette", "start", GREY)
    d.text(m + 70, end, "Narrow end, enters the well", "start", GREY)
    return d


def _mounted_tip(labels: Labels) -> Drawing:
    d = Drawing("pipette_tip-mounted", "Tip mounted on its reference head", 540, 350, labels)
    d.rect(158, 30, 124, 48, SHADE)
    d.poly([(192, 78), (248, 78), (243, 152), (197, 152)], "#bfdbfe")
    d.path("M185 105 H194 L198 160 L214 308 H208 L189 160 Z")
    d.path("M255 105 H246 L242 160 L226 308 H232 L251 160 Z")
    d.plane(152, 25, 290, "")
    d.text(150, 143, "Head datum", "end", GREY)
    d.v("mounted_length_mm", 152, 308, 342, 250, 232)
    d.text(220, 331, "Orifice", color=GREY)
    return d


def _box_layers(labels: Labels) -> Drawing:
    d = Drawing("pipette_tip_box-layers", "Deck spacing within a stack of nested tip layers", 550, 365, labels)
    for y in (201, 132, 63):
        d.rect(82, y, 260, 12)
        for c in (130, 212, 294):
            d.poly([(c - 23, y - 27), (c + 23, y - 27), (c + 5, y + 120), (c - 5, y + 120)], LIQUID)
    for y in (63, 132):
        d.v("layer_pitch_mm", y, y + 69, 386, 342)
    d.text(212, 348, "Three decks in one stack", color=GREY)
    return d


def _box_side(labels: Labels) -> Drawing:
    d = Drawing("pipette_tip_box-side", "Tip box from the front, with the right half cut open", 1010, 460, labels)
    x, r, base, flange, top, tips = 260, 640, 385, 345, 215, 165
    d.plane(base, 110, 985)
    d.poly([(x, base), (x, flange), (x + 14, flange), (x + 14, top), (450, top), (450, base)])
    d.poly([(450, base), (450, 372), (r - 12, 372), (r - 12, 352), (r - 28, 345), (r - 28, top + 12), (450, top + 12), (450, top),
            (r - 14, top), (r - 14, flange), (r, flange), (r, base)])  # fmt: skip
    for c in (300, 340, 380, 420):
        d.poly([(c - 13, tips), (c + 13, tips), (c + 10, top), (c - 10, top)], LIQUID)
    for c in (490, 580):
        d.rect(c - 14, top - 1, 28, 14, LIQUID)
    d.poly([(567, tips), (593, tips), (586, 270), (583, 340), (577, 340), (574, 270)], LIQUID)
    d.line(450, top - 10, 450, base, GREY, "10 3 2 3")
    d.poly([(x + 6, 240), (x + 6, 110), (r - 6, 110), (r - 6, 240)], "none", dash=True, closed=False)
    d.text(330, 128, "lid (dashed)", color=GREY)
    _grip_markers(d, x + 14, r - 14, 285)
    d.v("default_grip_offset_mm", 285, base, 195, x - 16, x, side="left")
    d.v("tip_protrusion_mm", tips, top, 235, 287, x + 14, side="left")
    d.h("hole_diameter_mm", 476, 504, 190, top)
    d.v("hole_depth_mm", top, 372, 490, None, None)
    d.v("flange_height_mm", flange, base, 660, r)
    d.v("tip_deck_height_mm", top, base, 758, r - 14, r)
    d.v("height_mm", tips, base, 838, 593, r)
    d.v("lidded_height_mm", 110, base, 900, r - 6, r)
    d.h("length_mm", x, r, 425, base, side="below")
    return d


def drawings(t: LabwareType) -> list[Drawing]:
    """Every drawing for one labware type, in page order."""
    labels = {f.key: f.label for f in t.fields}
    if t.slug == "plate":
        return [
            _plate_parts(labels),
            _plate_side(labels, "plate-front", "Plate from the front: heights and lengths along X", "length"),
            _plate_side(labels, "plate-side", "Plate from the side: widths along Y", "width"),
            _plate_flange_projection(labels),
            _grid_top(labels, "plate-top", "Plate from above: footprint and well positions"),
            _plate_well(labels),
            _plate_shapes(labels),
            _plate_elevation(labels),
            _plate_radii(labels),
            _plate_floor(labels),
            _plate_chimneys(labels),
            _plate_semi_skirt(labels),
            _plate_notches(labels),
            _plate_lids(labels),
            _stack(labels, "plate-stack", "Plates in a stack", lidded=True),
        ]
    if t.slug == "lid":
        return [_lid_opening(labels), _lid_stack(labels), _lid_notches(labels), _lid_grip(labels)]
    if t.slug == "tube":
        return [_tube(labels), _tube_collar(labels)]
    if t.slug == "tube_rack":
        return [
            _rack_side(labels),
            _rack_fit(labels),
            _grid_top(labels, "tube_rack-top", "Rack from above: footprint and tube positions"),
            _stack(labels, "tube_rack-stack", "Racks in a stack"),
        ]
    if t.slug == "pipette_tip":
        return [_tip(labels), _mounted_tip(labels)]
    return [
        _box_side(labels),
        _box_layers(labels),
        _grid_top(labels, "pipette_tip_box-top", "Tip box from above: footprint and tip positions"),
        _stack(
            labels, "pipette_tip_box-stack", "Tip boxes in a stack; tips reach into the box above (dashed)", tips=True
        ),
    ]
