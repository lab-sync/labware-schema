"""The drawings must be the same here as in TypeScript. Both are compared with the files in ``fixtures/drawings``.

Run with ``UPDATE_DRAWINGS=1`` to write those files again after a deliberate change, then look at what changed.
"""

import hashlib
import json
import os
import re
from pathlib import Path
from xml.etree import ElementTree

import lab_sync_labware as labware
import pytest
from lab_sync_labware import drawing

FIXTURES = Path(__file__).parents[3] / "fixtures"
DRAWINGS = FIXTURES / "drawings"
CASES = [(c["type"], c["record"]) for c in json.loads((FIXTURES / "valid.json").read_text(encoding="utf-8"))]
UPDATE = os.environ.get("UPDATE_DRAWINGS") == "1"
DRAWN = {
    "plate": (
        "example_96_round",
        "drawn_pcr_unskirted",
        "drawn_384_square",
        "drawn_trough_reservoir",
        "drawn_diamond_pyramid",
    ),
    "lid": ("example_lid",),
    "tube": (
        "example_tube",
        "drawn_skirted_tube",
        "drawn_hinged_tube",
        "drawn_internal_thread_tube",
        "drawn_screw_cap_tube",
        "drawn_septum_tube",
        "drawn_snap_cap_tube",
        "drawn_rim_taper_tube",
        "drawn_deep_skirt_tube",
    ),
    "tube_rack": ("example_rack",),
    "pipette_tip": ("example_tip",),
    "pipette_tip_box": ("example_box", "example_stack"),
}
"""The records whose drawings are kept as files, to look at. Every other record is kept as a checksum."""
SVG = "{http://www.w3.org/2000/svg}"


def _every_view() -> list[tuple[str, dict, str]]:
    return [(slug, record, view) for slug, record in CASES for view in labware.DRAWING_VIEWS[slug]]


def _checksums() -> dict[str, str]:
    out = {}
    for slug, record, view in _every_view():
        for theme in labware.THEMES:
            svg = labware.draw_labware(slug, record, view, theme=theme)
            out[f"{slug}/{record['name']}/{view}/{theme}"] = hashlib.sha256(svg.encode()).hexdigest()
    return out


def test_labels_match_the_schema() -> None:
    assert sorted(drawing._LABELS) == sorted(labware.DRAWING_VIEWS) == sorted(t.slug for t in labware.LABWARE_TYPES)
    for slug, labels in drawing._LABELS.items():
        for key, label in labels.items():
            assert label == labware.labware_type(slug).field(key).label.split(" (")[0], f"{slug}.{key}"


def test_every_dimension_has_a_label() -> None:
    # A key the label table lacks would be drawn as the key itself.
    for slug, record, view in _every_view():
        root = ElementTree.fromstring(labware.draw_labware(slug, record, view))
        fields = {g.get("data-field") for g in root.iter() if g.get("data-field")}
        assert fields <= set(drawing._LABELS[slug]), f"{slug} {record['name']} {view}"
        assert not [t.text for t in root.iter(f"{SVG}text") if re.search(r"_(mm|um)\b", t.text or "")]


@pytest.mark.parametrize(("slug", "record", "view"), _every_view(), ids=lambda v: v if isinstance(v, str) else v["name"])
def test_a_drawing_says_what_it_assumed(slug: str, record: dict, view: str) -> None:
    root = ElementTree.fromstring(labware.draw_labware(slug, record, view))
    assert root.get("data-labware") == slug
    assert root.get("data-view") == view
    assumed = root.get("data-assumed").split()
    assert assumed == labware.assumed_fields(slug, record, view)
    groups = [g for g in root.iter() if g.get("data-field")]
    marked = {g.get("data-field") for g in groups if g.get("data-assumed") == "true"}
    plain = {g.get("data-field") for g in groups if g.get("data-assumed") is None}
    # A dimension carries the record's own value, or is marked as a typical one that stood in for it.
    assert marked <= set(assumed)
    assert not plain & set(assumed)
    assert all(record.get(key) is not None for key in plain)
    for g in groups:
        value = [t.text for t in g.iter(f"{SVG}text")][-1:]
        assert all(text.endswith("?") == (g.get("data-assumed") == "true") for text in value)
    text = ElementTree.tostring(root, encoding="unicode")
    assert ("not published" in text.lower()) == bool(assumed)
    assert ("? marks a size" in text) == bool(marked)


