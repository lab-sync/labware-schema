// The drawings must be the same here as in Python. Both are compared with the files in fixtures/drawings,
// which the Python tests write: see packages/python/tests/test_drawing.py.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync, readdirSync } from "node:fs";
import { test } from "node:test";

import { DRAWING_VIEWS, LABWARE_TYPES, THEMES, assumedFields, drawLabware } from "../dist/index.js";

const drawings = new URL("../../../fixtures/drawings/", import.meta.url);
const valid = JSON.parse(readFileSync(new URL("../../../fixtures/valid.json", import.meta.url), "utf8"));
const record = (type, name) => valid.find((c) => c.type === type && c.record.name === name).record;

test("every type has its views", () => {
  assert.deepEqual(Object.keys(DRAWING_VIEWS).sort(), LABWARE_TYPES.map((t) => t.slug).sort());
});

test("drawings match the files", () => {
  const files = readdirSync(drawings).filter((name) => name.endsWith(".svg"));
  assert.ok(files.length > 30);
  for (const file of files) {
    const [type, name, view] = file.split(".");
    assert.equal(drawLabware(type, record(type, name), view), readFileSync(new URL(file, drawings), "utf8"), file);
  }
});

test("checksums match the file", () => {
  const checksums = JSON.parse(readFileSync(new URL("checksums.json", drawings), "utf8"));
  const ours = {};
  for (const { type, record } of valid) {
    for (const view of DRAWING_VIEWS[type]) {
      for (const theme of Object.keys(THEMES)) {
        const svg = drawLabware(type, record, view, { theme });
        ours[`${type}/${record.name}/${view}/${theme}`] = createHash("sha256").update(svg, "utf8").digest("hex");
      }
    }
  }
  assert.deepEqual(ours, checksums);
});

test("a drawing says what it assumed", () => {
  for (const { type, record } of valid) {
    for (const view of DRAWING_VIEWS[type]) {
      const svg = drawLabware(type, record, view);
      const assumed = /data-assumed="([^"]*)"/.exec(svg)[1].split(" ").filter(Boolean);
      assert.deepEqual(assumed, assumedFields(type, record, view));
      assert.equal(svg.toLowerCase().includes("not published"), assumed.length > 0);
      // A dimension is marked as a typical value exactly when one stood in for its field.
      for (const [, key, marked] of svg.matchAll(/<g data-field="([^"]+)"( data-assumed="true")?>/g)) {
        assert.equal(marked !== undefined, assumed.includes(key), `${type} ${record.name} ${view} ${key}`);
      }
      assert.equal(svg.includes("? marks a size"), svg.includes('data-assumed="true"'));
    }
  }
  const everything = assumedFields("plate", { name: "x" });
  assert.ok(["length_mm", "height_mm", "well_depth_mm", "stack_pitch_mm"].every((key) => everything.includes(key)));
  assert.ok(!assumedFields("plate", { name: "x" }, "top").includes("stack_pitch_mm"));
  assert.deepEqual(assumedFields("nonsense", {}), []);
});

test("the first view is the default, and options are optional", () => {
  const plate = record("plate", "example_96_round");
  assert.equal(drawLabware("plate", plate), drawLabware("plate", plate, "top"));
  assert.equal(drawLabware("plate", plate, "front", { theme: "light" }), drawLabware("plate", plate, "front"));
});

test("a size assumed to be nothing is ignored", () => {
  assert.equal(drawLabware("plate", { name: "x" }, "top", { assume: { length_mm: 0 } }), drawLabware("plate", { name: "x" }, "top"));
  assert.equal(drawLabware("tube", { name: "x" }, "", { assume: { outer_diameter_mm: -1 } }), drawLabware("tube", { name: "x" }));
});

test("a semi-skirt that drops nothing is no skirt", () => {
  const plate = { name: "x", skirt_type: "semi-skirted", height_mm: 15, deck_thickness_mm: 1 };
  const none = drawLabware("plate", { ...plate, semi_skirt_drop_mm: 0 }, "front");
  assert.equal(none, drawLabware("plate", { ...plate, skirt_type: "unskirted" }, "front"));
  assert.ok(!assumedFields("plate", { ...plate, semi_skirt_drop_mm: 0 }, "front").includes("semi_skirt_drop_mm"));
  assert.ok(drawLabware("plate", { ...plate, semi_skirt_drop_mm: 6 }, "front").includes('data-field="semi_skirt_drop_mm"'));
  assert.ok(assumedFields("plate", plate, "front").includes("semi_skirt_drop_mm"));
});

