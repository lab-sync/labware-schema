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