def test_drawings_match_the_files() -> None:
    wanted = {
        f"{slug}.{record['name']}.{view}.svg": labware.draw_labware(slug, record, view)
        for slug, record, view in _every_view()
        if record["name"] in DRAWN[slug]
    }
    assert len(wanted) == sum(len(names) * len(labware.DRAWING_VIEWS[slug]) for slug, names in DRAWN.items())
    if UPDATE:
        DRAWINGS.mkdir(exist_ok=True)
        for path in DRAWINGS.glob("*.svg"):
            path.unlink()
        for name, svg in wanted.items():
            (DRAWINGS / name).write_text(svg, encoding="utf-8")
    assert sorted(p.name for p in DRAWINGS.glob("*.svg")) == sorted(wanted)
    for name, svg in wanted.items():
        assert (DRAWINGS / name).read_text(encoding="utf-8") == svg, name


def test_checksums_match_the_file() -> None:
    path = DRAWINGS / "checksums.json"
    if UPDATE:
        path.write_text(json.dumps(_checksums(), indent=2) + "\n", encoding="utf-8")
    assert json.loads(path.read_text(encoding="utf-8")) == _checksums()


def test_a_model_draws_like_its_record() -> None:
    record = next(r for slug, r in CASES if r["name"] == "example_96_round")
    model = labware.PlateDefinition.model_validate(record)
    for view in labware.DRAWING_VIEWS["plate"]:
        assert labware.draw_labware("plate", model, view) == labware.draw_labware("plate", record, view)
    assert labware.assumed_fields("plate", model) == labware.assumed_fields("plate", record)
    assert labware.draw_labware("plate", record) == labware.draw_labware("plate", record, "top")


def test_assumed_fields_of_every_view() -> None:
    everything = labware.assumed_fields("plate", {"name": "x"})
    assert everything == sorted(everything)
    for view in labware.DRAWING_VIEWS["plate"]:
        assert set(labware.assumed_fields("plate", {"name": "x"}, view)) <= set(everything)
    assert {"length_mm", "height_mm", "well_depth_mm", "stack_pitch_mm"} <= set(everything)
    assert "stack_pitch_mm" not in labware.assumed_fields("plate", {"name": "x"}, "top")
    assert "height_mm" not in labware.assumed_fields("plate", {"name": "x", "height_mm": 14.4})
    assert labware.assumed_fields("nonsense", {}) == []


def _labels(svg: str, key: str) -> list[str]:
    """What the dimensions of one field say, and whether each is marked as a typical value."""
    out = []
    for g in ElementTree.fromstring(svg).iter(f"{SVG}g"):
        words = " ".join(t.text for t in g.iter(f"{SVG}text"))
        if g.get("data-field") == key and words != "":
            out.append(words + (" [assumed]" if g.get("data-assumed") == "true" else ""))
    return out


def test_a_typical_value_is_drawn_and_marked() -> None:
    record = {"name": "x", "height_mm": 14.4}
    front = labware.draw_labware("plate", record, "front")
    assert _labels(front, "height_mm") == ["Height 14.4"]
    assert _labels(front, "flange_height_mm") == ["Flange Height 2.41? [assumed]"]
    assert _labels(front, "length_mm") == ["Length 127.76? [assumed]"]
    # In the note color, and explained under the drawing with the fields that have no dimension here.
    marked = [g for g in ElementTree.fromstring(front).iter(f"{SVG}g") if g.get("data-assumed") == "true"]
    colors = "".join(ElementTree.tostring(g, encoding="unicode") for g in marked)
    assert labware.THEMES["light"]["note"] in colors
    assert labware.THEMES["light"]["dim"] not in colors and labware.THEMES["light"]["ext"] not in colors
    assert "? marks a size that is not published and is drawn with a typical value. Also not published: " in front
    assert ">Flange Height" not in front.split("? marks a size")[1]
    # Without a dimension to carry the mark, the fields are named as before.
    top = labware.draw_labware("lid", {"name": "x", "length_mm": 127, "width_mm": 85, "inner_length_mm": 124}, "top")
    assert _labels(top, "inner_width_mm") == ["Inner Width 83? [assumed]"]
    assert "? marks a size that is not published and is drawn with a typical value.</text>" in top
    # A snap cap is drawn on a hinge unless the record says it has none: a field no dimension can show.
    tube = labware.draw_labware("tube", {"name": "x", "outer_diameter_mm": 10, "inner_diameter_mm": 8, "height_mm": 40,
                                        "inner_depth_mm": 38, "bottom_shape": "flat", "cap_type": "snap",
                                        "height_with_cap_mm": 42, "cap_outer_diameter_mm": 12,
                                        "width_with_hinge_mm": 18})  # fmt: skip
    assert "Not published, drawn with typical values: Cap Hinge.</text>" in tube
    assert 'data-assumed="true"' not in tube