test("layers of tips stack under the top deck", () => {
  const box = { name: "x", container_format: "stacked_tips", tip_deck_height_mm: 60, height_mm: 70 };
  const one = drawLabware("pipette_tip_box", { ...box, tip_layer_count: 1 }, "cross-section");
  const three = drawLabware("pipette_tip_box", { ...box, tip_layer_count: 3, layer_pitch_mm: 18.5 }, "cross-section");
  // A sheet of the same height: nothing is drawn above the height the record gives.
  assert.equal(three.split(' height="')[1].split('"')[0], one.split(' height="')[1].split('"')[0]);
  assert.ok(three.length > one.length);
  assert.ok(three.includes('data-field="layer_pitch_mm"'));
  // A layer that would sit under the floor is left out.
  const deep = drawLabware("pipette_tip_box", { ...box, tip_layer_count: 12, layer_pitch_mm: 18.5 }, "cross-section");
  const four = drawLabware("pipette_tip_box", { ...box, tip_layer_count: 4, layer_pitch_mm: 18.5 }, "cross-section");
  assert.equal(deep, four);
});

test("a big grid shares its style", () => {
  const grid = { rows: 32, columns: 48, row_pitch_mm: 2.25, column_pitch_mm: 2.25, a1_center_x_mm: 11.005, a1_center_y_mm: 7.865 };
  const svg = drawLabware("plate", { name: "x", ...grid, well_opening_shape: "square", well_length_mm: 1.7 }, "top");
  assert.ok(svg.split("<path ").length - 1 > 1536);
  assert.ok(svg.length < 1536 * 100);
});

