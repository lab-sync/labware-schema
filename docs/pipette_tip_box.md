<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Tip Boxes

A box or stack of pipette tips. Describes the box with its tips; the tip has its own definition.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. Tip box from the front, with the right half cut open**

![Tip box from the front, with the right half cut open](drawings/pipette_tip_box-side.svg)

<a id="drawing-2"></a>

**Drawing 2. Tip box from above: footprint and tip positions**

![Tip box from above: footprint and tip positions](drawings/pipette_tip_box-top.svg)

<a id="drawing-3"></a>

**Drawing 3. Tip boxes in a stack; tips reach into the box above (dashed)**

![Tip boxes in a stack; tips reach into the box above (dashed)](drawings/pipette_tip_box-stack.svg)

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

Short name for the kind of box, normally the number of tips, such as "96 Tip Box".

### Container Format

`container_format` · text · `null` when not published.

How the tips are packed: each in its own hole, or nested inside one another in several layers.

**Known values** (others are allowed): [see definitions](vocabularies.md#tip_box_container_formats)

`tip_box`, `stacked_tips`

## Footprint

### Length (mm)

`length_mm` · number in millimeters · `null` when not published.

Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm on standard-footprint labware.

**Measured:** Horizontally between the left and right outside edges of the base, at the resting plane. No lid.

**Careful:** Not the length of the narrower body above the skirt.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint length).

**Drawings:** [1](#drawing-1), [2](#drawing-2)

### Width (mm)

`width_mm` · number in millimeters · `null` when not published.

Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on standard-footprint labware.

**Measured:** Horizontally between the back (row A side) and front outside edges of the base, at the resting plane. No lid.

**Careful:** Not the width of the narrower body above the skirt.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint width).

