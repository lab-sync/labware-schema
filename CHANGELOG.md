# Changelog

## 0.3.5

- A drawing shows the tip of a `pcr` well as it is moulded: the cone is closed by a small dome, inside and out,
  and no longer ends in a point. No field holds the dome's radius, so it is drawn at 15 % of the width of the
  cone where it begins (0.8 mm in a 5.46 mm well), and the well is as deep as the record says. A dome too small
  to show at a drawing's scale, or one that does not fit in the cone, is left out, and that tip is still a point.
- Among wells, only `pcr` wells change. A `conical`, `v` or `pyramid` bottom still ends in a point.
- The description of the known value `pcr` says that its tip is rounded.
- The cross-section of a tube rack draws the tube in its first hole standing on its tip, on the floor of the hole.
  The cone was upside down: the tube's walls ran on below the floor of the hole and the tip pointed up into the tube.
- A drawing of any other record is unchanged, to the byte.
- No field, key, label or known value changed.

## 0.3.4

- Tube drawings keep what the record publishes:
  - A `bottom_transition_depth_mm` of 0, a bottom that begins at the rim, is drawn as such. It was treated as
    missing and replaced by a typical depth with a question mark. A depth of less than a tenth of the inner depth
    is drawn where it is, no longer moved down to a tenth.
  - `width_with_hinge_mm` is always the record's own. It was replaced by a typical width and reported as not
    published whenever it was not larger than the cap that was drawn. A cap diameter the record leaves out is now
    assumed small enough to leave room for the hinge.
- Two outlines that ran along themselves are fixed:
  - On a tube whose skirt reaches above the start of its shaped bottom, the hollow under the tube ends a wall
    below the bottom. It used to reach the top of the skirt, along the inside of the bore.
  - A conical or round bottom whose transition depth is the inner depth or more is drawn flat, inside and outside.
    The outside used to keep a rounded tip under a floor with no thickness. No tip diameter is shown on it.
- `outer_diameter_mm` of a tube: 0.3.3 changed what this field measures on a tube with a collar, and said it had
  not. Until 0.3.2 it was the widest point of the tube without its cap, which on such a tube is the collar. Since
  0.3.3 it is the body below the collar, and the collar has `collar_outer_diameter_mm`. In a record of a collared
  tube written before 0.3.3, check which of the two the value is, and move a collar's diameter to the new field.
  For the widest point of an uncapped tube, take the larger of the two fields. The field's note now names the
  collar as what it is not.
- Two more tube records in `fixtures/valid.json`: one that tapers from its rim, one with a deep skirt.
- No key, label, unit, default or known value changed.

## 0.3.3

- Six new tube fields, for the shapes a tube's height and two diameters could not describe. All are optional and
  default to `null`. The [collar drawing](docs/drawings/tube-collar.svg) shows the five distances.
  - `bottom_transition_depth_mm`: how far below the rim the straight wall ends and the tapered or rounded bottom
    begins. Named after `well_bottom_transition_depth_mm` on plates.
  - `bottom_inner_diameter_mm`: the inside diameter of the small flat or rounded tip that a conical bottom ends
    in. 0 for a cone that ends in a point.
  - `collar_height_mm` and `collar_outer_diameter_mm`: the thicker band around the mouth that a rack or rotor
    holds the tube by.
  - `has_cap_hinge`: whether the cap is joined to the tube by a hinge.
  - `width_with_hinge_mm`: the width of the closed tube across its cap and hinge.
- Eight new reference points for them: `tube_bottom_edge`, `tube_collar_bottom`, `tube_collar_outside_left` and
  `_right`, `tube_tip_inside_left` and `_right`, `hinged_tube_outside_left` and `_right`.
- `outer_diameter_mm` of a tube now says in words what records already did: on a tube with a collar it is the
  body below the collar. `outer_diameter_with_cap_mm` still ignores a hinge, which now has its own field.