def test_a_marked_dimension_says_the_size_that_is_drawn() -> None:
    # A stand-in that does not fit is drawn smaller, and the dimension says so: a 5 mm flange on a 4 mm plate.
    low = labware.draw_labware("plate", {"name": "x", "height_mm": 4}, "front", assume={"flange_height_mm": 5.0})
    assert _labels(low, "flange_height_mm") == ["Flange Height 3.6? [assumed]"]
    # A value the drawing cannot use counts as missing. Its dimension used to repeat the record's 0.
    assert _labels(labware.draw_labware("plate", {"name": "x", "length_mm": 0}, "front"), "length_mm") == [
        "Length 127.76? [assumed]"
    ]
    well = labware.draw_labware("plate", {"name": "x", "well_bottom_shape": "c"}, "well-cross-section")
    assert _labels(well, "well_bottom_thickness_um") == ["Well Bottom Thickness 1000 µm? [assumed]"]
    assert _labels(well, "well_bottom_fillet_radius_mm") == ["Well Bottom Fillet Radius 1.35? [assumed]"]
    # A fillet with less room under the walls than its radius is drawn, and labelled, with the room it has.
    tight = {"name": "x", "well_bottom_shape": "c", "well_depth_mm": 10, "well_bottom_transition_depth_mm": 9.5}
    tight_well = labware.draw_labware("plate", tight, "well-cross-section")
    assert _labels(tight_well, "well_bottom_fillet_radius_mm") == ["Well Bottom Fillet Radius 0.5? [assumed]"]
    # The record's own radius is still what its note says.
    own = labware.draw_labware("plate", tight | {"well_bottom_fillet_radius_mm": 2}, "well-cross-section")
    assert _labels(own, "well_bottom_fillet_radius_mm") == ["Well Bottom Fillet Radius 2"]


def test_a_tube_keeps_the_sizes_it_publishes() -> None:
    tube = {"name": "x", "height_mm": 40, "outer_diameter_mm": 11, "inner_diameter_mm": 9.5, "inner_depth_mm": 38.5,
            "bottom_shape": "conical", "bottom_inner_diameter_mm": 2}  # fmt: skip
    # A bottom that begins at the rim is a depth of 0, not a missing one.
    assert labware.assumed_fields("tube", tube | {"bottom_transition_depth_mm": 0}) == []
    assert labware.assumed_fields("tube", tube) == ["bottom_transition_depth_mm"]
    # The width across the hinge stays the record's, whatever the cap: an assumed cap leaves room for the hinge.
    hinged = tube | {"bottom_transition_depth_mm": 20, "has_cap": True, "has_cap_hinge": True,
                     "height_with_cap_mm": 42, "width_with_hinge_mm": 12.5}  # fmt: skip
    assert labware.assumed_fields("tube", hinged) == ["cap_outer_diameter_mm"]
    svg = labware.draw_labware("tube", hinged)
    assert _labels(svg, "width_with_hinge_mm") == ["Width With Hinge 12.5"]
    assert _labels(svg, "cap_outer_diameter_mm") == ["Cap Outer Diameter 11.5? [assumed]"]
    narrow = labware.draw_labware("tube", hinged | {"cap_outer_diameter_mm": 13, "width_with_hinge_mm": 12})
    assert _labels(narrow, "width_with_hinge_mm") == ["Width With Hinge 12"]
    # A taper with no height is drawn as a flat bottom, with no tip under it.
    flat = labware.draw_labware("tube", tube | {"bottom_transition_depth_mm": 38.5})
    assert re.search(r"\d A\d", flat) is None and _labels(flat, "bottom_inner_diameter_mm") == []


