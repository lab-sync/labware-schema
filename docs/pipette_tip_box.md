<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Tip Boxes

A box or stack of pipette tips. Describes the box with its tips; the tip has its own definition.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. Tip box from the front, with the right half cut open**

![Tip box from the front, with the right half cut open](drawings/pipette_tip_box-side.svg)

<a id="drawing-2"></a>

**Drawing 2. Deck spacing within a stack of nested tip layers**

![Deck spacing within a stack of nested tip layers](drawings/pipette_tip_box-layers.svg)

<a id="drawing-3"></a>

**Drawing 3. Tip box from above: footprint and tip positions**

![Tip box from above: footprint and tip positions](drawings/pipette_tip_box-top.svg)

<a id="drawing-4"></a>

**Drawing 4. Tip boxes in a stack; tips reach into the box above (dashed)**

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

### Tip Layer Count

`tip_layer_count` · whole number · `null` when not published.

Number of layers of tips supplied together. A single deck of tips counts as one layer regardless of its row and column counts.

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

### Tip Deck Height (mm)

`tip_deck_height_mm` · number in millimeters · `null` when not published.

Height up to the top of the perforated deck that supports the tips. In a multilayer stack use the uppermost seated deck.

**Measured:** Vertically from the resting plane up to the top of the deck. No lid.

**Careful:** Not the overall height, which also includes the part of the tips above the deck.

**Drawings:** [1](#drawing-1)

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Overall height of the open box loaded with the tips named in reference_tip_name. Tip Deck Height + Tip Protrusion = Height.

**Measured:** Vertically from the resting plane up to the top of the seated tips. No lid.

**Careful:** Not the height of the box without tips, which is Tip Deck Height.

**Drawings:** [1](#drawing-1), [4](#drawing-4)

### Empty Mass (g)

`empty_mass_g` · number in grams · `null` when not published.

Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on its own, a rack without tubes and a tip box without tips.

**Measured:** Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or loaded assembly mass is available.

### Lidded Height (mm)

`lidded_height_mm` · number in millimeters · `null` when not published.

Overall height of the tip box with the lid named in reference_lid_name fully seated.

**Measured:** Vertically from the resting plane up to the highest point of the closed lid.

**Careful:** Not the height of the lid by itself.

**Drawings:** [1](#drawing-1)

### Flange Height (mm)

`flange_height_mm` · number in millimeters · `null` when not published.

Height of the flange, the wider rim around the base of the box.

**Measured:** Vertically from the resting plane up to the top edge of the flange, where the outside wall steps inward.

**Standard:** ANSI/SLAS 3-2004 (flange height).

**Drawings:** [1](#drawing-1)

### Stack Pitch (mm)

`stack_pitch_mm` · number in millimeters · `null` when not published.

Height each extra box adds to a stack of boxes without lids. Smaller than Height, because the tips reach up into the box above. A stack of n boxes is Height + (n - 1) x Stack Pitch.

**Measured:** Vertically from the resting plane of one box to the resting plane of an identical box stacked directly on it. No lids.

**Careful:** Not the overall height of one box, and not the height of a whole stack.

**Drawings:** [4](#drawing-4)

### Layer Pitch (mm)

`layer_pitch_mm` · number in millimeters · `null` when not published.

Height between adjacent tip decks within one stack of tips. Leave unset for a single layer.

**Measured:** Vertically from the top of one deck to the top of the next deck above it, with both layers fully seated as supplied.

**Careful:** Not the pitch between two complete boxes stacked on each other.

**Drawings:** [2](#drawing-2)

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

**Careful:** Not measured from the edge of the narrower body above the flange, and not from the center of the labware.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [3](#drawing-3)

### A1 Center Y (mm)

`a1_center_y_mm` · number in millimeters · `null` when not published.

How far the center of tip position A1 is from the back edge of the footprint, the edge nearest row A.

**Measured:** Horizontally along Y from the back outside edge of the footprint to the center of tip position A1.

**Careful:** Not measured from the front edge, as software with its origin at the front left would do.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [3](#drawing-3)

### Row Pitch (mm)

`row_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring rows, such as A and B.

**Measured:** Horizontally along Y from the center of a tip position in one row to the center of the tip position in the same column of the next row. 0 when there is only one row.

**Careful:** Not the gap between the walls of two tip positions, and not the spacing within a row, which is Column Pitch.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [3](#drawing-3)

### Column Pitch (mm)

`column_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring columns, such as 1 and 2.

**Measured:** Horizontally along X from the center of a tip position in one column to the center of the tip position in the same row of the next column. 0 when there is only one column.

**Careful:** Not the gap between the walls of two tip positions, and not the spacing within a column, which is Row Pitch.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [3](#drawing-3)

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

How far the seated tips named in reference_tip_name stand above the deck.

**Measured:** Vertically from the top of the deck up to the wide end of a seated tip.

**Careful:** Not how far the tips hang below the deck.

**Drawings:** [1](#drawing-1)

## Compatibility

### Reference Tip Name

`reference_tip_name` · text · Empty text when left out.

Catalog name of the tip used to measure the loaded box height and tip protrusion. Use a name from compatible_tip_names or leave this field empty if unknown.

### Compatible Tip Names

`compatible_tip_names` · list of text · Empty list when left out.

Names of the pipette tip definitions verified to fit this box. Use the name field of each definition. An empty list means compatibility is unknown.

### Pipetting Channel Compatibility

`pipetting_channel_compat` · list of text · Empty list when left out.

Pipetting heads or channels the tips fit, such as 1000_uL_channel or 96_multiprobe_head. An empty list means no information, not that nothing fits.

### Platform Compatibility

`platform_compat` · list of text · Empty list when left out.

Liquid handlers the tips are made for, such as microlab_star. An empty list means no information, not that nothing fits.

## Materials

### Box Material

`box_material` · text · Empty text when left out.

Material of the box, such as polypropylene.

### Box Color

`box_color` · text · Empty text when left out.

Color of the box body as sold, such as clear or blue. Excludes the lid and the tips.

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

## Features

### Filtered

`is_filtered` · yes/no · `null` when not published.

Whether the tips in the box have filters.

### Sterile

`sterile` · yes/no · `null` when not published.

Whether the box of tips is sold sterile.

### Autoclavable

`is_autoclavable` · yes/no · `null` when not published.

Whether the box and its tips can be sterilized in an autoclave.

### Has ANSI/SLAS Footprint

`has_ansi_slas_footprint` · yes/no · `null` when not published.

Whether the box base has the standard ANSI/SLAS 1 footprint with nominal dimensions of 127.76 x 85.48 mm. This field covers the footprint only.

**Standard:** ANSI/SLAS 1-2004.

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