- The known value `conical` of a tube's bottom shape is described as ending in a point or a small tip.
- The cross section of a tube is drawn from these fields and from `cap_type` and `thread_type`:
  - A conical bottom tapers from the transition depth to a rounded tip, where it was a short cone to a point. A
    round bottom starts at the transition depth. Without the fields, a typical taper is drawn and marked with a
    question mark, longer on a narrow tube than on a wide one, and on a skirted tube it starts where the skirt ends.
  - A collar is drawn when the record gives its height.
  - A `snap` cap, or any cap with `has_cap_hinge` true, is a thin lid with a plug in the bore and a hinge on one
    side. A `push` cap, and a cap on a tube with an `internal` thread, is a head over a plug that sits in the
    bore. Every other cap is a cup over the rim, as before, and reaches further down a wide tube. A cap type
    that starts with `septum` gets a recess in the middle of its top.
  - A tube without an outer diameter is drawn 1.8 mm wider than its inner diameter when it has one, where it
    was always drawn 10 mm wide.
- Five more tube records in `fixtures/valid.json`, one for each of these shapes.
- No existing key, label, unit, default or known value changed.

## 0.3.2

- A drawing now shows the sizes it had to assume. A size the record leaves out used to be drawn with a typical
  value and given no dimension line. It now gets one, in the `note` color, with the size it is drawn at and a
  question mark: `Flange Height 2.41?`. The value is the one in the drawing, so a stand-in that had to be made
  smaller to fit says the smaller size.
- Those dimensions are groups marked `data-assumed="true"` beside `data-field`. A dimension with the record's
  own value is drawn as before.
- The note under a drawing explains the mark and names only the assumed fields that have no dimension in that
  view. A drawing with no marked dimension keeps the note it had.
- A size the drawing cannot use, such as a length of 0, was dimensioned with the record's value over a typical
  shape. It is now marked like any other missing size. The same goes for the fillet radius of a `c` well bottom,
  which was noted as 0 when the record had none.
- A drawing of a record that has every size it needs is unchanged, to the byte. `data-assumed` on the `<svg>`,
  `assumed_fields` / `assumedFields` and the `assume` option are unchanged.
- No field, key, label or known value changed.

## 0.3.1