def test_assume_replaces_the_typical_value_and_stays_marked() -> None:
    record = {"name": "x", "height_mm": 14.4}
    ours = labware.draw_labware("plate", record, "front", assume={"flange_height_mm": 5.0})
    assert ours != labware.draw_labware("plate", record, "front")
    assert "flange_height_mm" in ElementTree.fromstring(ours).get("data-assumed").split()
    assert _labels(ours, "flange_height_mm") == ["Flange Height 5? [assumed]"]
    assert _labels(ours, "height_mm") == ["Height 14.4"]


def test_a_size_assumed_to_be_nothing_is_ignored() -> None:
    assert labware.draw_labware("plate", {"name": "x"}, "top", assume={"length_mm": 0}) == labware.draw_labware(
        "plate", {"name": "x"}, "top"
    )
    assert labware.draw_labware("tube", {"name": "x"}, assume={"outer_diameter_mm": -1}) == labware.draw_labware(
        "tube", {"name": "x"}
    )


def test_a_semi_skirt_that_drops_nothing_is_no_skirt() -> None:
    plate = {"name": "x", "skirt_type": "semi-skirted", "height_mm": 15, "deck_thickness_mm": 1}
    none = labware.draw_labware("plate", plate | {"semi_skirt_drop_mm": 0}, "front")
    assert none == labware.draw_labware("plate", plate | {"skirt_type": "unskirted"}, "front")
    assert "semi_skirt_drop_mm" not in labware.assumed_fields("plate", plate | {"semi_skirt_drop_mm": 0}, "front")
    assert 'data-field="semi_skirt_drop_mm"' in labware.draw_labware("plate", plate | {"semi_skirt_drop_mm": 6}, "front")
    assert "semi_skirt_drop_mm" in labware.assumed_fields("plate", plate, "front")


def test_layers_of_tips_stack_under_the_top_deck() -> None:
    box = {"name": "x", "container_format": "stacked_tips", "tip_deck_height_mm": 60, "height_mm": 70}
    one = labware.draw_labware("pipette_tip_box", box | {"tip_layer_count": 1}, "cross-section")
    three = labware.draw_labware("pipette_tip_box", box | {"tip_layer_count": 3, "layer_pitch_mm": 18.5}, "cross-section")
    # A sheet of the same height: nothing is drawn above the height the record gives.
    assert three.split(' height="')[1].split('"')[0] == one.split(' height="')[1].split('"')[0]
    assert len(three) > len(one)
    assert 'data-field="layer_pitch_mm"' in three
    # A layer that would sit under the floor is left out.
    deep = labware.draw_labware("pipette_tip_box", box | {"tip_layer_count": 12, "layer_pitch_mm": 18.5}, "cross-section")
    four = labware.draw_labware("pipette_tip_box", box | {"tip_layer_count": 4, "layer_pitch_mm": 18.5}, "cross-section")
    assert deep == four


def test_a_big_grid_shares_its_style() -> None:
    record = {"name": "x", "rows": 32, "columns": 48, "row_pitch_mm": 2.25, "column_pitch_mm": 2.25}
    record |= {"a1_center_x_mm": 11.005, "a1_center_y_mm": 7.865, "well_opening_shape": "square", "well_length_mm": 1.7}
    svg = labware.draw_labware("plate", record, "top")
    assert svg.count("<path ") > 1536
    assert len(svg) < 1536 * 100


def test_themes() -> None:
    record = {"name": "x", "height_mm": 14.4}
    light = labware.draw_labware("plate", record, "front")
    assert labware.draw_labware("plate", record, "front", theme="light") == light
    dark = labware.draw_labware("plate", record, "front", theme="dark")
    assert labware.THEMES["dark"]["background"] in dark and labware.THEMES["dark"]["background"] not in light
    own = labware.draw_labware("plate", record, "front", theme={"dim": "#ff0000"})
    assert own == light.replace(labware.THEMES["light"]["dim"], "#ff0000")


