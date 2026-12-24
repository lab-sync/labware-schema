# Labware schema

One definition of the data that describes plates, tubes, racks and pipette tips, published for four languages.

**[Field reference](docs/README.md)**: what every field means and how it is measured, with drawings.

| Language | Package | Install |
|---|---|---|
| Python 3.11+ | [`lab-sync-labware`](packages/python) | `pip install lab-sync-labware` |
| TypeScript | [`@lab-sync/labware`](packages/typescript) | `npm install @lab-sync/labware` |
| C# (.NET 8, .NET Framework 4.8) | [`LabSync.Labware`](packages/csharp) | `dotnet add package LabSync.Labware` |
| Rust 1.82+ | [`lab-sync-labware`](packages/rust) | `cargo add lab-sync-labware` |

Each package holds the same things: a class per labware type, a table describing every field (label, unit, definition,
measurement), the known values of the categorical fields, shared constants, and the schema files themselves. Drawing,
geometry and naming code is left to the apps.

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
| `x-unit` | measurements | `mm`, `um`, `uL` or `C`; the key ends in the same unit |
| `x-measurement` | anything with a unit | Where it starts and ends, in which direction, and the state of the item |
| `x-from`, `x-to` | every length in mm | The two reference points |
| `x-not` | lookalikes | Which field it is mistaken for |
| `x-standard` | where one applies | The ANSI/SLAS section. Cite it, don't copy its text |
| `x-vocabulary` | categorical fields | The list of known values |
| `x-suggested` | optional | A typical value a form may offer; never applied to stored data |
| `x-inferable` | optional | A drawing may stand in its own value when this one is missing |

Every new distance must also appear in a drawing (`generator/drawings.py`). The tests fail otherwise.

### Rules

- **`null` means the manufacturer did not publish the value.** Every language keeps it apart from 0 and "no".
- **Labels are permanent.** Some apps store values under the label.
- **Known values are not a closed list.** A record with another value is valid.
- **Unknown fields are kept,** so older software can read newer records.

## Versioning

All four packages share the number in `VERSION`. CI compares the schema with the last release and refuses too small a step:

| Change | From 1.0.0 | Before 1.0.0 |
|---|---|---|
| Clearer wording | patch | patch |
| New optional field, type, known value or constant | minor | patch |
| Changed or removed key, label, type, unit, default or reference point | major | minor |

After changing `VERSION`, run the build so that the packages follow.

## Releasing

1. Update `VERSION` and `CHANGELOG.md`, run the build, and merge.
2. Tag the merge commit, such as `v0.1.0`, and push the tag.
3. Approve the `release` environment when the checks have passed.

If one registry fails, run the failed job again. Those that already have the version are skipped.

### Setting up the registries, once

No tokens are stored here. Each registry trusts this repository instead. First:

- Keep the repository public. On most GitHub plans a private one can't require an approval before publishing.
- Create a GitHub environment named `release` with a required reviewer, and allow only tags matching `v*` to use it.
- Set the repository variable `NUGET_USER` to the nuget.org username (not the email address) that adds the policy below.

Then add a trusted publisher in each registry, with owner `lab-sync`, repository `labware-schema`, workflow `release.yaml`
and environment `release`:

| Registry | Where | First version |
|---|---|---|
| PyPI | Account → Publishing → add a pending publisher | Published by the workflow |
| NuGet | Account → Trusted Publishing, with `Lab-Sync` as the package owner | Published by the workflow |
| crates.io | Crate → Settings → Trusted Publishing | **By hand**: the setting belongs to an existing crate |
| npm | Package → Settings → Trusted publishing. Under allowed actions, tick `npm publish` | **By hand**: the setting belongs to an existing package |

Publish the two by hand as 0.0.1, so that the workflow can publish the first real version everywhere. Set npm up last: its
setting expires if nothing is published within 2 days.
