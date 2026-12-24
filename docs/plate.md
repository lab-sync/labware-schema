<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Plates

A plate or reservoir: one or more wells in a single molded part, usually on the standard footprint.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. Plate from the front: heights and lengths along X**

![Plate from the front: heights and lengths along X](drawings/plate-front.svg)

<a id="drawing-2"></a>

**Drawing 2. Plate from the side: widths along Y**

![Plate from the side: widths along Y](drawings/plate-side.svg)

<a id="drawing-3"></a>

**Drawing 3. Plate from above: footprint and well positions**

![Plate from above: footprint and well positions](drawings/plate-top.svg)

<a id="drawing-4"></a>

**Drawing 4. One well, cut through the middle and from above**

![One well, cut through the middle and from above](drawings/plate-well.svg)

<a id="drawing-5"></a>

**Drawing 5. What Well Length and Well Width mean for each well shape**

![What Well Length and Well Width mean for each well shape](drawings/plate-well-shapes.svg)

<a id="drawing-6"></a>

**Drawing 6. Raised rims, cut through the edge of the plate**

![Raised rims, cut through the edge of the plate](drawings/plate-chimneys.svg)

<a id="drawing-7"></a>

**Drawing 7. Corner notches, from above and from the front**

![Corner notches, from above and from the front](drawings/plate-notches.svg)

<a id="drawing-8"></a>

**Drawing 8. Lids: height, gripping and lifting**

![Lids: height, gripping and lifting](drawings/plate-lids.svg)

<a id="drawing-9"></a>

**Drawing 9. Plates in a stack**

![Plates in a stack](drawings/plate-stack.svg)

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

Short name for the kind of plate, normally the well count followed by the type: "96 Well Plate", "96 Deep Well Plate", "Reservoir 12 Cavity".

## Dimensions

### Length (mm)

`length_mm` · number in millimeters · `null` when not published.

Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm on standard-footprint labware.

**Measured:** Horizontally between the left and right outside edges of the base, at the resting plane. No lid.

**Careful:** Not the length of the narrower body above the skirt.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint length).

**Drawings:** [1](#drawing-1), [3](#drawing-3)

### Width (mm)

`width_mm` · number in millimeters · `null` when not published.

Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on standard-footprint labware.

**Measured:** Horizontally between the back (row A side) and front outside edges of the base, at the resting plane. No lid.

**Careful:** Not the width of the narrower body above the skirt.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint width).