def test_unknown_names_are_errors() -> None:
    with pytest.raises(ValueError, match="Unknown labware type: nonsense"):
        labware.draw_labware("nonsense", {})
    with pytest.raises(ValueError, match="Unknown view of plate: nonsense"):
        labware.draw_labware("plate", {}, "nonsense")
    with pytest.raises(ValueError, match="Unknown theme: nonsense"):
        labware.draw_labware("plate", {}, theme="nonsense")


def test_text_from_the_record_is_escaped() -> None:
    svg = labware.draw_labware("plate", {"name": 'a<b>&"c\x07'})
    assert ElementTree.fromstring(svg).find(f"{SVG}title").text == 'Plate a<b>&"c: top'


@pytest.mark.parametrize(
    "record",
    [
        {"length_mm": 1e-3, "width_mm": 99999, "height_mm": 0, "rows": 500, "columns": -3},
        {"length_mm": "127", "width_mm": None, "height_mm": True, "rows": 2.5, "well_depth_mm": float("nan")},
        {"a1_center_x_mm": 99999, "column_pitch_mm": 5000, "well_length_mm": 900, "well_chimney_height_mm": 80},
        {"height_mm": 3000, "lidded_height_mm": float("inf"), "stack_pitch_mm": 0.001, "skirt_type": "unskirted"},
    ],
)
def test_a_record_that_makes_no_sense_still_gives_a_small_drawing(record: dict) -> None:
    for slug, views in labware.DRAWING_VIEWS.items():
        for view in views:
            root = ElementTree.fromstring(labware.draw_labware(slug, record, view))
            width, height = (float(v) for v in root.get("viewBox").split()[2:])
            assert 600 < width < 1400 and 60 < height < 1400, f"{slug} {view}"


def _seated_tube(svg: str) -> list[tuple[float, float]]:
    """The outline of the tube that a rack's cross-section seats in its first hole: the one closed path of five points."""
    found = re.findall(r'<path d="M([-\d.]+) ([-\d.]+)((?: L[-\d.]+ [-\d.]+){4})Z"', svg)
    assert len(found) == 1
    rest = re.findall(r"L([-\d.]+) ([-\d.]+)", found[0][2])
    return [(float(found[0][0]), float(found[0][1]))] + [(float(x), float(y)) for x, y in rest]


def test_a_tube_in_a_rack_stands_on_its_tip() -> None:
    # Y grows downwards and the resting plane is at 0, so the lowest point has the greatest Y.
    rack = {"name": "x", "height_mm": 40, "hole_depth_mm": 32, "hole_opening_length_mm": 10, "seated_rim_z_mm": 76,
            "seated_cap_top_z_mm": 81.7}  # fmt: skip
    svg = labware.draw_labware("tube_rack", rack, "cross-section")
    rim_left, wall_left, tip, wall_right, rim_right = _seated_tube(svg)
    # The tip is the lowest point, in the middle, and the walls end above it by half the tube's width.
    assert tip[1] > wall_left[1] == wall_right[1] > rim_left[1] == rim_right[1]
    assert tip[0] == pytest.approx((wall_left[0] + wall_right[0]) / 2)
    assert tip[1] - wall_left[1] == pytest.approx((wall_right[0] - wall_left[0]) / 2, abs=0.02)
    # It rests on the floor of its hole: the tip is level with the floors of the holes beside it.
    hole = r'<path d="M[-\d.]+ [-\d.]+ L[-\d.]+ ([-\d.]+) L[-\d.]+ [-\d.]+ L[-\d.]+ [-\d.]+"'
    floors = [float(y) for y in re.findall(hole, svg)]
    assert floors
    assert tip[1] == pytest.approx(max(floors), abs=0.02)
    # A tube whose rim is barely above the floor of its hole is all cone, and still does not go below the floor.
    short = labware.draw_labware("tube_rack", rack | {"seated_rim_z_mm": 9, "seated_cap_top_z_mm": 12}, "cross-section")
    points = _seated_tube(short)
    assert points[2][1] == max(y for _, y in points)
    assert points[1][1] == pytest.approx(points[0][1])
