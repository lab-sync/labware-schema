# Labware schema

One schema for plates, lids, tubes, tube racks, pipette tips and tip boxes, published for four languages.

[labware-db.com](https://labware-db.com) and Lab Sync's software both use this schema. It is intended as a general,
open and comprehensive labware schema, so that instruments and software across the life sciences can describe labware
consistently. We welcome community contributions: see the [contribution guide](CONTRIBUTING.md).

**[Field reference](docs/README.md)**: what every field means and how it is measured, with drawings.

| Language | Package | Install |
|---|---|---|
| Python 3.11+ | [`lab-sync-labware`](packages/python) | `pip install lab-sync-labware` |
| TypeScript | [`@lab-sync/labware`](packages/typescript) | `npm install @lab-sync/labware` |
| C# (.NET 8, .NET Framework 4.8) | [`LabSync.Labware`](packages/csharp) | `dotnet add package LabSync.Labware` |
| Rust 1.82+ | [`lab-sync-labware`](packages/rust) | `cargo add lab-sync-labware` |

Each package holds the same things: a class per labware type, a table describing every field (label, unit, definition,
measurement), the known values of the categorical fields, shared constants, and the schema files themselves.

The Python and TypeScript packages also [draw any record as SVG](#drawing-labware), to scale and with its
dimensions. Geometry (CAD) and naming code is left to the apps.

## Describing labware

- Use `stack_pitch_mm` for the height added by each subsequent item. For a stack of identical unlidded plates,
  the total is `height_mm + (n - 1) * stack_pitch_mm`.
- The flange is the wider rim around the base of a plate, tube rack or tip box. The skirt is the outer wall
  that hangs from the edge of a plate's top deck. `flange_height_mm` measures the first and `skirt_type`
  describes the second. The [parts drawing](docs/drawings/plate-parts.svg) shows both.
- Measure `flange_height_mm` away from the [raised section](docs/drawings/plate-flange-projection.svg) at the center of a plate's long side.
  `flange_center_projection_length_mm` spans that section along X. Both heights start at the resting plane,
  so a `flange_center_projection_height_mm` of 6.10 on a 2.41 mm flange gives a 3.69 mm rise.
  Set both projection dimensions to 0 if absent and leave each unknown dimension null.
- On a plate whose wells stand apart underneath, such as a PCR plate, record the sheet they hang from in
  `deck_thickness_mm` and the side wall of one well in `well_wall_thickness_mm`. `skirt_type` says whether a
  skirt surrounds them. A [semi-skirt](docs/drawings/plate-semi-skirt.svg) hangs from the deck and ends above
  the resting plane: record how far it reaches down in `semi_skirt_drop_mm` and set `flange_height_mm` to 0.
  On a skirted or unskirted plate, set `semi_skirt_drop_mm` to 0.
- A well's opening and bottom have independent shapes. For a C-bottom, set `well_bottom_shape` to `"c"` and
  record the inside fillet radius when known. The corner radius of a rectangular opening is measured from above.
- On a tube rack, record the diameter of a circular opening or the side of a square opening once in
  `hole_opening_length_mm`. For a rectangle, record its X span there and its Y span in `hole_opening_width_mm`.
  Tip boxes use `hole_diameter_mm` for the holes in the tip deck.
- On a tube, `bottom_transition_depth_mm` says how far below the rim the wall starts to narrow, and
  `bottom_inner_diameter_mm` the size of the tip a conical bottom ends in. A [collar](docs/drawings/tube-collar.svg)
  around the mouth has its own height and diameter: `outer_diameter_mm` is the body below it.
- `cap_type` and `thread_type` say how a tube's cap closes, and `has_cap_hinge` whether it stays on the tube.
  `outer_diameter_with_cap_mm` ignores a hinge. Record the width across cap and hinge in `width_with_hinge_mm`.
- A tip's mounted length applies to the pipetting head identified by `mounted_length_head_id`.

### Catalog references

List the catalog names of all parts verified to fit. Use the corresponding reference field to specify
which part you measured. For example, a rack can accept two tubes with different cap heights.

| Item | Compatible parts | Reference for measurements | Measurements |
|---|---|---|---|
| Plate, tube rack or tip box | `compatible_lid_names` | `reference_lid_name` | [Assembled height and other lid measurements](#lids) |
| Tube rack | `compatible_tube_names` | `reference_tube_name` | Seated rim height, cap height and protrusion |
| Tip box | `compatible_tip_names` | `reference_tip_name` | Loaded height and tip protrusion |

Each nonempty reference must exactly match a name in its own list, including case. An omitted list
defaults to `[]`. Omit the reference or set it to `""` if unknown. List order never selects a reference.

```json
{
  "name": "example_rack",
  "compatible_tube_names": ["short_tube", "tall_tube"],
  "reference_tube_name": "tall_tube",
  "seated_rim_z_mm": 48.7
}
```

The packages check membership when reading a record. Plain JSON Schema validators check field types
and leave this comparison to the packages. After editing a record in memory, recheck it with
`validate_references()` in Python or Rust, `ValidateReferences()` in C#, or
`validateReferences(slug, record)` in TypeScript. These checks use the record's own lists and require
no catalog lookup.

See the [example records](fixtures/valid.json) for complete definitions.

### Reservoir floors

Use `rows` and `columns` to count separate cavities. Use `well_bottom_shape: "pyramid"` for a single
pyramidal bottom in each cavity. For a repeating pattern, set `well_bottom_shape` to `"patterned"` and
describe the layout **within one cavity**.

| Features in one cavity | `floor_feature_shape` | `floor_rows` | `floor_columns` |
|---|---|---|---|
| 96 pyramids in an 8 × 12 grid | `pyramid` | 8 | 12 |
| 8 troughs running along X | `row_trough` | 8 | 1 |
| 12 troughs running along Y | `column_trough` | 1 | 12 |

For a single cavity, set `rows` and `columns` to 1 and both `row_pitch_mm` and `column_pitch_mm` to 0.
Record the spacing between features in `floor_row_pitch_mm` (Y) and `floor_column_pitch_mm` (X).
Measure the first feature center from the back-left bounds of the cavity opening.

### Lids

Give each rigid [lid](docs/lid.md) its own definition. This includes hinged covers. Sealing mats and films
fall outside the lid type. Type lookup accepts `plate_lid`, `tube_rack_lid` and `pipette_tip_box_lid`,
the shorter `rack_lid` and `tip_box_lid`, and their hyphenated forms. Set `lid_included` on the covered
item to indicate whether it ships with a lid.

Use the same [reference lid](#catalog-references) for all assembled measurements on a given item.
Measure a detached lid on its own, open side down.

| Measurement | Where to record it | What to measure |
|---|---|---|
| Assembled height | `lidded_height_mm` on the plate, rack or box | From the item's resting plane to the top of the seated reference lid |
| Covered stack pitch | `lidded_stack_pitch_mm` on the plate | Extra height per plate with the same reference lid on each plate |
| [Seated grip](docs/drawings/plate-lids.svg) | `default_lid_grip_offset_mm` on the plate | From the plate's resting plane to the pad centers on the reference lid |
| Lift clearance | `lid_lift_height_mm` on the plate | Vertical travel to clear the plate before moving the reference lid sideways |
| [Loose grip](docs/drawings/lid-grip.svg) | `default_grip_offset_mm` on the lid | From the detached lid's own resting plane to the pad centers, open side down |
| Loose stack pitch | `stack_pitch_mm` on the lid | Extra height per detached lid in a stack of identical lids |

In the [examples](fixtures/valid.json), `example_96_round` fits two lids. The second one, `example_lid`,
is the reference. It is 8 mm tall and overlaps the 14.35 mm plate, giving a measured assembly height
of 16.5 mm. Its lower rim sits 8.5 mm above the plate's resting plane. The same grip point is 4 mm above
the bench for the loose lid and 12.5 mm above the bench for the seated lid.

Use `lid_type` for the attachment design. A cover that pivots is `hinged` even if it also latches.
Leave standalone measurements such as grip height and stack pitch unset for a permanently attached cover.
Use `locking` for a removable lid designed to engage a lock. For a specific rack and reference lid,
`has_lidlock` takes precedence. Set it to `true` if the lock engages, `false` if the lid fits without
locking, or `null` if unknown.

Record each lid's corner notches independently. Look down at the seated lid with A1 at the back left (NW),
even when the source drawing shows the underside. `notch_depth_mm` runs down from the top of the lid.
The example plate has a notch at A1 and its lid has four uncut corners.

## Drawing labware

The Python and TypeScript packages turn a record into dimensioned SVG drawings, to scale. Both give exactly the
same text for the same record, so a server and a browser can draw the same picture.

![A 96-well plate cut along its length, with its dimensions](fixtures/drawings/plate.example_96_round.cross-section.svg)

```python
from lab_sync_labware import DRAWING_VIEWS, draw_labware

svg = draw_labware("plate", record, "cross-section")   # a model or a plain dict
DRAWING_VIEWS["plate"]  # ("top", "front", "side", "cross-section", "well-cross-section", "stacked")
```

```ts
import { DRAWING_VIEWS, drawLabware } from "@lab-sync/labware";

const svg = drawLabware("plate", record, "cross-section");
```

| Labware type | Views |
|---|---|
| `plate` | `top`, `front`, `side`, `cross-section`, `well-cross-section`, `stacked` |
| `lid` | `top`, `cross-section` |
| `tube` | `cross-section` |
| `tube_rack` | `top`, `cross-section` |
| `pipette_tip` | `cross-section` |
| `pipette_tip_box` | `top`, `cross-section` |

Leave the view out to get the first one. Each call returns one whole SVG document with nothing to load: no
scripts, no fonts, no links.

**A drawing shows what the record says.** Every dimension line carries the field's label and the record's own
value.

**What is missing is said, not hidden.** Where the drawing needs a size the record does not have, a typical one
stands in. Its dimension line is drawn in the `note` color, amber, and its label gives the size it is drawn at
with a question mark, such as `Flange Height 2.41?`. A note under the drawing says what the mark means and names
the stood-in fields that have no dimension in that view, and `assumed_fields("plate", record, view)`
(`assumedFields` in TypeScript) lists them all. An optional feature the record says nothing about, such as a
corner notch, a chimney or a lid, is left out.

| Option | Does |
|---|---|
| `theme` | `"light"` (the default), `"dark"`, or a mapping that replaces some colors of the light theme. `THEMES` holds both, by role: `background`, `ink`, `body`, `flange`, `shade`, `cavity`, `lid`, `accent`, `dim`, `ext`, `grey`, `note` |
| `assume` | Your own stand-ins by field key, such as `{"flange_height_mm": 5.0}`, used where the record has no value. The field is still marked and reported as assumed |

In Python these are keyword arguments. In TypeScript they are the fourth argument:
`drawLabware("plate", record, "front", { theme: "dark", assume: { flange_height_mm: 5 } })`.

The SVG is marked up so that an app can work with it:

| In the SVG | Holds |
|---|---|
| `data-labware`, `data-view` on `<svg>` | The labware type and the view |
| `data-assumed` on `<svg>` | The keys of the fields a stand-in was drawn for, separated by spaces |
| `data-field="height_mm"` on a `<g>` | One field's dimension line, arrows and label. Its extension lines are a second group with the same key. Style these to highlight a field, or find them to scroll it into view |
| `data-assumed="true"` on such a `<g>` | The record has no value for the field: the dimension shows the stand-in, with a question mark |
| `data-field` on a shape | A feature that is a field of its own, such as `nw_corner_notch` |

Colors are attributes, not a style sheet, so a drawing looks the same as a file, in an `<img>` and inline. A CSS
rule on the page overrides them.

The drawing code is one file per language with no dependencies: [`drawing.py`](packages/python/src/lab_sync_labware/drawing.py)
and [`drawing.ts`](packages/typescript/src/drawing.ts). The C# and Rust packages do not draw.

These are not the drawings in the [field reference](docs/README.md). Those explain what each field means on an
ideal item and are made by `generator/drawings.py`. These show one record.

## Changing the schema

Edit the files in `schema/`, never the generated ones. Then:

```sh
uv run --project generator python -m generator build   # rewrite the packages and docs
cd generator && uv run pytest                          # check the schema and drawings
```

| File | Holds |
|---|---|
| `schema/<type>.schema.json` | The fields of one labware type, in display order |
| `schema/common.schema.json` | Fields that mean the same on every type |
| `schema/reference-points.json` | The planes and edges that measurements run between |
| `schema/vocabularies.json` | Known values of the categorical fields |
| `schema/constants.json` | Standard dimensions and well grids |
| `schema/meta.schema.json` | What a field definition must contain |

A field definition is ordinary JSON Schema plus these keywords:

| Keyword | Required for | Says |
|---|---|---|
| `description` | every field | What it is |
| `x-label`, `x-group` | every field | Name shown to people, and the heading it goes under |
| `x-unit` | measurements | `mm`, `um`, `uL`, `C` or `g`; the key ends in the same unit |
| `x-measurement` | anything with a unit | Where it starts and ends, in which direction, and the state of the item |
| `x-from`, `x-to` | every length in mm | The two reference points |
| `x-not` | lookalikes | Which field it is mistaken for |
| `x-standard` | where one applies | The ANSI/SLAS section. Cite it, don't copy its text |
| `x-vocabulary` | categorical fields | The list of known values |
| `x-reference-list` | catalog references | The list field that must contain the reference when it is nonempty |
| `x-suggested` | optional | A typical value a form may offer; never applied to stored data |
| `x-inferable` | optional | A drawing may stand in its own value when this one is missing |

Every new distance must also appear in a drawing (`generator/drawings.py`). The tests fail otherwise.
To have records show it too, add it to the [record drawings](CONTRIBUTING.md#changing-the-record-drawings).

### Rules

- **`null` means the manufacturer did not publish the value.** Every language keeps it apart from 0 and "no".
- **Store values by field key.** Labels are for display.
- **Known values are not a closed list.** A record with another value is valid.
- **Unknown fields are kept,** so older software can read newer records.

The [changelog](CHANGELOG.md) lists the changed keys, labels and measurement conventions of each version.
An old key survives as an extra field and leaves its replacement at the default value.

## Versioning

All four packages share the number in `VERSION`. CI compares the schema with the last release and refuses too small a step:

| Change | From 1.0.0 | Before 1.0.0 |
|---|---|---|
| Clearer wording | patch | patch |
| New optional field, type, known value or constant | minor | patch |
| Changed or removed key, label, type, unit, default, reference point or reference list | major | minor |

After changing `VERSION`, run the build so that the packages follow.

## Releasing

1. Update `VERSION` and `CHANGELOG.md`, run the build, and merge.
2. Tag the merge commit, such as `v0.2.0`, and push the tag.
3. Approve the `release` environment when the checks have passed.

If one registry fails, run the failed job again. Those that already have the version are skipped.

### Setting up the registries, once

Each registry trusts the GitHub Actions release workflow. The repository stores no registry tokens.

- Keep the repository public. On most GitHub plans a private repository cannot require deployment approval.
- Create a GitHub environment named `release` with a required reviewer. Under deployment branches and tags,
  add `v*` as a **tag** rule so that only version tags can deploy.
- Set the repository variable `NUGET_USER` to the nuget.org username of the person who creates the policy.
- Confirm that your npm organization owns the `@lab-sync` scope and that you can publish public packages in it.

#### First publication on crates.io and npm

Skip each package that already exists. For a missing package, publish a one-time version `0.0.1` by hand
so you can set up trusted publishing before the first release. Sign in to the relevant registry first.

The generator reads `VERSION` for all packages. Run the following from the repository root to prepare a
temporary copy of the checked-out commit. The version change stays in that copy and must never be committed.

```sh
tmp=$(mktemp -d) &&
git archive HEAD | tar -x -C "$tmp" &&
cd "$tmp" &&
printf '0.0.1\n' > VERSION &&
uv run --project generator --frozen python -m generator build
```

Run **only the command for each missing package** from the temporary directory.

| Registry | Command |
|---|---|
| crates.io | `(cd packages/rust && cargo publish)` |
| npm | `(cd packages/typescript && npm ci && npm publish --access public)` |

#### Connect the release workflow

Use owner `lab-sync`, repository `labware-schema`, workflow `release.yaml` and environment `release`.

| Registry | Where to configure trusted publishing |
|---|---|
| PyPI | Account → Publishing → add a pending publisher before the first release |
| NuGet | Account → Trusted Publishing, with `Lab-Sync` as the package owner |
| crates.io | Crate → Settings → Trusted Publishing |
| npm | Package → Settings → [Trusted publishing](https://docs.npmjs.com/trusted-publishers/). Select `npm publish` under allowed actions. |

Configure npm last. The first successful publish through that connection must happen within two days.
If a release already failed at npm, open the original **Release** run and choose **Re-run failed jobs**
after setup. The workflow skips versions already published.