**Drawings:** [2](#drawing-2)

### Box Height (mm)

`box_height_mm` · number in millimeters · `null` when not published.

Height of the box up to the deck, the perforated surface the tips hang in.

**Measured:** Vertically from the resting plane up to the top of the deck. No lid.

**Careful:** Not the overall height, which also includes the part of the tips above the deck.

**Drawings:** [1](#drawing-1)

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Overall height of the box without its lid and with a full set of tips. Box Height + Tip Protrusion = Height.

**Measured:** Vertically from the resting plane up to the top of the seated tips. No lid.

**Careful:** Not the height of the box without tips, which is Box Height.

**Drawings:** [1](#drawing-1), [3](#drawing-3)

### Lidded Height (mm)

`lidded_height_mm` · number in millimeters · `null` when not published.

Overall height of the box with its lid closed.

**Measured:** Vertically from the resting plane up to the highest point of the closed lid.

**Careful:** Not the height of the lid by itself.

**Drawings:** [1](#drawing-1)

### Skirt Height (mm)

`skirt_height_mm` · number in millimeters · `null` when not published.

Height of the skirt, the wider rim around the base of the box.

**Measured:** Vertically from the resting plane up to the top edge of the skirt, where the outside wall steps inward.

**Standard:** ANSI/SLAS 3-2004 (flange height).

**Drawings:** [1](#drawing-1)

### Stack Height (mm)

`stack_height_mm` · number in millimeters · `null` when not published.

Height each extra box adds to a stack of boxes without lids. Smaller than Height, because the tips reach up into the box above. A stack of n boxes is Height + (n - 1) x Stack Height.

**Measured:** Vertically from the resting plane of one box to the resting plane of an identical box stacked directly on it. No lids.

**Careful:** Not the overall height of one box, and not the height of a whole stack.

**Drawings:** [3](#drawing-3)

## Grid

### Rows

`rows` · whole number · `null` when not published.

Number of rows of tip positions. Rows are lettered from the back (A, B, C, ...) and run left to right.

### Columns

`columns` · whole number · `null` when not published.

Number of columns of tip positions. Columns are numbered from the left (1, 2, 3, ...) and run back to front.

### A1 Center X (mm)

`a1_center_x_mm` · number in millimeters · `null` when not published.

How far the center of tip position A1 is from the left edge of the footprint. A1 is at the back left when viewed from above.

**Measured:** Horizontally along X from the left outside edge of the footprint to the center of tip position A1.

**Careful:** Not measured from the edge of the narrower body above the skirt, and not from the center of the labware.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [2](#drawing-2)

### A1 Center Y (mm)

`a1_center_y_mm` · number in millimeters · `null` when not published.

How far the center of tip position A1 is from the back edge of the footprint, the edge nearest row A.

**Measured:** Horizontally along Y from the back outside edge of the footprint to the center of tip position A1.

**Careful:** Not measured from the front edge, as software with its origin at the front left would do.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [2](#drawing-2)

### Row Pitch (mm)

`row_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring rows, such as A and B.

**Measured:** Horizontally along Y from the center of a tip position in one row to the center of the tip position in the same column of the next row. 0 when there is only one row.

**Careful:** Not the gap between the walls of two tip positions, and not the spacing within a row, which is Column Pitch.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [2](#drawing-2)

### Column Pitch (mm)

`column_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring columns, such as 1 and 2.

**Measured:** Horizontally along X from the center of a tip position in one column to the center of the tip position in the same row of the next column. 0 when there is only one column.

**Careful:** Not the gap between the walls of two tip positions, and not the spacing within a column, which is Row Pitch.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [2](#drawing-2)

## Holes

### Hole Diameter (mm)

`hole_diameter_mm` · number in millimeters · `null` when not published.

Diameter of the holes in the deck that the tips hang in.

**Measured:** Horizontally across the inside of the hole at the top of the deck.

**Careful:** Not the diameter of the tip.

**Drawings:** [1](#drawing-1)

### Hole Depth (mm)

`hole_depth_mm` · number in millimeters · `null` when not published.

Room for a tip below the deck.

**Measured:** Vertically from the top of the deck down to the first surface below the hole.

**Careful:** Not the thickness of the deck, and not the length of the tip.

**Drawings:** [1](#drawing-1)

### Tip Protrusion (mm)

`tip_protrusion_mm` · number in millimeters · `null` when not published.

How far seated tips stand up above the deck.

**Measured:** Vertically from the top of the deck up to the wide end of a seated tip.

**Careful:** Not how far the tips hang below the deck.

**Drawings:** [1](#drawing-1)

### Compatible Tip

`compatible_tip_name` · text · Empty text when left out.

The tip the box holds, by the tip's name in the catalog or its part number.

## Materials

### Box Material

`box_material` · text · Empty text when left out.

Material of the box, such as polypropylene.

### Box Color

`box_color` · text · Empty text when left out.

Color of the box body as sold, such as clear or blue. Excludes the lid and the tips.

## Features

### Has Lid

`has_lid` · yes/no · `null` when not published.

Whether the box comes with a lid.

### Filtered

`is_filtered` · yes/no · `null` when not published.

Whether the tips in the box have filters.

### Pre-Sterile

`is_pre_sterile` · yes/no · `null` when not published.

Whether the box of tips is sold sterile.

### Autoclavable

`is_autoclavable` · yes/no · `null` when not published.

Whether the box and its tips can be sterilized in an autoclave.

### ANSI/SLAS

`is_ansi_slas` · yes/no · `null` when not published.

Whether the base of the box has the standard 127.76 x 85.48 mm footprint, so it fits a standard nest.

**Standard:** ANSI/SLAS 1-2004.

## Compatibility

### Pipetting Channel Compatibility

`pipetting_channel_compat` · list of text · Empty list when left out.

Pipetting heads or channels the tips fit, such as 1000_uL_channel or 96_multiprobe_head. An empty list means no information, not that nothing fits.

### Platform Compatibility

`platform_compat` · list of text · Empty list when left out.

Liquid handlers the tips are made for, such as microlab_star. An empty list means no information, not that nothing fits.

## Handling

### Default Grip Offset (mm)

`default_grip_offset_mm` · number in millimeters · `null` when not published.

Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above the surface the item rests on.

**Measured:** Vertically from the resting plane up to the vertical center of the gripper pads, with the item standing on that plane.

**Careful:** Not measured to the bottom edge of the gripper pads, and not a sideways shift.

**Drawings:** [1](#drawing-1)

## Documentation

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
