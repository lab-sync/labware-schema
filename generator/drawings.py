"""The labeled drawings on the reference pages. Schematic, not to scale."""

from __future__ import annotations

from collections.abc import Mapping

from .model import LabwareType
from .svg import FILL, GREY, LIQUID, SHADE, Drawing

Labels = Mapping[str, str]


def _pads(d: Drawing, left: float, right: float, y: float) -> None:
    """Gripper pads holding an item at height ``y``."""
    for x in (left - 14, right):
        d.rect(x, y - 13, 14, 26, SHADE)
    d.line(left - 34, y, left - 14, y, GREY, "8 3 2 3")
    d.line(right + 14, y, right + 34, y, GREY, "8 3 2 3")


def _body(d: Drawing, x: float, base: float, w: float, skirt: float, top: float, fill: str = FILL) -> None:
    """Outline of a skirted item from the front: ``x`` and ``w`` at the base, ``skirt`` and ``top`` as levels."""
    r = x + w
    d.poly(
        [
            (x, base),
            (x + 6, skirt),
            (x + 22, skirt),
            (x + 30, top),
            (r - 30, top),
            (r - 22, skirt),
            (r - 6, skirt),
            (r, base),
        ],
        fill,
    )


def _plate_side(labels: Labels, name: str, title: str, axis: str) -> Drawing:
    d = Drawing(name, title, 860, 420, labels)
    x, r = (240, 620) if axis == "length" else (290, 570)
    base, skirt, top = 335, 285, 165
    d.plane(base, 110, 850)
    _body(d, x, base, r - x, skirt, top)
    d.h(f"top_of_plate_{axis}_mm", x + 30, r - 30, 130, top)
    d.h(f"above_skirt_{axis}_mm", x + 22, r - 22, 95, skirt)
    d.h(f"top_of_skirt_{axis}_mm", x + 6, r - 6, 60, skirt)
    d.h(f"{axis}_mm", x, r, 375, base, side="below")
    if axis == "length":
        _pads(d, x + 26, r - 26, 225)
        d.v("default_grip_offset_mm", 225, base, 185, x - 5, x, side="left")
        d.v("skirt_height_mm", skirt, base, 655, r - 6, r)
        d.v("height_mm", top, base, 740, r - 30, r)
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


def _plate_notches(labels: Labels) -> Drawing:
    d = Drawing("plate-notches", "Corner notches, from above and from the front", 860, 330, labels)
    x, y, w, h, n = 150, 60, 260, 175, 22
    d.rect(x, y, w, h)
    a, b, c, e = x + 9, y + 9, x + w - 9, y + h - 9
    d.poly([(a + n, b), (c - n, b), (c, b + n), (c, e - n), (c - n, e), (a + n, e), (a, e - n), (a, b + n)], LIQUID)
    d.circle(a + 32, b + 32, 11, FILL)
    d.text(a + 32, b + 36, "A1", bold=True)
    m = n / 2
    d.note("nw_corner_notch", a + m, b + m, x - 12, y - 14, "end")
    d.note("sw_corner_notch", a + m, e - m, x - 12, y + h + 14, "end")
    d.note("ne_corner_notch", c - m, b + m, x + w + 12, y - 14, "start")
    d.note("se_corner_notch", c - m, e - m, x + w + 12, y + h + 14, "start")
    d.text(x + w / 2, 300, "From above", color=GREY)
    fx, fr, base, skirt, top = 590, 750, 235, 200, 90
    d.plane(base, 560, 800, "")
    d.poly([(fx, base), (fx + 5, skirt), (fr - 5, skirt), (fr, base)])
    d.poly([(fx + 14, skirt), (fx + 14, top), (fr - 14, top), (fr - 14, skirt)])
    d.poly([(fx + 14, skirt), (fx + 14, top), (fx + 32, top), (fx + 32, skirt)], SHADE)
    d.poly([(fr - 14, skirt), (fr - 14, top), (fr - 32, top), (fr - 32, skirt)], SHADE)
    d.v("notch_depth_mm", top, skirt, 772, fr - 14, fr - 5)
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
    d.v("well_bottom_edge_depth_mm", top, edge, 485, r + 45, r - inset + 14)
    d.v("well_depth_mm", top, tip, 590, r + 45, mid)
    d.v("well_bottom_thickness_um", tip, under, 105, mid, mid - 20, side="left")
    d.v("plate_bottom_height_mm", under, base, 340, mid + 20, side="right")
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
    d = Drawing("plate-well-shapes", "What Well Length and Well Width mean for each well shape", 910, 230, labels)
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