/** What the dimensions of one field say, and whether each is marked as a typical value. */
function labels(svg, key) {
  const out = [];
  for (const [, marked, inside] of svg.matchAll(new RegExp(`<g data-field="${key}"( data-assumed="true")?>(.*?)</g>`, "g"))) {
    const words = [...inside.matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map((m) => m[1]).join(" ");
    if (words !== "") {
      out.push(words + (marked ? " [assumed]" : ""));
    }
  }
  return out;
}

test("a typical value is drawn and marked", () => {
  const front = drawLabware("plate", { name: "x", height_mm: 14.4 }, "front");
  assert.deepEqual(labels(front, "height_mm"), ["Height 14.4"]);
  assert.deepEqual(labels(front, "flange_height_mm"), ["Flange Height 2.41? [assumed]"]);
  assert.deepEqual(labels(front, "length_mm"), ["Length 127.76? [assumed]"]);
  // In the note color, and explained under the drawing with the fields that have no dimension here.
  const marked = [...front.matchAll(/<g data-field="[^"]+" data-assumed="true">.*?<\/g>/g)].join("");
  assert.ok(marked.includes(THEMES.light.note));
  assert.ok(!marked.includes(THEMES.light.dim) && !marked.includes(THEMES.light.ext));
  assert.ok(front.includes("? marks a size that is not published and is drawn with a typical value. Also not published: "));
  assert.ok(!front.split("? marks a size")[1].includes(">Flange Height"));
  // Without a dimension to carry the mark, the fields are named as before.
  const top = drawLabware("lid", { name: "x", length_mm: 127, width_mm: 85, inner_length_mm: 124 }, "top");
  assert.deepEqual(labels(top, "inner_width_mm"), ["Inner Width 83? [assumed]"]);
  assert.ok(top.includes("? marks a size that is not published and is drawn with a typical value.</text>"));
  // A snap cap is drawn on a hinge unless the record says it has none: a field no dimension can show.
  const tube = drawLabware("tube", {
    name: "x", outer_diameter_mm: 10, inner_diameter_mm: 8, height_mm: 40, inner_depth_mm: 38, bottom_shape: "flat",
    cap_type: "snap", height_with_cap_mm: 42, cap_outer_diameter_mm: 12, width_with_hinge_mm: 18,
  });
  assert.ok(tube.includes("Not published, drawn with typical values: Cap Hinge.</text>"));
  assert.ok(!tube.includes('data-assumed="true"'));
});

test("a marked dimension says the size that is drawn", () => {
  // A stand-in that does not fit is drawn smaller, and the dimension says so: a 5 mm flange on a 4 mm plate.
  const low = drawLabware("plate", { name: "x", height_mm: 4 }, "front", { assume: { flange_height_mm: 5.0 } });
  assert.deepEqual(labels(low, "flange_height_mm"), ["Flange Height 3.6? [assumed]"]);
  // A value the drawing cannot use counts as missing. Its dimension used to repeat the record's 0.
  assert.deepEqual(labels(drawLabware("plate", { name: "x", length_mm: 0 }, "front"), "length_mm"), ["Length 127.76? [assumed]"]);
  const well = drawLabware("plate", { name: "x", well_bottom_shape: "c" }, "well-cross-section");
  assert.deepEqual(labels(well, "well_bottom_thickness_um"), ["Well Bottom Thickness 1000 µm? [assumed]"]);
  assert.deepEqual(labels(well, "well_bottom_fillet_radius_mm"), ["Well Bottom Fillet Radius 1.35? [assumed]"]);
  // A fillet with less room under the walls than its radius is drawn, and labelled, with the room it has.
  const tight = { name: "x", well_bottom_shape: "c", well_depth_mm: 10, well_bottom_transition_depth_mm: 9.5 };
  const tightWell = drawLabware("plate", tight, "well-cross-section");
  assert.deepEqual(labels(tightWell, "well_bottom_fillet_radius_mm"), ["Well Bottom Fillet Radius 0.5? [assumed]"]);
  // The record's own radius is still what its note says.
  const own = drawLabware("plate", { ...tight, well_bottom_fillet_radius_mm: 2 }, "well-cross-section");
  assert.deepEqual(labels(own, "well_bottom_fillet_radius_mm"), ["Well Bottom Fillet Radius 2"]);
});

test("a tube keeps the sizes it publishes", () => {
  const tube = {
    name: "x", height_mm: 40, outer_diameter_mm: 11, inner_diameter_mm: 9.5, inner_depth_mm: 38.5,
    bottom_shape: "conical", bottom_inner_diameter_mm: 2,
  };
  // A bottom that begins at the rim is a depth of 0, not a missing one.
  assert.deepEqual(assumedFields("tube", { ...tube, bottom_transition_depth_mm: 0 }), []);
  assert.deepEqual(assumedFields("tube", tube), ["bottom_transition_depth_mm"]);
  // The width across the hinge stays the record's, whatever the cap: an assumed cap leaves room for the hinge.
  const hinged = {
    ...tube, bottom_transition_depth_mm: 20, has_cap: true, has_cap_hinge: true, height_with_cap_mm: 42,
    width_with_hinge_mm: 12.5,
  };
  assert.deepEqual(assumedFields("tube", hinged), ["cap_outer_diameter_mm"]);
  const svg = drawLabware("tube", hinged);
  assert.deepEqual(labels(svg, "width_with_hinge_mm"), ["Width With Hinge 12.5"]);
  assert.deepEqual(labels(svg, "cap_outer_diameter_mm"), ["Cap Outer Diameter 11.5? [assumed]"]);
  const narrow = drawLabware("tube", { ...hinged, cap_outer_diameter_mm: 13, width_with_hinge_mm: 12 });
  assert.deepEqual(labels(narrow, "width_with_hinge_mm"), ["Width With Hinge 12"]);
  // A taper with no height is drawn as a flat bottom, with no tip under it.
  const flat = drawLabware("tube", { ...tube, bottom_transition_depth_mm: 38.5 });
  assert.ok(!/\d A\d/.test(flat));
  assert.deepEqual(labels(flat, "bottom_inner_diameter_mm"), []);
});

test("assume replaces the typical value and stays marked", () => {
  const plate = { name: "x", height_mm: 14.4 };
  const ours = drawLabware("plate", plate, "front", { assume: { flange_height_mm: 5.0 } });
  assert.notEqual(ours, drawLabware("plate", plate, "front"));
  assert.ok(/data-assumed="[^"]*\bflange_height_mm\b/.test(ours));
  assert.deepEqual(labels(ours, "flange_height_mm"), ["Flange Height 5? [assumed]"]);
  assert.deepEqual(labels(ours, "height_mm"), ["Height 14.4"]);
});

test("themes", () => {
  const plate = { name: "x", height_mm: 14.4 };
  const light = drawLabware("plate", plate, "front");
  const dark = drawLabware("plate", plate, "front", { theme: "dark" });
  assert.ok(dark.includes(THEMES.dark.background) && !light.includes(THEMES.dark.background));
  const own = drawLabware("plate", plate, "front", { theme: { dim: "#ff0000" } });
  assert.equal(own, light.replaceAll(THEMES.light.dim, "#ff0000"));
});

test("unknown names are errors", () => {
  assert.throws(() => drawLabware("nonsense", {}), /Unknown labware type: nonsense/);
  assert.throws(() => drawLabware("constructor", {}), /Unknown labware type: constructor/);
  assert.throws(() => drawLabware("plate", {}, "nonsense"), /Unknown view of plate: nonsense/);
  assert.throws(() => drawLabware("plate", {}, "", { theme: "nonsense" }), /Unknown theme: nonsense/);
});

test("text from the record is escaped", () => {
  const svg = drawLabware("plate", { name: 'a<b>&"c\x07' });
  assert.ok(svg.includes("<title>Plate a&lt;b&gt;&amp;&quot;c: top</title>"));
});

test("a record that makes no sense still gives a small drawing", () => {
  const records = [
    { length_mm: 1e-3, width_mm: 99999, height_mm: 0, rows: 500, columns: -3 },
    { length_mm: "127", width_mm: null, height_mm: true, rows: 2.5, well_depth_mm: NaN },
    { a1_center_x_mm: 99999, column_pitch_mm: 5000, well_length_mm: 900, well_chimney_height_mm: 80 },
    { height_mm: 3000, lidded_height_mm: Infinity, stack_pitch_mm: 0.001, skirt_type: "unskirted" },
  ];
  for (const record of records) {
    for (const [type, views] of Object.entries(DRAWING_VIEWS)) {
      for (const view of views) {
        const [width, height] = /viewBox="0 0 (\S+) (\S+)"/.exec(drawLabware(type, record, view)).slice(1).map(Number);
        assert.ok(width > 600 && width < 1400 && height > 60 && height < 1400, `${type} ${view}`);
      }
    }
  }
});
