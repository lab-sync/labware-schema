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
      assert.equal(svg.includes("Not published"), assumed.length > 0);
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

test("assume replaces the typical value but not the note", () => {
  const plate = { name: "x", height_mm: 14.4 };
  const ours = drawLabware("plate", plate, "front", { assume: { flange_height_mm: 5.0 } });
  assert.notEqual(ours, drawLabware("plate", plate, "front"));
  assert.ok(/data-assumed="[^"]*\bflange_height_mm\b/.test(ours));
  assert.ok(!ours.includes('data-field="flange_height_mm"'));
  assert.ok(ours.includes('data-field="height_mm"'));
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