def _plate_chimneys(labels: Labels) -> Drawing:
    d = Drawing("plate-chimneys", "Raised rims, cut through the edge of the plate", 930, 420, labels)
    deck, rim, wall, base = 190, 140, 100, 365
    d.plane(base, 130, 900)
    # Outer wall with the perimeter chimney, then the deck with two collared wells.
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
    d.v("plate_chimney_height_mm", wall, deck, 160, 190, side="left")
    d.h("plate_chimney_thickness_mm", 190, 208, 65, wall, side="right")
    d.h("well_chimney_thickness_mm", 404, 420, 115, rim, side="right")
    d.v("well_chimney_height_mm", rim, deck, 445, 420, None)
    d.v("well_depth_mm", rim, 300, 755, 680, 658)
    d.v("height_mm", wall, base, 850, 212, 780)
    d.text(249, deck - 6, "top deck", color=GREY)
    d.text(355, 340, "well", color=GREY)
    d.text(615, 340, "well", color=GREY)
    return d


def _lid(d: Drawing, x: float, w: float, top: float, bottom: float, dash: bool = False) -> None:
    d.poly([(x, bottom), (x, top), (x + w, top), (x + w, bottom), (x + w - 5, bottom), (x + w - 5, top + 5), (x + 5, top + 5), (x + 5, bottom)],
           "#bfdbfe", dash)  # fmt: skip


def _plate_lids(labels: Labels) -> Drawing:
    d = Drawing("plate-lids", "Lids: height, gripping and lifting", 860, 340, labels)
    base, skirt, top = 285, 250, 170
    d.plane(base, 60, 810)
    for x in (190, 560):
        _body(d, x, base, 170, skirt, top)
    _lid(d, 213, 124, top - 8, top + 24)
    _pads(d, 213, 337, 178)
    d.v("lidded_height_mm", top - 8, base, 400, 337, 360)
    d.v("default_lid_grip_offset_mm", 178, base, 135, 180, 190, side="left")
    _lid(d, 583, 124, top - 8, top + 24, dash=True)
    _lid(d, 583, 124, 82, 114)
    d.v("lid_lift_height_mm", 82, top - 8, 750, 707)
    d.text(275, 325, "Lid seated and gripped", color=GREY)
    d.text(645, 325, "Lid raised (dashed: seated)", color=GREY)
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
    d.v("stack_height_mm", base - add, base, 410, 370)
    d.v("stack_height_mm", top, base - add, 410, 370)
    d.v("height_mm", top - h, top, 165, 230, 200, side="left")
    d.text(285, 362, "Without lids", color=GREY)
    if lidded:
        above = base - 90
        for y in (base, above):
            _body(d, 580, y, 170, y - 30, y - h)
            _lid(d, 603, 124, y - h - 8, y - h + 20)
        d.v("lidded_stack_height_mm", above, base, 772, 750)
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
    d.v("cap_height_mm", 85, rim, 735, x + 104, x + 92)
    d.text(635, 485, "Cap closed", color=GREY)
    return d


def _rack_side(labels: Labels) -> Drawing:
    d = Drawing("tube_rack-side", "Rack from the front, with the right half cut open", 930, 420, labels)
    x, r, base, skirt, top = 250, 630, 335, 295, 165
    d.plane(base, 110, 900)
    d.poly(
        [(x, base), (x, skirt), (x + 14, skirt), (x + 14, top), (r - 14, top), (r - 14, skirt), (r, skirt), (r, base)]
    )
    for c in (485, 555):
        d.rect(c, top, 40, 115, LIQUID)
    # A capped tube seated in the second hole.
    d.poly([(559, 135), (591, 135), (591, 262), (575, 279), (559, 262)])
    d.rect(557, 122, 36, 26, "#bfdbfe")
    d.line(445, top, 445, base, GREY, "10 3 2 3")
    d.poly([(x + 6, 185), (x + 6, 100), (r - 6, 100), (r - 6, 185)], "none", dash=True, closed=False)
    d.text(330, 118, "lid (dashed)", color=GREY)
    _pads(d, x + 14, r - 14, 225)
    d.v("default_grip_offset_mm", 225, base, 195, x - 16, x, side="left")
    d.h("hole_diameter_mm", 485, 525, 140, top)
    d.v("hole_depth_mm", top, 280, 475, 485, side="left")
    d.v("tube_protrusion_mm", 122, top, 655, 593, r - 14)
    d.v("skirt_height_mm", skirt, base, 655, r)
    d.v("height_mm", top, base, 755, r - 14, r)
    d.v("lidded_height_mm", 100, base, 820, r - 6, r)
    d.h("length_mm", x, r, 375, base, side="below")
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


