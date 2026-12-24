<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Tube Racks

A rack that holds tubes in a grid. Describes the empty rack; the tubes have their own definitions.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. Rack from the front, with the right half cut open**

![Rack from the front, with the right half cut open](drawings/tube_rack-side.svg)

<a id="drawing-2"></a>

**Drawing 2. Rack opening and seated tube heights without a rack lid**

![Rack opening and seated tube heights without a rack lid](drawings/tube_rack-fit.svg)

<a id="drawing-3"></a>

**Drawing 3. Rack from above: footprint and tube positions**

![Rack from above: footprint and tube positions](drawings/tube_rack-top.svg)

<a id="drawing-4"></a>

**Drawing 4. Racks in a stack**

![Racks in a stack](drawings/tube_rack-stack.svg)

## Identification

### Name

`name` · text · Required.

Unique identifier of the definition, usually the manufacturer and part number in lowercase, such as corning_3342. Other records refer to the labware by this name.

### Description

`description` · text · Empty text when left out.

Free text about the labware: what it is for, which part numbers it covers, and where its numbers came from.

### Manufacturer

`manufacturer` · text · Empty text when left out.

Company that makes the labware, not the distributor that sells it. Empty if unknown.

### Product Name

`product_name` · text · Empty text when left out.

The manufacturer's own name for the product, as printed on its catalog page or data sheet.

### Part Number

`part_number` · text · Empty text when left out.

The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry get their own definition.

### Format

`labware_format` · text · Empty text when left out.

Short name for the kind of rack, normally the number of tube positions, such as "96 Format" or "24 Tube Rack".

## Dimensions

### Length (mm)

`length_mm` · number in millimeters · `null` when not published.

Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm on standard-footprint labware.

**Measured:** Horizontally between the left and right outside edges of the base, at the resting plane. No lid.

**Careful:** Not the length of the narrower body above the flange.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint length).

**Drawings:** [1](#drawing-1), [3](#drawing-3)

### Width (mm)

`width_mm` · number in millimeters · `null` when not published.

Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on standard-footprint labware.

**Measured:** Horizontally between the back (row A side) and front outside edges of the base, at the resting plane. No lid.

**Careful:** Not the width of the narrower body above the flange.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint width).

