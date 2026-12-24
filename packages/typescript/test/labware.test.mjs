// Every record in fixtures/ must behave the same here as in the other languages.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

import { Ajv2020 } from "ajv/dist/2020.js";
import addFormats from "ajv-formats";

import { LABWARE_TYPES, SCHEMA_VERSION, labwareType, withDefaults } from "../dist/index.js";

const read = (path) => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const valid = read("../../../fixtures/valid.json");
const invalid = read("../../../fixtures/invalid.json");
// More valid records to try, such as a whole catalog, in the format of valid.json.
const extra = process.env.LABWARE_RECORDS ? JSON.parse(readFileSync(process.env.LABWARE_RECORDS, "utf8")) : [];

const ajv = new Ajv2020({ strictSchema: false, allErrors: true });
addFormats.default(ajv);
ajv.addSchema(read("../schema/common.schema.json"));
const validators = Object.fromEntries(
  LABWARE_TYPES.map((t) => [t.slug, ajv.compile(read(`../schema/${t.slug}.schema.json`))]),
);

function complete(slug, record) {
  const defaults = Object.fromEntries(labwareType(slug).fields.map((f) => [f.key, f.default]));
  return { description: "", ...defaults, ...record };
}

for (const { type, record } of valid) {
  test(`valid: ${type} ${record.name}`, () => {
    assert.ok(validators[type](record), JSON.stringify(validators[type].errors));
    const result = withDefaults(type, record);
    assert.deepEqual(result, complete(type, record));
    assert.ok(validators[type](result), "the defaults are valid too");
  });
}

for (const { type, reason, record } of invalid) {
  test(`invalid: ${reason}`, () => assert.equal(validators[type](record), false));
}

test("extra records", () => {
  for (const { type, record } of extra) {
    assert.ok(validators[type](record), `${record.name}: ${JSON.stringify(validators[type].errors)}`);
    assert.deepEqual(withDefaults(type, JSON.parse(JSON.stringify(record))), complete(type, record));
  }
});

test("each result has its own lists", () => {
  withDefaults("pipette_tip", { name: "a" }).platform_compat.push("x");
  assert.deepEqual(withDefaults("pipette_tip", { name: "b" }).platform_compat, []);
});

test("type lookup", () => {
  assert.equal(labwareType("plate").fields.find((f) => f.key === "height_mm").label, "Height (mm)");
  for (const alias of ["plate_lid", "tube_rack_lid", "pipette_tip_box_lid", "rack-lid", "tip-box-lid"]) {
    assert.equal(labwareType(alias).slug, "lid");
  }
  assert.equal(labwareType("nonsense"), undefined);
  for (const t of LABWARE_TYPES) for (const alias of t.aliases) assert.equal(labwareType(alias), t);
});

test("compatible lids do not select a reference lid implicitly", () => {
  for (const type of ["plate", "tube_rack", "pipette_tip_box"]) {
    const item = withDefaults(type, { name: "item", compatible_lid_names: ["low_lid", "high_lid"] });
    assert.equal(item.reference_lid_name, "");
  }
  assert.equal(withDefaults("lid", { name: "loose_lid" }).default_grip_offset_mm, null);
});

test("the package and schema versions agree", () => {
  assert.equal(read("../package.json").version, SCHEMA_VERSION);
});