def _box_side(labels: Labels) -> Drawing:
    d = Drawing("pipette_tip_box-side", "Tip box from the front, with the right half cut open", 1010, 460, labels)
    x, r, base, skirt, top, tips = 260, 640, 385, 345, 215, 165
    d.plane(base, 110, 985)
    d.poly([(x, base), (x, skirt), (x + 14, skirt), (x + 14, top), (450, top), (450, base)])
    d.poly([(450, base), (450, 372), (r - 12, 372), (r - 12, 352), (r - 28, 345), (r - 28, top + 12), (450, top + 12), (450, top),
            (r - 14, top), (r - 14, skirt), (r, skirt), (r, base)])  # fmt: skip
    for c in (300, 340, 380, 420):
        d.poly([(c - 13, tips), (c + 13, tips), (c + 10, top), (c - 10, top)], LIQUID)
    for c in (490, 580):
        d.rect(c - 14, top - 1, 28, 14, LIQUID)
    d.poly([(567, tips), (593, tips), (586, 270), (583, 340), (577, 340), (574, 270)], LIQUID)
    d.line(450, top - 10, 450, base, GREY, "10 3 2 3")
    d.poly([(x + 6, 240), (x + 6, 110), (r - 6, 110), (r - 6, 240)], "none", dash=True, closed=False)
    d.text(330, 128, "lid (dashed)", color=GREY)
    _pads(d, x + 14, r - 14, 285)
    d.v("default_grip_offset_mm", 285, base, 195, x - 16, x, side="left")
    d.v("tip_protrusion_mm", tips, top, 235, 287, x + 14, side="left")
    d.h("hole_diameter_mm", 476, 504, 190, top)
    d.v("hole_depth_mm", top, 372, 490, None, None)
    d.v("skirt_height_mm", skirt, base, 660, r)
    d.v("box_height_mm", top, base, 758, r - 14, r)
    d.v("height_mm", tips, base, 838, 593, r)
    d.v("lidded_height_mm", 110, base, 900, r - 6, r)
    d.h("length_mm", x, r, 425, base, side="below")
    return d


def drawings(t: LabwareType) -> list[Drawing]:
    """Every drawing for one labware type, in page order."""
    labels = {f.key: f.label for f in t.fields}
    if t.slug == "plate":
        return [
            _plate_side(labels, "plate-front", "Plate from the front: heights and lengths along X", "length"),
            _plate_side(labels, "plate-side", "Plate from the side: widths along Y", "width"),
            _grid_top(labels, "plate-top", "Plate from above: footprint and well positions"),
            _plate_well(labels),
            _plate_shapes(labels),
            _plate_chimneys(labels),
            _plate_notches(labels),
            _plate_lids(labels),
            _stack(labels, "plate-stack", "Plates in a stack", lidded=True),
        ]
    if t.slug == "tube":
        return [_tube(labels)]
    if t.slug == "tube_rack":
        return [
            _rack_side(labels),
            _grid_top(labels, "tube_rack-top", "Rack from above: footprint and tube positions"),
            _stack(labels, "tube_rack-stack", "Racks in a stack"),
        ]
    if t.slug == "pipette_tip":
        return [_tip(labels)]
    return [
        _box_side(labels),
        _grid_top(labels, "pipette_tip_box-top", "Tip box from above: footprint and tip positions"),
        _stack(
            labels, "pipette_tip_box-stack", "Tip boxes in a stack; tips reach into the box above (dashed)", tips=True
        ),
    ]
