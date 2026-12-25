# Contributing

The labware schema is intended as a general, open and comprehensive way to describe labware, so that instruments
and software across the life sciences stay consistent. We welcome contributions from anyone who makes, measures,
moves or models labware.

## Ways to contribute

| You found | What to do |
|---|---|
| Labware the schema cannot describe: a missing measurement, property or labware type | [Open an issue](https://github.com/lab-sync/labware-schema/issues) that describes the labware, then propose the change |
| A missing known value, such as a well bottom shape or a lid type | Add it to `schema/vocabularies.json` |
| A definition that is unclear, or wrong for some labware | Correct the field's `description` or `x-measurement` |
| A drawing that is wrong or hard to read | Fix it in `generator/drawings.py` |
| A bug in one of the language packages | Fix the hand-written code in `packages/<language>` and add a test |
| A drawing of a record that is wrong | Fix it in `drawing.py` and `drawing.ts` together: see [Changing the record drawings](#changing-the-record-drawings) |

This repository holds the schema and its packages. It is not a catalog of products: the records in `fixtures/`
are examples for the tests.

## Before you start

Open an issue first for a new field, a new labware type, or a change to an existing key, label, unit, default or
reference point. Stored records and other people's software depend on these, so agree on the name and the
measurement before writing code. In the issue, say which labware needs the change. Link the manufacturer's drawing
or data sheet if it is public.

Clearer wording, a new known value or a package bug fix can go straight to a pull request.

## Setting up

Fork the repository and work on a branch. Install only what your change needs. CI runs every language on your
pull request.

| To work on | Install |
|---|---|
| The schema, drawings, reference pages or generator | [uv](https://docs.astral.sh/uv/) |
| The Python package | uv |
| The TypeScript package | Node.js 24 |
| The C# package | .NET 8 SDK |
| The Rust package | Rust 1.82 or later |

## Changing the schema

[Changing the schema](README.md#changing-the-schema) in the README lists the schema files, the keywords a field
definition needs and the [rules](README.md#rules) every field follows. In short:

1. Edit the files in `schema/`. Leave the generated files alone: everything in `docs/`, the `schema/` copy inside
   each package, and each package's `models` and `data` source files. The build overwrites them.
2. Give every new distance its two reference points and add it to a drawing in `generator/drawings.py`.
3. Use the new field in a record in `fixtures/valid.json`. All four packages are tested against these records.
   If the change adds a rule, add a record that must be refused to `fixtures/invalid.json`.
4. Rebuild, and commit the generated files with your change:

   ```sh
   uv run --project generator python -m generator build
   ```

5. If CI reports that the version step is too small, raise `VERSION` by the step in the
   [versioning table](README.md#versioning), run the build again and describe the change under that version in
   `CHANGELOG.md`.

A new labware type needs more than a schema file. The generator reads only the types listed in `TYPE_ORDER` in
`generator/model.py`, and the C# and Rust tests map each type to its class by hand: `Definitions` in
`LabwareTests.cs` and `through_struct` in `tests/labware.rs`. Work out the rest in the issue.

Write definitions in your own words. Cite a standard by its section in `x-standard` and do not copy its text.

## Changing a package

A record must behave the same in all four languages. If you change the hand-written code of one package, make the
same change in the other three and cover it with a record in `fixtures/`.

### Changing the record drawings

`draw_labware` and `drawLabware` are the exception: they exist in Python and TypeScript only, in
`packages/python/src/lab_sync_labware/drawing.py` and `packages/typescript/src/drawing.ts`. The two files are
the same code line for line and must give the same text for the same record, to the byte.

1. Make the change in both files, in the same place and the same order. Keep to `+ - * /`, `min`, `max` and
   `floor`, and format numbers with the file's own `_n` (`n` in TypeScript): other functions round differently in
   the two languages.
2. If a new case needs a record, add one to `fixtures/valid.json` and to `DRAWN` in
   `packages/python/tests/test_drawing.py`.
3. Rewrite the expected drawings and look at what changed. They are ordinary SVG files:

   ```sh
   cd packages/python && UPDATE_DRAWINGS=1 uv run pytest tests/test_drawing.py
   git diff --stat ../../fixtures/drawings
   ```

4. Run the TypeScript tests. They compare the same files, and `fixtures/drawings/checksums.json` covers every
   view of every record in `fixtures/valid.json` in both themes. A difference means the two files disagree.

A field's label comes from the schema. When a label changes or a field is added, copy it into the label table
at the end of both files; a Python test compares the table with the schema.

## Checking your work

For the schema, the drawings and the generator:

```sh
uv run --project generator ruff check generator
uv run --project generator ruff format --check generator
uv run --project generator python -m generator check   # the schema is complete and the generated files are current
cd generator && uv run pytest
```

For a package, from its own directory:

| Package | Run |
|---|---|
| `packages/python` | `uv run pytest` |
| `packages/typescript` | `npm ci && npm test` |
| `packages/csharp` | `dotnet test tests/LabSync.Labware.Tests` |
| `packages/rust` | `cargo test` and `cargo clippy --all-targets -- -D warnings` |

To try your own records in the package tests, write them to a file in the format of `fixtures/valid.json` and
set the environment variable `LABWARE_RECORDS` to its path.

## Pull requests

- Keep each pull request to one change, and say which labware prompted it.
- Include the generated files. CI fails when they are out of date.
- Every check must pass. The `required-check` status sums them up.

## License

The project is released under the [MIT License](LICENSE). Contributions are accepted under the same license.