**Drawings:** [2](#drawing-2), [3](#drawing-3)

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Overall height of the plate without a lid. Includes well chimneys and a perimeter chimney if the plate has them.

**Measured:** Vertically from the resting plane up to the highest point of the plate. No lid, seal or contents.

**Careful:** Not the height one plate adds to a stack, which is Stack Height.

**Standard:** ANSI/SLAS 2-2004, section 4.1.1.2 (overall plate height).

**Drawings:** [1](#drawing-1), [6](#drawing-6), [9](#drawing-9)

### Skirt Height (mm)

`skirt_height_mm` · number in millimeters · `null` when not published.

Height of the skirt, the wider rim around the base of the plate. ANSI/SLAS calls the skirt the bottom outside flange. 0 on a plate with no skirt.

**Measured:** Vertically from the resting plane up to the top edge of the skirt, where the outside wall steps inward.

**Careful:** Not the gap under the wells, which is Plate Bottom Height.

**Standard:** ANSI/SLAS 3-2004 (flange height).

**Drawings:** [1](#drawing-1)

### Lidded Height (mm)

`lidded_height_mm` · number in millimeters · `null` when not published.

Overall height of the plate with its lid fully seated.

**Measured:** Vertically from the resting plane up to the highest point of the lid, with the lid resting on the plate.

**Careful:** Not the height of the lid by itself, and not Lidded Stack Height.

**Drawings:** [8](#drawing-8), [9](#drawing-9)

### Plate Bottom Height (mm)

`plate_bottom_height_mm` · number in millimeters · `null` when not published.

Gap under the wells: how far the outside of the well bottoms sits above the surface the plate rests on. Also called external clearance to the plate bottom.

**Measured:** Vertically from the resting plane up to the lowest outside surface of the well bottoms. Plate empty, no lid.

**Careful:** Not the height of the floor inside the well (well bottom elevation), which also includes Well Bottom Thickness.

**Standard:** ANSI/SLAS 2-2004, section 4.1.3 (external clearance to the plate bottom).

**Drawings:** [4](#drawing-4)

### Skirt Type

`skirt_type` · text · `skirted` when left out.

How much of a skirt surrounds the base of the plate. This decides how the plate sits in a nest and whether a robot can grip it. Mostly relevant to PCR plates; other plates are normally skirted.

**Known values** (others are allowed): [see definitions](vocabularies.md#skirt_types)

`skirted`, `semi-skirted`, `unskirted`

### Top of Skirt Length (mm)

`top_of_skirt_length_mm` · number in millimeters · `null` when not published.

Outside length of the skirt at its top edge. Slightly less than Length because molded walls lean inward.

**Measured:** Horizontally along X between the left and right outside faces of the skirt, at the height of the top of the skirt.

**Careful:** Not the length of the body just above the skirt, which is Above Skirt Length.

**Drawings:** [1](#drawing-1)

### Top of Skirt Width (mm)

`top_of_skirt_width_mm` · number in millimeters · `null` when not published.

Outside width of the skirt at its top edge. Slightly less than Width because molded walls lean inward.

**Measured:** Horizontally along Y between the back and front outside faces of the skirt, at the height of the top of the skirt.

**Careful:** Not the width of the body just above the skirt, which is Above Skirt Width.

**Drawings:** [2](#drawing-2)

### Above Skirt Length (mm)

`above_skirt_length_mm` · number in millimeters · `null` when not published.

Outside length of the plate body where it rises from the skirt, after the wall has stepped inward.

**Measured:** Horizontally along X between the left and right outside faces of the body, just above the top of the skirt.

**Careful:** Not the length of the skirt itself, which is Top of Skirt Length.

**Drawings:** [1](#drawing-1)

### Above Skirt Width (mm)

`above_skirt_width_mm` · number in millimeters · `null` when not published.

Outside width of the plate body where it rises from the skirt, after the wall has stepped inward.

**Measured:** Horizontally along Y between the back and front outside faces of the body, just above the top of the skirt.

**Careful:** Not the width of the skirt itself, which is Top of Skirt Width.

**Drawings:** [2](#drawing-2)

### Top of Plate Length (mm)

`top_of_plate_length_mm` · number in millimeters · `null` when not published.

Outside length of the plate body at its top face. This is the part a lid, or the plate stacked above, fits around.

**Measured:** Horizontally along X between the left and right outside faces of the body, at its top edge. No lid.

**Drawings:** [1](#drawing-1)

### Top of Plate Width (mm)

`top_of_plate_width_mm` · number in millimeters · `null` when not published.

Outside width of the plate body at its top face. This is the part a lid, or the plate stacked above, fits around.

**Measured:** Horizontally along Y between the back and front outside faces of the body, at its top edge. No lid.

**Drawings:** [2](#drawing-2)

## Grid

### Rows

`rows` · whole number · `null` when not published.

Number of rows of wells. Rows are lettered from the back (A, B, C, ...) and run left to right.

### Columns

`columns` · whole number · `null` when not published.

Number of columns of wells. Columns are numbered from the left (1, 2, 3, ...) and run back to front.

### A1 Center X (mm)

`a1_center_x_mm` · number in millimeters · `null` when not published.

How far the center of well A1 is from the left edge of the footprint. A1 is at the back left when viewed from above.

**Measured:** Horizontally along X from the left outside edge of the footprint to the center of well A1.

**Careful:** Not measured from the edge of the narrower body above the skirt, and not from the center of the labware.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [3](#drawing-3)

### A1 Center Y (mm)

`a1_center_y_mm` · number in millimeters · `null` when not published.

How far the center of well A1 is from the back edge of the footprint, the edge nearest row A.

**Measured:** Horizontally along Y from the back outside edge of the footprint to the center of well A1.

**Careful:** Not measured from the front edge, as software with its origin at the front left would do.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [3](#drawing-3)

### Row Pitch (mm)

`row_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring rows of wells, such as A and B. On a reservoir with a single cavity, the spacing of the pyramids or troughs in its floor along Y instead.

**Measured:** Horizontally along Y from the center of a well in one row to the center of the well in the same column of the next row. 0 when there is only one row and no floor pattern along Y.

**Careful:** Not the gap between the walls of two wells, and not the spacing within a row, which is Column Pitch.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [3](#drawing-3)

### Column Pitch (mm)

`column_pitch_mm` · number in millimeters · `null` when not published.

Spacing between neighboring columns of wells, such as 1 and 2. On a reservoir with a single cavity, the spacing of the pyramids or troughs in its floor along X instead.

**Measured:** Horizontally along X from the center of a well in one column to the center of the well in the same row of the next column. 0 when there is only one column and no floor pattern along X.

**Careful:** Not the gap between the walls of two wells, and not the spacing within a column, which is Row Pitch.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [3](#drawing-3)

## Well

### Max Well Volume (uL)

`max_well_volume_ul` · number in microliters · `null` when not published.

Total volume one well holds when filled to the brim. Also called total well volume or full capacity.

**Measured:** Liquid level with the well opening, with a flat surface. Where only a smaller recommended maximum is published, leave this unset and note the published figure in the description.

**Careful:** Not the working volume, which is the smaller amount recommended for use.

### Well Shape

`well_shape` · text · `null` when not published.

Shape of the well opening seen from above.

**Known values** (others are allowed): [see definitions](vocabularies.md#well_shapes)

`circular`, `square`, `rectangular`, `diamond`

### Well Length (mm)

`well_length_mm` · number in millimeters · `null` when not published.

Inside size of the well opening along X. The diameter of a circular well; the corner-to-corner distance of a diamond well.

**Measured:** Horizontally along X between the inside walls of the well, at the well opening.

**Careful:** Not the size at the bottom of the well, which is smaller when the walls taper.

**Drawings:** [4](#drawing-4), [5](#drawing-5)

### Well Width (mm)

`well_width_mm` · number in millimeters · `null` when not published.

Inside size of the well opening along Y. The same as Well Length on circular, square and diamond wells.

**Measured:** Horizontally along Y between the inside walls of the well, at the well opening.

**Careful:** Not the size at the bottom of the well, which is smaller when the walls taper.

**Drawings:** [4](#drawing-4), [5](#drawing-5)

### Well Depth (mm)

`well_depth_mm` · number in millimeters · `null` when not published.

Full inside depth of the well, down to its deepest point.

**Measured:** Vertically from the well opening down to the lowest point inside the well. Where wells have chimneys, the opening is the rim of the chimney.

**Careful:** Not the height of the plate minus the gap underneath, which also includes Well Bottom Thickness.

**Standard:** ANSI/SLAS 6-2012, section 3.9 (well depth).

**Drawings:** [4](#drawing-4), [6](#drawing-6)

### Well Bottom Shape

`well_bottom_shape` · text · `null` when not published.

Shape of the inside bottom of the well. Several names mean the same geometry; each value's definition says which.

**Known values** (others are allowed): [see definitions](vocabularies.md#well_bottom_shapes)

`flat`, `conical`, `pcr`, `v`, `pyramid`, `16-row-pyramid`, `24-column-pyramid`, `spheroid`, `round`, `u`, `c`, `24-pyramid`, `96-pyramid`, `384-pyramid`, `8-row-pyramid`, `12-column-pyramid`

### Well Bottom Edge Length (mm)

`well_bottom_edge_length_mm` · number in millimeters · `null` when not published.

Inside size of the well along X at the level where the shaped bottom begins. On a flat well, the size of the flat floor.

**Measured:** Horizontally along X between the inside walls, at Well Bottom Edge Depth. Measured to the sharp corner, ignoring any small fillet.

**Careful:** Not the size of the opening, which is Well Length.

**Standard:** ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).

**Drawings:** [4](#drawing-4)

### Well Bottom Edge Width (mm)

`well_bottom_edge_width_mm` · number in millimeters · `null` when not published.

Inside size of the well along Y at the level where the shaped bottom begins. On a flat well, the size of the flat floor.

**Measured:** Horizontally along Y between the inside walls, at Well Bottom Edge Depth. Measured to the sharp corner, ignoring any small fillet.

**Careful:** Not the size of the opening, which is Well Width.

**Standard:** ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).

**Drawings:** [4](#drawing-4)

### Well Bottom Edge Depth (mm)

`well_bottom_edge_depth_mm` · number in millimeters · `null` when not published.

Depth at which the straight part of the well ends and the cone, dome or pyramid begins. Equal to Well Depth on a flat well, and less on every other shape.

**Measured:** Vertically from the well opening down to the level where the wall turns into the shaped bottom.

**Careful:** Not the height of the shaped bottom itself (that is Well Depth minus this value), and not the gap under the plate.

**Drawings:** [4](#drawing-4)

### Well Bottom Thickness (um)

`well_bottom_thickness_um` · number in micrometers · `null` when not published.

Thickness of the material forming the bottom of the well. Given in micrometers, not millimeters: 0.19 mm is 190.

**Measured:** Vertically through the bottom, from the inside surface at the lowest point of the well to the outside surface below it. The average over the plate where the source gives one.

**Careful:** Not Plate Bottom Height, which is the air gap below this material.

**Standard:** ANSI/SLAS 6-2012, section 3.10 (bottom thickness).

**Drawings:** [4](#drawing-4)

## Materials

### Plate Material

`plate_material` · text · Empty text when left out.

Material of the plate body, such as polystyrene or polypropylene. Use the well bottom fields for a bottom made of something else.

### Plate Color

`plate_color` · text · Empty text when left out.

Color of the plate body, such as clear, black, white or natural.

### Well Bottom Material

`well_bottom_material` · text · Empty text when left out.

Material of the well bottoms, such as glass, film or the same plastic as the body.

### Well Bottom Color

`well_bottom_color` · text · Empty text when left out.

Color of the well bottoms. "clear" on a black or white plate means it can be read from below.

## Stacking & Handling

### Stack Height (mm)

`stack_height_mm` · number in millimeters · `null` when not published.

Height each extra plate adds to a stack of plates without lids. Smaller than Height when plates nest into each other. A stack of n plates is Height + (n - 1) x Stack Height.

**Measured:** Vertically from the resting plane of one plate to the resting plane of an identical plate stacked directly on it. No lids.

**Careful:** Not the overall height of one plate, and not the height of a whole stack.

**Drawings:** [9](#drawing-9)

### Lidded Stack Height (mm)

`lidded_stack_height_mm` · number in millimeters · `null` when not published.

Height each extra plate adds to a stack in which every plate has its lid on. A stack of n lidded plates is Lidded Height + (n - 1) x Lidded Stack Height.

**Measured:** Vertically from the resting plane of one lidded plate to the resting plane of an identical lidded plate stacked directly on it.

**Careful:** Not the overall height of one lidded plate, which is Lidded Height.

**Drawings:** [9](#drawing-9)

### Lid Lift Height (mm)

`lid_lift_height_mm` · number in millimeters · `null` when not published.

How far a robot should raise the lid straight up when removing it, so that it clears the plate before moving sideways.

**Measured:** Vertically from the lid's seated position to its position when sideways movement may begin.

**Careful:** Not the thickness or height of the lid.

**Drawings:** [8](#drawing-8)

### Default Grip Offset (mm)

`default_grip_offset_mm` · number in millimeters · `null` when not published.

Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above the surface the item rests on.

**Measured:** Vertically from the resting plane up to the vertical center of the gripper pads, with the item standing on that plane.

**Careful:** Not measured to the bottom edge of the gripper pads, and not a sideways shift.

**Drawings:** [1](#drawing-1)

### Default Lid Grip Offset (mm)

`default_lid_grip_offset_mm` · number in millimeters · `null` when not published.

Height at which a robot should grip the lid while it is on the plate: how far the vertical center of the gripper pads sits above the surface the plate rests on.

**Measured:** Vertically from the plate's resting plane up to the vertical center of the gripper pads, with the lid seated on the plate.

**Careful:** Not measured from the top of the plate or from the bottom of the lid.

**Drawings:** [8](#drawing-8)

## Corner Notches

### NW Corner Notch

`nw_corner_notch` · yes/no · `null` when not published.

Whether the back left corner of the body, the one next to well A1, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [7](#drawing-7)

### NE Corner Notch

`ne_corner_notch` · yes/no · `null` when not published.

Whether the back right corner of the body, next to the last column of row A, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [7](#drawing-7)

### SW Corner Notch

`sw_corner_notch` · yes/no · `null` when not published.

Whether the front left corner of the body, next to column 1 of the last row, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [7](#drawing-7)

### SE Corner Notch

`se_corner_notch` · yes/no · `null` when not published.

Whether the front right corner of the body, next to the last well, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [7](#drawing-7)

### Notch Depth (mm)

`notch_depth_mm` · number in millimeters · `null` when not published.

How far down the corner notches reach. A notch that stops at the skirt has a depth of Height minus Skirt Height.

**Measured:** Vertically from the highest point of the plate down to the lower end of the notch.

**Careful:** Not how far the notch cuts in from the corner when seen from above.

**Drawings:** [7](#drawing-7)

## Chimneys

### Well Chimney Height (mm)

`well_chimney_height_mm` · number in millimeters · `null` when not published.

Height of the raised collar around each well. The well opening is at the top of the collar. 0 on a plate without them.

**Measured:** Vertically from the top deck, the flat surface between the wells, up to the rim of the collar.

**Careful:** Not the wall around the whole plate, which is Plate Chimney Height.

**Drawings:** [6](#drawing-6)

### Well Chimney Thickness (mm)

`well_chimney_thickness_mm` · number in millimeters · `null` when not published.

Wall thickness of the raised collar around each well.

**Measured:** Horizontally from the inside face of the collar to its outside face.

**Drawings:** [6](#drawing-6)

### Plate Chimney Height (mm)

`plate_chimney_height_mm` · number in millimeters · `null` when not published.

Height of the raised wall around the outer edge of the plate's top. The top deck sits this far below the top of the wall. 0 on a plate without one.

**Measured:** Vertically from the top deck, the flat surface between the wells, up to the top of the perimeter wall.

**Careful:** Not the collar around each well, which is Well Chimney Height.

**Drawings:** [6](#drawing-6)

### Plate Chimney Thickness (mm)

`plate_chimney_thickness_mm` · number in millimeters · `null` when not published.

Thickness of the raised wall around the outer edge of the plate's top.

**Measured:** Horizontally from the inside face of the wall to its outside face.

**Drawings:** [6](#drawing-6)

## Treatment & Sterility

### Surface Treatment

`treatment` · text · `null` when not published.

Surface treatment or coating inside the wells, such as "tissue culture treated" or "low binding". "not treated" means the source says so.

### Sterile

`sterile` · yes/no · `null` when not published.

Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later.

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