**Drawings:** [3](#drawing-3)

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Height of the rack body by itself, without tubes or a lid.

**Measured:** Vertically from the resting plane up to the highest point of the rack. No lid and no tubes.

**Careful:** Not the height with tubes in place, which is Height plus Tube Protrusion.

**Drawings:** [1](#drawing-1), [4](#drawing-4)

### Empty Mass (g)

`empty_mass_g` · number in grams · `null` when not published.

Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on its own, a rack without tubes and a tip box without tips.

**Measured:** Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or loaded assembly mass is available.

### Flange Height (mm)

`flange_height_mm` · number in millimeters · `null` when not published.

Height of the flange, the wider rim around the base of the rack.

**Measured:** Vertically from the resting plane up to the top edge of the flange, where the outside wall steps inward.

**Standard:** ANSI/SLAS 3-2004 (flange height).

**Drawings:** [1](#drawing-1)

### Stack Pitch (mm)

`stack_pitch_mm` · number in millimeters · `null` when not published.

Height each extra rack adds to a stack of racks without lids. A stack of n racks is Height + (n - 1) x Stack Pitch.

**Measured:** Vertically from the resting plane of one rack to the resting plane of an identical rack stacked directly on it. No lids or tubes.

**Careful:** Not the overall height of one rack, and not the height of a whole stack.

**Drawings:** [4](#drawing-4)

### Lidded Height (mm)

`lidded_height_mm` · number in millimeters · `null` when not published.

Overall height of the rack with the lid named in reference_lid_name fully seated.

**Measured:** Vertically from the resting plane up to the highest point of the lid, with the lid closed on the rack.

**Careful:** Not the height of the lid by itself.

**Drawings:** [1](#drawing-1)

## Grid

### Rows

`rows` · whole number · `null` when not published.

Number of rows of tube positions. Rows are lettered from the back (A, B, C, ...) and run left to right.

### Columns

`columns` · whole number · `null` when not published.

Number of columns of tube positions. Columns are numbered from the left (1, 2, 3, ...) and run back to front.

### A1 Center X (mm)

`a1_center_x_mm` · number in millimeters · `null` when not published.

How far the center of tube position A1 is from the left edge of the footprint. A1 is at the back left when viewed from above.

**Measured:** Horizontally along X from the left outside edge of the footprint to the center of tube position A1.

**Careful:** Not measured from the edge of the narrower body above the flange, and not from the center of the labware.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [3](#drawing-3)

### A1 Center Y (mm)

`a1_center_y_mm` · number in millimeters · `null` when not published.

How far the center of tube position A1 is from the back edge of the footprint, the edge nearest row A.

**Measured:** Horizontally along Y from the back outside edge of the footprint to the center of tube position A1.

**Careful:** Not measured from the front edge, as software with its origin at the front left would do.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [3](#drawing-3)

### Row Pitch (mm)

`row_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring rows, such as A and B.

**Measured:** Horizontally along Y from the center of a tube position in one row to the center of the tube position in the same column of the next row. 0 when there is only one row.

**Careful:** Not the gap between the walls of two tube positions, and not the spacing within a row, which is Column Pitch.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [3](#drawing-3)

### Column Pitch (mm)

`column_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring columns, such as 1 and 2.

**Measured:** Horizontally along X from the center of a tube position in one column to the center of the tube position in the same row of the next column. 0 when there is only one column.

**Careful:** Not the gap between the walls of two tube positions, and not the spacing within a column, which is Row Pitch.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [3](#drawing-3)

## Holes

### Hole Shape

`hole_shape` · text · `null` when not published.

Outline of a tube position at its opening, viewed from above.

**Known values** (others are allowed): [see definitions](vocabularies.md#hole_shapes)

`circular`, `square`, `rectangular`

### Hole Opening Length (mm)

`hole_opening_length_mm` · number in millimeters · `null` when not published.

Inside span of a tube position along X. For circular and square holes, record only this span. Use the diameter for a circle and the distance between opposite walls for a square.

**Measured:** Horizontally along X between the left and right inside faces of the empty rack opening.

**Drawings:** [1](#drawing-1), [2](#drawing-2)

### Hole Opening Width (mm)

`hole_opening_width_mm` · number in millimeters · `null` when not published.

Inside span of a rectangular tube position along Y. For circular and square holes, leave this unset and use Hole Opening Length for both axes.

**Measured:** Horizontally along Y between the back and front inside faces of the empty rack opening.

**Drawings:** [2](#drawing-2)

### Hole Depth (mm)

`hole_depth_mm` · number in millimeters · `null` when not published.

How deep a tube can sit in the rack.

**Measured:** Vertically from the opening of the hole down to the surface that supports the tube.

**Careful:** Not the overall height of the rack.

**Drawings:** [1](#drawing-1)

### Tube Protrusion (mm)

`tube_protrusion_mm` · number in millimeters · `null` when not published.

How far a seated tube stands above the rack, for the tube named in reference_tube_name.

**Measured:** Vertically from the top of the rack up to the highest point of the closed cap, with the tube fully seated. No lid.

**Careful:** Not the whole height of the tube, part of which sits inside the rack.

**Drawings:** [1](#drawing-1)

### Seated Rim Z (mm)

`seated_rim_z_mm` · number in millimeters · `null` when not published.

Height of the open rim for the specific tube identified by reference_tube_name. Leave unset if the tube is ambiguous.

**Measured:** Vertically from the rack resting plane up to the rim of the fully seated tube with the cap and rack lid removed.

**Drawings:** [2](#drawing-2)

### Seated Cap Top Z (mm)

`seated_cap_top_z_mm` · number in millimeters · `null` when not published.

Height of the closed cap for the specific tube identified by reference_tube_name. Leave unset if the tube or cap is ambiguous.

**Measured:** Vertically from the rack resting plane up to the highest point of the fully seated tube with its cap closed and the rack lid removed.

**Careful:** Not Tube Protrusion, which starts at the top of the rack.

**Drawings:** [2](#drawing-2)

## Compatibility

### Reference Tube Name

`reference_tube_name` · text · Empty text when left out.

Catalog name of the tube used to measure the seated heights and protrusion. Use a name from compatible_tube_names or leave this field empty if unknown.

### Compatible Tube Names

`compatible_tube_names` · list of text · Empty list when left out.

Names of the tube definitions verified to fit this rack. Use the name field of each definition. An empty list means compatibility is unknown.

## Materials

### Rack Material

`rack_material` · text · Empty text when left out.

Material of the rack body, such as polypropylene or polycarbonate.

### Rack Color

`rack_color` · text · Empty text when left out.

Color of the rack body as sold, such as clear, black or white. Excludes the lid.

## Features

### Rack Style

`rack_style` · text · Empty text when left out.

The manufacturer's name for how the rack is built, such as Azenta's HighBase and LowBase.

**Known values** (others are allowed): [see definitions](vocabularies.md#tube_rack_styles)

`HighBase`, `LowBase`, `1-Piece-Base`, `2-Piece-Base`, `Cryo`, `Standard`

### Open Bottom

`has_open_bottom` · yes/no · `null` when not published.

Whether the tube positions are open underneath, so that codes on the tube bases can be read from below without lifting the tubes.

### Prevents Tube Rotation

`prevents_tube_rotation` · yes/no · `null` when not published.

Whether the rack keeps tubes from turning during screw cap removal or replacement, for example with a TwistLock feature.

### Tube Lock

`has_tubelock` · yes/no · `null` when not published.

Whether the rack holds tubes in place so that they do not lift or fall out when the rack is moved or turned over.

### Rack 2D Barcode

`has_rack_2d_barcode` · yes/no · `null` when not published.

Whether the rack itself, not its tubes, carries a 2D code such as Data Matrix.

### Rack 1D Barcode

`has_rack_1d_barcode` · yes/no · `null` when not published.

Whether the rack itself, not its tubes, carries a linear barcode.

## Lids

### Lid Included

`lid_included` · yes/no · `null` when not published.

Whether the manufacturer supplies a lid with this item. A compatible lid may be sold separately even when this item ships without one.

### Compatible Lid Names

`compatible_lid_names` · list of text · Empty list when left out.

Names of the lid definitions verified to fit this item. An empty list means compatibility is unknown. List order has no significance.

### Reference Lid Name

`reference_lid_name` · text · Empty text when left out.

Name of the lid used for all measurements of the covered item. Include this name in compatible_lid_names. Leave it empty if the lid is unknown. Never infer the reference from list order.

### Lid Lock

`has_lidlock` · yes/no · `null` when not published.

Whether a lock engages on this rack with the lid named in reference_lid_name. Record true for a confirmed lock, false for a confirmed nonlocking fit and null if unknown. Use this field for the pair even if the lid design is classified as locking.

## Handling

### Default Grip Offset (mm)

`default_grip_offset_mm` · number in millimeters · `null` when not published.

Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above the surface the item rests on.

**Measured:** Vertically from the resting plane up to the vertical center of the gripper pads, with the item standing on that plane.

**Careful:** Not measured to the bottom edge of the gripper pads, and not a sideways shift.

**Drawings:** [1](#drawing-1)

## Documentation

### Definition Revision

`definition_revision` · text · `null` when not published.

Revision assigned to this catalog definition independently of the schema package version. Preserve the original revision text.

### Source Revision

`source_revision` · text · `null` when not published.

Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any leading zeros.

### Manufacturer Certified

`manufacturer_certified` · yes/no · `false` when left out.

Whether the manufacturer itself has confirmed the values in this definition. False means the values were transcribed or measured by someone else; it does not mean they are wrong.

**Careful:** Not a statement about the product's own quality certificates.

### Data Sheet URL

`data_sheet_url` · web address · `null` when not published.

Web address of the manufacturer's data sheet, drawing or product page that the values came from.

### 3D Model URL

`model_url` · web address · `null` when not published.

Web address of a 3D model of the labware, such as a STEP or GLB file.