- The Python and TypeScript packages draw a record as SVG: `draw_labware(type, record, view)` and
  `drawLabware(type, record, view)`. Every labware type has a top view, a cross section or both, and a plate
  also a front view, a side view, a single well and a stack. See [Drawing labware](README.md#drawing-labware).
- A drawing is to scale and shows a dimension line, with the field's label and the record's value, for every
  size the record has. A size the record leaves out is drawn with a typical value and named under the drawing,
  in `data-assumed` on the `<svg>` and by `assumed_fields` / `assumedFields`.
- Both languages give the same text for the same record. `fixtures/drawings` holds the expected drawings.
- `DRAWING_VIEWS` lists the views of each type and `THEMES` the colors of the light and the dark theme.
- Five more records in `fixtures/valid.json`, for shapes the drawings have to cover: an unskirted PCR plate
  with chimneys, a 384-well plate with square wells, a reservoir with troughs, a plate with diamond wells and
  a tube that stands on a skirt.
- No field, key, label or known value changed.

## 0.3.0

- Call the wider rim around the base of a plate, tube rack or tip box the flange, as ANSI/SLAS 3-2004 does.
  It was called the skirt, which is also the name of the outer wall that hangs from the top deck of a PCR plate.
- "Skirt" now means only that outer wall on a plate (`skirt_type`, `semi_skirt_drop_mm`) and the ring a tube
  stands on (`skirt_height_mm` on tubes, unchanged).
- Name the plate's outside size just above the flange after the part it measures: `body_base_length_mm` and
  `body_base_width_mm` become `skirt_above_flange_length_mm` and `skirt_above_flange_width_mm`.
- Rename the reference points to match: `skirt_top` and its four sides become `flange_top`,
  `skirt_center_projection_left`, `_right` and `_top` become `flange_center_projection_left`, `_right` and `_top`,
  and the four `body_base` points become `skirt_above_flange`.
- Rename the drawing `plate-skirt-projection.svg` to `plate-flange-projection.svg`.
- Draw the [parts of a plate](docs/drawings/plate-parts.svg) on one sheet, with the flange and the skirt in color.
  It is the first drawing on the plate page, so the other plate drawings move up by one number.
- Add `deck_thickness_mm`, `well_wall_thickness_mm` and `semi_skirt_drop_mm` to plates. Together with
  `skirt_type` they describe a plate whose wells hang under a thin deck as separate tubes, such as a PCR
  plate. All three are optional and default to `null`.
- `semi_skirt_drop_mm` is measured down from the top deck, since a semi-skirt ends above the resting plane.
  It is 0 on a skirted or unskirted plate. `flange_height_mm` is 0 on a semi-skirted plate, which has no
  flange at its base.
- Describe `semi-skirted` in the skirt types as a skirt that hangs from the top deck.
- Draw a [semi-skirted plate in section](docs/drawings/plate-semi-skirt.svg).

### Changed keys and labels

The measurements are the same; only the keys and labels changed. The packages preserve unknown keys as
extra data and do not convert them, so a record that still has `skirt_height_mm` on a plate, tube rack or
tip box leaves `flange_height_mm` at `null`.

| Applies to | 0.2.0 key | 0.2.0 label | 0.3.0 key | 0.3.0 label |
|---|---|---|---|---|
| Plate, Tube rack, Tip box | `skirt_height_mm` | Skirt Height (mm) | `flange_height_mm` | Flange Height (mm) |
| Plate | `skirt_center_projection_length_mm` | Skirt Center Projection Length (mm) | `flange_center_projection_length_mm` | Flange Center Projection Length (mm) |
| Plate | `skirt_center_projection_height_mm` | Skirt Center Projection Height (mm) | `flange_center_projection_height_mm` | Flange Center Projection Height (mm) |
| Plate | `top_of_skirt_length_mm` | Top of Skirt Length (mm) | `top_of_flange_length_mm` | Top of Flange Length (mm) |
| Plate | `top_of_skirt_width_mm` | Top of Skirt Width (mm) | `top_of_flange_width_mm` | Top of Flange Width (mm) |
| Plate | `body_base_length_mm` | Body Base Length (mm) | `skirt_above_flange_length_mm` | Skirt Above Flange Length (mm) |
| Plate | `body_base_width_mm` | Body Base Width (mm) | `skirt_above_flange_width_mm` | Skirt Above Flange Width (mm) |

## 0.2.0

- Add a Lid type for rigid plate, tube rack and tip box covers, including hinged covers. Support lid
  aliases for all three types. Draw the opening, cavity depth, stacking pitch, corner notches and grip height.
- Use `compatible_lid_names`, `compatible_tube_names` and `compatible_tip_names` for catalog name lists.
  Set `reference_lid_name`, `reference_tube_name` and `reference_tip_name` to identify the parts used for
  measurements. All four packages reject a nonempty reference unless it exactly matches an entry in
  its [compatibility list](README.md#catalog-references). An unknown reference defaults to empty text.
- Measure `default_grip_offset_mm` from the loose lid's own resting plane. Use the plate's
  `default_lid_grip_offset_mm` for its seated reference lid. See [Lids](README.md#lids) for examples.
- Separate well openings, bottom profiles and reservoir floor patterns. C-bottom wells have a flat center with a fillet.
- Describe the centered projection on a plate's long skirt edge by its length and height above the resting plane.
- Record working volume limits, well bottom elevations, radii, tube depth, rack openings, seated heights,
  tip size, mounted length, layer count and compatible catalog references.
- Add empty mass in grams, definition revisions and source revisions to every type.
- Update the reference drawings, shared fixtures and all four language packages.

### Changed keys and labels

Use field keys for storage. Labels are display text and can change. The packages preserve unknown keys
as extra data and do not convert them. For example, a record with only `stack_height_mm` as its stacking
measurement leaves `stack_pitch_mm` at `null`. Values stored under old display labels also need the new keys.

| Applies to | 0.1.0 key | 0.1.0 label | 0.2.0 key | 0.2.0 label |
|---|---|---|---|---|
| Plate | `plate_bottom_height_mm` | Plate Bottom Height (mm) | `well_bottom_clearance_mm` | Well Bottom Clearance (mm) |
| Plate, Tube rack, Tip box | `stack_height_mm` | Stack Height (mm) | `stack_pitch_mm` | Stack Pitch (mm) |
| Plate | `lidded_stack_height_mm` | Lidded Stack Height (mm) | `lidded_stack_pitch_mm` | Lidded Stack Pitch (mm) |
| Plate | `well_shape` | Well Shape | `well_opening_shape` | Well Opening Shape |
| Plate | `well_bottom_edge_depth_mm` | Well Bottom Edge Depth (mm) | `well_bottom_transition_depth_mm` | Well Bottom Transition Depth (mm) |
| Plate | `above_skirt_length_mm` | Above Skirt Length (mm) | `body_base_length_mm` | Body Base Length (mm) |
| Plate | `above_skirt_width_mm` | Above Skirt Width (mm) | `body_base_width_mm` | Body Base Width (mm) |
| Plate | `plate_chimney_height_mm` | Plate Chimney Height (mm) | `perimeter_wall_height_mm` | Perimeter Wall Height (mm) |
| Plate | `plate_chimney_thickness_mm` | Plate Chimney Thickness (mm) | `perimeter_wall_thickness_mm` | Perimeter Wall Thickness (mm) |
| Tube | `cap_height_mm` | Cap Height (mm) | `cap_projection_above_rim_mm` | Cap Projection Above Rim (mm) |
| Tube rack | `hole_diameter_mm` | Hole Diameter (mm) | `hole_opening_length_mm` | Hole Opening Length (mm) |
| Tube rack | `compatible_tube_name` | Compatible Tube | `reference_tube_name` | Reference Tube Name |
| Tube rack | `has_twistlock` | Twist Lock | `prevents_tube_rotation` | Prevents Tube Rotation |
| Tube rack, Tip box | `has_lid` | Has Lid | `lid_included` | Lid Included |
| Tip box | `compatible_tip_name` | Compatible Tip | `reference_tip_name` | Reference Tip Name |
| Tip box | `box_height_mm` | Box Height (mm) | `tip_deck_height_mm` | Tip Deck Height (mm) |
| Tip box | `is_ansi_slas` | ANSI/SLAS | `has_ansi_slas_footprint` | Has ANSI/SLAS Footprint |
| Tip box | `is_pre_sterile` | Pre-Sterile | `sterile` | Sterile |

When updating a tube rack, set `reference_tube_name` to the tube definition's catalog `name` and include
that exact value in `compatible_tube_names`. For a tip box, use the tip definition's catalog `name` in
both `reference_tip_name` and `compatible_tip_names`. If the old value is a description or part number,
leave the reference empty until you know the catalog name.

For tube racks, use `hole_opening_length_mm` for a circular opening's diameter or a square opening's side.
Rectangles also use `hole_opening_width_mm` for the Y span. Tip boxes keep `hole_diameter_mm`.
Plates, racks and tip boxes use `lid_included` for supply and `compatible_lid_names` for fit.
The rack's `has_lidlock` describes whether the reference lid locks onto that rack. The lid's `lid_type`
describes its attachment design.

### Measurement and vocabulary changes

- **Reservoirs.** In 0.1.0, `row_pitch_mm` and `column_pitch_mm` could describe a single cavity's floor pattern.
  They now measure spacing between separate wells or cavities. Set both to 0 for a single cavity. Use
  `floor_row_pitch_mm` and `floor_column_pitch_mm` for spacing inside a cavity.
- **Bottom profiles.** The `c` value moved from `spheroid` to `filleted_flat`. Repeated floor features use
  the new `patterned` value and family. A single pyramid per well still uses `pyramid`.
- **Floor layouts.** Removed the `multi_pyramid` family and the known values `24-pyramid`, `96-pyramid`,
  `384-pyramid`, `8-row-pyramid`, `12-column-pyramid`, `16-row-pyramid` and `24-column-pyramid`.
  Use the [per-cavity floor fields](README.md#reservoir-floors) to describe the shape and layout.
  The vocabulary tables no longer expose `feature_count` or `feature_layout` in any language.
- **Well openings.** The `well_shapes` vocabulary is now `well_opening_shapes`. The generated names change
  from `WELL_SHAPES` to `WELL_OPENING_SHAPES` in Python and TypeScript, `WellShape` to `WellOpeningShape`
  in TypeScript, `WellShapes` to `WellOpeningShapes` in C# and `well_shapes` to `well_opening_shapes` in Rust.
- **Reference points.** The perimeter wall uses `perimeter_wall_top`, `perimeter_wall_inside` and
  `perimeter_wall_outside` in place of the `plate_chimney_*` names. Plate pitches use well row and
  column centers, distinct from floor feature centers.
- **Field groups.** The Dimensions group includes empty mass alongside size measurements on all six types.
  Plate perimeter dimensions and well chimneys share the Well Chimneys & Perimeter Wall group.

## 0.1.0

First version: plates, tubes, tube racks, pipette tips and tip boxes, for Python, TypeScript, C# and Rust.
