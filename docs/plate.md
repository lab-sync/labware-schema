<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Plates

A plate or reservoir: one or more wells in a single molded part, usually on the standard footprint.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. The parts of a plate: flange, skirt, top deck and wells**

![The parts of a plate: flange, skirt, top deck and wells](drawings/plate-parts.svg)

<a id="drawing-2"></a>

**Drawing 2. Plate from the front: heights and lengths along X**

![Plate from the front: heights and lengths along X](drawings/plate-front.svg)

<a id="drawing-3"></a>

**Drawing 3. Plate from the side: widths along Y**

![Plate from the side: widths along Y](drawings/plate-side.svg)

<a id="drawing-4"></a>

**Drawing 4. Front view of the centered flange projection on a long side**

![Front view of the centered flange projection on a long side](drawings/plate-flange-projection.svg)

<a id="drawing-5"></a>

**Drawing 5. Plate from above: footprint and well positions**

![Plate from above: footprint and well positions](drawings/plate-top.svg)

<a id="drawing-6"></a>

**Drawing 6. One well, cut through the middle and from above**

![One well, cut through the middle and from above](drawings/plate-well.svg)

<a id="drawing-7"></a>

**Drawing 7. Well Length and Well Width for each well opening shape**

![Well Length and Well Width for each well opening shape](drawings/plate-well-shapes.svg)

<a id="drawing-8"></a>

**Drawing 8. Inside floor elevations across a flat-bottom plate**

![Inside floor elevations across a flat-bottom plate](drawings/plate-elevation.svg)

<a id="drawing-9"></a>

**Drawing 9. Well bottom fillet in section and opening corner from above**

![Well bottom fillet in section and opening corner from above](drawings/plate-radii.svg)

<a id="drawing-10"></a>

**Drawing 10. One reservoir cavity with a patterned floor, from above**

![One reservoir cavity with a patterned floor, from above](drawings/plate-floor.svg)

<a id="drawing-11"></a>

**Drawing 11. Raised rims, cut through the edge of the plate**

![Raised rims, cut through the edge of the plate](drawings/plate-chimneys.svg)

<a id="drawing-12"></a>

**Drawing 12. A semi-skirted plate, cut through its edge**

![A semi-skirted plate, cut through its edge](drawings/plate-semi-skirt.svg)

<a id="drawing-13"></a>

**Drawing 13. Corner notches, from above and from the front**

![Corner notches, from above and from the front](drawings/plate-notches.svg)

<a id="drawing-14"></a>

**Drawing 14. Lids: height, gripping and lifting**

![Lids: height, gripping and lifting](drawings/plate-lids.svg)

<a id="drawing-15"></a>

**Drawing 15. Plates in a stack**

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

**Careful:** Not the length of the narrower skirt above the flange.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint length).

**Drawings:** [1](#drawing-1), [2](#drawing-2), [5](#drawing-5)

### Width (mm)

`width_mm` · number in millimeters · `null` when not published.

Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on standard-footprint labware.

**Measured:** Horizontally between the back (row A side) and front outside edges of the base, at the resting plane. No lid.

**Careful:** Not the width of the narrower skirt above the flange.

**Standard:** ANSI/SLAS 1-2004, section 4.1.1 (footprint width).

**Drawings:** [3](#drawing-3), [5](#drawing-5)

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Overall height of the plate without a lid. Includes well chimneys and a perimeter wall if the plate has them.

**Measured:** Vertically from the resting plane up to the highest point of the plate. No lid, seal or contents.

**Careful:** Not the pitch between successive plates in a stack.

**Standard:** ANSI/SLAS 2-2004, section 4.1.1.2 (overall plate height).

**Drawings:** [1](#drawing-1), [2](#drawing-2), [11](#drawing-11), [12](#drawing-12), [15](#drawing-15)

### Empty Mass (g)

`empty_mass_g` · number in grams · `null` when not published.

Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on its own, a rack without tubes and a tip box without tips.

**Measured:** Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or loaded assembly mass is available.

### Flange Height (mm)

`flange_height_mm` · number in millimeters · `null` when not published.

Height of the flange, the wider rim around the base of the plate. ANSI/SLAS calls it the bottom outside flange; it is often loosely called the skirt. 0 on a plate with no flange, which includes a semi-skirted plate; record a semi-skirt in Semi-Skirt Drop.

**Measured:** Vertically from the resting plane to the top edge of the flange where the outside wall steps inward. Measure away from any raised center projection.

**Careful:** Not the external clearance under the wells, and not the skirt, the wall that hangs from the top deck, which Skirt Type and Semi-Skirt Drop describe.

**Standard:** ANSI/SLAS 3-2004 (flange height).

**Drawings:** [1](#drawing-1), [2](#drawing-2), [4](#drawing-4)

### Flange Center Projection Length (mm)

`flange_center_projection_length_mm` · number in millimeters · `null` when not published.

Span of the raised rectangular section centered on a long side of the flange. Use 0 when the flange has no center projection.

**Measured:** Along X between the left and right edges of the projection where it rises from the ordinary flange. Measure one projection even when both long sides have one.

**Standard:** ANSI/SLAS 3-2004, section 4.4.2.2 and Figure 1.

**Drawings:** [1](#drawing-1), [4](#drawing-4)

### Flange Center Projection Height (mm)

`flange_center_projection_height_mm` · number in millimeters · `null` when not published.

Height of the flange at the raised center of a long side. Use 0 when the flange has no center projection.

**Measured:** Vertically from the resting plane to the top edge of the center projection. If the projection is present, subtract Flange Height to get the rise above the surrounding flange.

**Careful:** Not the additional rise above the surrounding flange.

**Standard:** ANSI/SLAS 3-2004, section 4.4.2.3 and Figure 1.

**Drawings:** [1](#drawing-1), [4](#drawing-4)

### Lidded Height (mm)

`lidded_height_mm` · number in millimeters · `null` when not published.

Overall height of the plate with the lid named in reference_lid_name fully seated.

**Measured:** Vertically from the resting plane up to the highest point of the lid, with the lid resting on the plate.

**Careful:** Not the height of the lid by itself or the pitch between successive lidded plates.

**Drawings:** [14](#drawing-14), [15](#drawing-15)

### Well Bottom Clearance (mm)

`well_bottom_clearance_mm` · number in millimeters · `null` when not published.

Gap under the wells: how far the outside of the well bottoms sits above the surface the plate rests on. Also called external clearance to the plate bottom.

**Measured:** Vertically from the resting plane up to the lowest outside surface of the well bottoms. Plate empty, no lid.

**Careful:** Not the height of the floor inside the well (well bottom elevation), which also includes Well Bottom Thickness.

**Standard:** ANSI/SLAS 2-2004, section 4.1.3 (external clearance to the plate bottom).

**Drawings:** [6](#drawing-6)

### Skirt Type

`skirt_type` · text · `skirted` when left out.

How far the skirt, the outer wall that hangs from the edge of the top deck, reaches down around the wells. This decides how the plate sits in a nest and whether a robot can grip it. Mostly relevant to PCR plates; other plates are normally skirted.

**Known values** (others are allowed): [see definitions](vocabularies.md#skirt_types)

`skirted`, `semi-skirted`, `unskirted`

### Semi-Skirt Drop (mm)

`semi_skirt_drop_mm` · number in millimeters · `null` when not published.

How far a semi-skirt reaches down from the top deck. A semi-skirt hangs from the edge of the deck and ends above the resting plane, leaving the lower part of the wells exposed. 0 on a skirted or unskirted plate.

**Measured:** Vertically from the top deck down to the lower edge of the skirt, on a long side of the plate. Away from any notch or cutout in the skirt.

**Careful:** Not Flange Height, which is measured up from the resting plane to the top of the rim at the base of a plate.

**Drawings:** [1](#drawing-1), [12](#drawing-12)

### Top of Flange Length (mm)

`top_of_flange_length_mm` · number in millimeters · `null` when not published.

Outside length of the flange at its top edge. Slightly less than Length because molded walls lean inward.

**Measured:** Horizontally along X between the left and right outside faces of the flange, at the height of the top of the flange.

**Careful:** Not the length of the skirt just above the flange, which is Skirt Above Flange Length.

**Drawings:** [1](#drawing-1), [2](#drawing-2)

### Top of Flange Width (mm)

`top_of_flange_width_mm` · number in millimeters · `null` when not published.

Outside width of the flange at its top edge. Slightly less than Width because molded walls lean inward.

**Measured:** Horizontally along Y between the back and front outside faces of the flange, at the height of the top of the flange.

**Careful:** Not the width of the skirt just above the flange, which is Skirt Above Flange Width.

**Drawings:** [3](#drawing-3)

### Skirt Above Flange Length (mm)

`skirt_above_flange_length_mm` · number in millimeters · `null` when not published.

Outside length of the skirt, the plate's outer wall, where it rises from the flange after stepping inward.

**Measured:** Horizontally along X between the left and right outside faces of the skirt, just above the top of the flange.

**Careful:** Not the length of the flange itself, which is Top of Flange Length.

**Drawings:** [1](#drawing-1), [2](#drawing-2)

### Skirt Above Flange Width (mm)

`skirt_above_flange_width_mm` · number in millimeters · `null` when not published.

Outside width of the skirt, the plate's outer wall, where it rises from the flange after stepping inward.

**Measured:** Horizontally along Y between the back and front outside faces of the skirt, just above the top of the flange.

**Careful:** Not the width of the flange itself, which is Top of Flange Width.

**Drawings:** [3](#drawing-3)

### Top of Plate Length (mm)

`top_of_plate_length_mm` · number in millimeters · `null` when not published.

Outside length of the plate body at its top face. This is the part a lid, or the plate stacked above, fits around.

**Measured:** Horizontally along X between the left and right outside faces of the body, at its top edge. No lid.

**Drawings:** [1](#drawing-1), [2](#drawing-2)

### Top of Plate Width (mm)

`top_of_plate_width_mm` · number in millimeters · `null` when not published.

Outside width of the plate body at its top face. This is the part a lid, or the plate stacked above, fits around.

**Measured:** Horizontally along Y between the back and front outside faces of the body, at its top edge. No lid.

**Drawings:** [3](#drawing-3)

### Deck Thickness (mm)

`deck_thickness_mm` · number in millimeters · `null` when not published.

Thickness of the top deck, the flat sheet between the wells that the wells hang from. Most visible on a PCR plate, where the wells stand apart underneath as separate tubes.

**Measured:** Vertically through the deck between two wells, from its top surface to its underside. Away from any rib, chimney or perimeter wall.

**Careful:** Not Well Bottom Thickness, which is measured through the floor of a well.

**Drawings:** [1](#drawing-1), [12](#drawing-12)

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

**Careful:** Not measured from the edge of the narrower skirt above the flange, and not from the center of the labware.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [5](#drawing-5)

### A1 Center Y (mm)

`a1_center_y_mm` · number in millimeters · `null` when not published.

How far the center of well A1 is from the back edge of the footprint, the edge nearest row A.

**Measured:** Horizontally along Y from the back outside edge of the footprint to the center of well A1.

**Careful:** Not measured from the front edge, as software with its origin at the front left would do.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [5](#drawing-5)

### Row Pitch (mm)

`row_pitch_mm` · number in millimeters · `null` when not published.

Spacing between adjacent rows of wells or cavities, such as A and B. Use Floor Row Pitch for the pattern inside a cavity.

**Measured:** Horizontally along Y between the centers of wells in the same column of successive rows. Zero for a single row, even when the floor has a pattern.

**Careful:** Not the gap between the walls of two wells, and not the spacing within a row, which is Column Pitch.

**Standard:** ANSI/SLAS 4-2004 (well row position).

**Drawings:** [5](#drawing-5)

### Column Pitch (mm)

`column_pitch_mm` · number in millimeters · `null` when not published.

Spacing between adjacent columns of wells or cavities, such as 1 and 2. Use Floor Column Pitch for the pattern inside a cavity.

**Measured:** Horizontally along X between the centers of wells in the same row of successive columns. Zero for a single column, even when the floor has a pattern.

**Careful:** Not the gap between the walls of two wells, and not the spacing within a column, which is Row Pitch.

**Standard:** ANSI/SLAS 4-2004 (well column position).

**Drawings:** [5](#drawing-5)

## Well

### Max Well Volume (uL)

`max_well_volume_ul` · number in microliters · `null` when not published.

Total volume one well holds when filled to the brim. Also called total well volume or full capacity.

**Measured:** Liquid level with the well opening, with a flat surface. If only a recommended maximum is published, record it under Max Working Well Volume and leave this field unset.

**Careful:** Not the working volume, which is the smaller amount recommended for use.

### Min Working Well Volume (uL)

`min_working_well_volume_ul` · number in microliters · `null` when not published.

The smallest volume the manufacturer recommends for use in one well or reservoir cavity.

**Measured:** Use the published lower working limit per well. Leave unset if the manufacturer gives only the maximum working volume or the full capacity.

### Max Working Well Volume (uL)

`max_working_well_volume_ul` · number in microliters · `null` when not published.

The largest volume the manufacturer recommends for use in one well or reservoir cavity.

**Measured:** Use the published upper working limit per well. Leave unset if the manufacturer gives only the minimum working volume or the full capacity.

### Well Opening Shape

`well_opening_shape` · text · `null` when not published.

Outline of a well opening viewed from above, independent of the shape of the floor.

**Known values** (others are allowed): [see definitions](vocabularies.md#well_opening_shapes)

`circular`, `square`, `rectangular`, `diamond`

### Well Length (mm)

`well_length_mm` · number in millimeters · `null` when not published.

Inside size of the well opening along X. The diameter of a circular well; the corner-to-corner distance of a diamond well.

**Measured:** Horizontally along X between the inside walls of the well, at the well opening.

**Careful:** Not the size at the bottom of the well, which is smaller when the walls taper.

**Drawings:** [6](#drawing-6), [7](#drawing-7)

### Well Width (mm)

`well_width_mm` · number in millimeters · `null` when not published.

Inside size of the well opening along Y. The same as Well Length on circular, square and diamond wells.

**Measured:** Horizontally along Y between the inside walls of the well, at the well opening.

**Careful:** Not the size at the bottom of the well, which is smaller when the walls taper.

**Drawings:** [6](#drawing-6), [7](#drawing-7)

### Well Opening Corner Radius (mm)

`well_opening_corner_radius_mm` · number in millimeters · `null` when not published.

Inside radius of a rounded corner on a square, rectangular or diamond-shaped opening. Zero for a sharp corner.

**Measured:** In the horizontal plane of the opening, from the center of the corner arc to the inside wall. Leave unset for a circular opening.

**Careful:** Not the radius where the wall meets the floor.

**Drawings:** [9](#drawing-9)

### Well Depth (mm)

`well_depth_mm` · number in millimeters · `null` when not published.

Full inside depth of the well, down to its deepest point.

**Measured:** Vertically from the well opening down to the lowest point inside the well. Where wells have chimneys, the opening is the rim of the chimney.

**Careful:** Not the height of the plate minus the gap underneath, which also includes Well Bottom Thickness.

**Standard:** ANSI/SLAS 6-2012, section 3.9 (well depth).

**Drawings:** [6](#drawing-6), [11](#drawing-11)

### Well Bottom Shape

`well_bottom_shape` · text · `null` when not published.

Inside profile of a single well or cavity. Use patterned for a reservoir floor with an array of features. Specify the shape, counts and spacing within each cavity in the Reservoir Floor fields.

**Known values** (others are allowed): [see definitions](vocabularies.md#well_bottom_shapes)

`flat`, `conical`, `pcr`, `v`, `pyramid`, `patterned`, `spheroid`, `round`, `u`, `c`

### Well Bottom Edge Length (mm)

`well_bottom_edge_length_mm` · number in millimeters · `null` when not published.

Inside size of the well along X at the level where the shaped bottom begins. On a flat well, the size of the flat floor.

**Measured:** Horizontally along X between the inside walls, at Well Bottom Transition Depth. Measured to the sharp corner, ignoring any small fillet.

**Careful:** Not the size of the opening, which is Well Length.

**Standard:** ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).

**Drawings:** [6](#drawing-6)

### Well Bottom Edge Width (mm)

`well_bottom_edge_width_mm` · number in millimeters · `null` when not published.

Inside size of the well along Y at the level where the shaped bottom begins. On a flat well, the size of the flat floor.

**Measured:** Horizontally along Y between the inside walls, at Well Bottom Transition Depth. Measured to the sharp corner, ignoring any small fillet.

**Careful:** Not the size of the opening, which is Well Width.

**Standard:** ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).

**Drawings:** [6](#drawing-6)

### Well Bottom Transition Depth (mm)

`well_bottom_transition_depth_mm` · number in millimeters · `null` when not published.

Depth at which the straight part of the well ends and the shaped bottom begins. For a flat well without a fillet, use the full well depth.

**Measured:** Vertically from the well opening down to the start of the bottom profile. On a C-bottom well, use the point where the wall becomes tangent to the fillet.

**Careful:** Not the height of the shaped bottom itself (that is Well Depth minus this value), and not the gap under the plate.

**Drawings:** [6](#drawing-6)

### Well Bottom Fillet Radius (mm)

`well_bottom_fillet_radius_mm` · number in millimeters · `null` when not published.

Inside radius of the curved transition from the side wall to a flat floor, as on a C-bottom well.

**Measured:** In a vertical section perpendicular to the wall, from the center of the fillet arc to its inside surface. Zero for a sharp junction.

**Careful:** Not the radius of a fully rounded U-bottom or the corner radius seen from above.

**Drawings:** [9](#drawing-9)

### Well Bottom Thickness (um)

`well_bottom_thickness_um` · number in micrometers · `null` when not published.

Thickness of the material forming the bottom of the well. Given in micrometers, not millimeters: 0.19 mm is 190.

**Measured:** Vertically through the bottom, from the inside surface at the lowest point of the well to the outside surface below it. The average over the plate where the source gives one.

**Careful:** Not the clearance between the resting plane and the outside of the well bottom.

**Standard:** ANSI/SLAS 6-2012, section 3.10 (bottom thickness).

**Drawings:** [6](#drawing-6)

### Well Wall Thickness (mm)

`well_wall_thickness_mm` · number in millimeters · `null` when not published.

Thickness of the side wall of a well. Matters where each well has a wall of its own under the deck, as the tubes of a PCR plate do.

**Measured:** Horizontally through the side wall of one well, from its inside face to its outside face, just below the top deck. Away from any rib joining it to its neighbors.

**Careful:** Not Well Chimney Thickness, which is the collar above the deck, and not Well Bottom Thickness, which is measured through the floor.

**Drawings:** [1](#drawing-1), [12](#drawing-12)

### Well Bottom Elevation (mm)

`well_bottom_elevation_mm` · number in millimeters · `null` when not published.

Nominal height of the inside floor of a flat-bottom well above the resting plane.

**Measured:** Vertically up from the resting plane to the inside floor at the well center. Use a published nominal value for the plate.

**Careful:** Not the clearance to the outside of the well bottom, which excludes the bottom material.

**Standard:** ANSI/SLAS 6-2012, section 3.6 (well bottom elevation).

**Drawings:** [8](#drawing-8)

### Well Bottom Elevation Variation (mm)

`well_bottom_elevation_variation_mm` · number in millimeters · `null` when not published.

Maximum permitted difference in well bottom elevation across one flat-bottom plate.

**Measured:** Subtract the lowest elevation at any well center from the highest one on the same plate, both measured from the resting plane. Record the published upper limit.

**Careful:** Not the variation within one well or the tolerance on nominal elevation.

**Standard:** ANSI/SLAS 6-2012, section 3.7 (well bottom elevation variation).

**Drawings:** [8](#drawing-8)

## Reservoir Floor

### Floor Feature Shape

`floor_feature_shape` · text · `null` when not published.

Shape of a repeating feature inside a reservoir cavity. Use Floor Rows and Floor Columns to specify the layout within each cavity.

**Known values** (others are allowed): [see definitions](vocabularies.md#floor_feature_shapes)

`pyramid`, `row_trough`, `column_trough`

### Floor Rows

`floor_rows` · whole number · `null` when not published.

Number of rows of floor features in each cavity. Count features within a single cavity even when the reservoir contains several cavities.

### Floor Columns

`floor_columns` · whole number · `null` when not published.

Number of columns of floor features in each cavity. Count features within a single cavity even when the reservoir contains several cavities.

### Floor First Center X (mm)

`floor_first_center_x_mm` · number in millimeters · `null` when not published.

Distance along X from the left inside edge of the cavity opening to the center of the first floor feature.

**Measured:** In top view, measure along X from the left bound of the opening to the feature in the back row and leftmost column of this cavity.

**Careful:** Not a distance from the outside of the plate.

**Drawings:** [10](#drawing-10)

### Floor First Center Y (mm)

`floor_first_center_y_mm` · number in millimeters · `null` when not published.

Distance along Y from the back inside edge of the cavity opening to the center of the first floor feature.

**Measured:** In top view, measure along Y from the back bound of the opening to the feature in the back row and leftmost column of this cavity.

**Careful:** Not a distance from the outside of the plate.

**Drawings:** [10](#drawing-10)

### Floor Row Pitch (mm)

`floor_row_pitch_mm` · number in millimeters · `null` when not published.

Spacing along Y between adjacent rows of floor features in a single reservoir cavity.

**Measured:** Measure center to center along Y between features in the same column of the pattern. Zero for a single row of features.

**Careful:** Not the spacing between rows of separate cavities.

**Drawings:** [10](#drawing-10)

### Floor Column Pitch (mm)

`floor_column_pitch_mm` · number in millimeters · `null` when not published.

Spacing along X between adjacent columns of floor features in a single reservoir cavity.

**Measured:** Measure center to center along X between features in the same row of the pattern. Zero for a single column of features.

**Careful:** Not the spacing between columns of separate cavities.

**Drawings:** [10](#drawing-10)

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

## Stacking & Handling

### Stack Pitch (mm)

`stack_pitch_mm` · number in millimeters · `null` when not published.

Vertical pitch between identical plates stacked without lids. A stack of n plates has the height of one plate plus (n - 1) times this pitch.

**Measured:** Vertically from the resting plane of one plate to the resting plane of an identical plate stacked directly on it. No lids.

**Careful:** Not the overall height of one plate, and not the height of a whole stack.

**Drawings:** [15](#drawing-15)

### Lidded Stack Pitch (mm)

`lidded_stack_pitch_mm` · number in millimeters · `null` when not published.

Vertical pitch between identical plates, each covered by the lid named in reference_lid_name. A stack of n lidded plates has the height of one lidded plate plus (n - 1) times this pitch.

**Measured:** Vertically from the resting plane of one lidded plate to the resting plane of an identical lidded plate stacked directly on it.

**Careful:** Not the overall height of one lidded plate, which is Lidded Height.

**Drawings:** [15](#drawing-15)

### Lid Lift Height (mm)

`lid_lift_height_mm` · number in millimeters · `null` when not published.

Vertical distance needed to lift the lid named in reference_lid_name clear of the plate before moving sideways. Leave unset for a lid that stays attached.

**Measured:** Vertically from the lid's seated position to its position when sideways movement may begin.

**Careful:** Not the thickness or height of the lid.

**Drawings:** [14](#drawing-14)

### Default Grip Offset (mm)

`default_grip_offset_mm` · number in millimeters · `null` when not published.

Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above the surface the item rests on.

**Measured:** Vertically from the resting plane up to the vertical center of the gripper pads, with the item standing on that plane.

**Careful:** Not measured to the bottom edge of the gripper pads, and not a sideways shift.

**Drawings:** [2](#drawing-2)

### Default Lid Grip Offset (mm)

`default_lid_grip_offset_mm` · number in millimeters · `null` when not published.

Height of the gripper pad centers above the plate's resting plane while gripping the seated lid named in reference_lid_name.

**Measured:** Vertically from the plate's resting plane up to the vertical center of the gripper pads, with the lid seated on the plate.

**Careful:** Not the grip height of the loose lid. That measurement is default_grip_offset_mm on the lid.

**Drawings:** [14](#drawing-14)

## Corner Notches

### NW Corner Notch

`nw_corner_notch` · yes/no · `null` when not published.

Whether the back left corner of the body, the one next to well A1, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [13](#drawing-13)

### NE Corner Notch

`ne_corner_notch` · yes/no · `null` when not published.

Whether the back right corner of the body, next to the last column of row A, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [13](#drawing-13)

### SW Corner Notch

`sw_corner_notch` · yes/no · `null` when not published.

Whether the front left corner of the body, next to column 1 of the last row, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [13](#drawing-13)

### SE Corner Notch

`se_corner_notch` · yes/no · `null` when not published.

Whether the front right corner of the body, next to the last well, is cut off at an angle.

**Standard:** ANSI/SLAS 3-2004 (chamfers).

**Drawings:** [13](#drawing-13)

### Notch Depth (mm)

`notch_depth_mm` · number in millimeters · `null` when not published.

How far down the corner notches reach. A notch that stops at the flange has a depth of Height minus Flange Height.

**Measured:** Vertically from the highest point of the plate down to the lower end of the notch.

**Careful:** Not how far the notch cuts in from the corner when seen from above.

**Drawings:** [13](#drawing-13)

## Well Chimneys & Perimeter Wall

### Well Chimney Height (mm)

`well_chimney_height_mm` · number in millimeters · `null` when not published.

Height of the raised collar around each well. The well opening is at the top of the collar. 0 on a plate without them.

**Measured:** Vertically from the top deck, the flat surface between the wells, up to the rim of the collar.

**Careful:** Not the height of the perimeter wall around the whole plate.

**Drawings:** [11](#drawing-11)

### Well Chimney Thickness (mm)

`well_chimney_thickness_mm` · number in millimeters · `null` when not published.

Wall thickness of the raised collar around each well.

**Measured:** Horizontally from the inside face of the collar to its outside face.

**Drawings:** [11](#drawing-11)

### Perimeter Wall Height (mm)

`perimeter_wall_height_mm` · number in millimeters · `null` when not published.

Height of the raised wall around the outer edge of the plate's top. The top deck sits this far below the top of the wall. 0 on a plate without one.

**Measured:** Vertically from the top deck, the flat surface between the wells, up to the top of the perimeter wall.

**Careful:** Not the collar around each well, which is Well Chimney Height.

**Drawings:** [11](#drawing-11)

### Perimeter Wall Thickness (mm)

`perimeter_wall_thickness_mm` · number in millimeters · `null` when not published.

Thickness of the raised wall around the outer edge of the plate's top.

**Measured:** Horizontally from the inside face of the wall to its outside face.

**Drawings:** [11](#drawing-11)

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

### Definition Revision

`definition_revision` · text · `null` when not published.

Revision assigned to this catalog definition independently of the schema package version. Preserve the original revision text.

### Data Sheet URL

`data_sheet_url` · web address · `null` when not published.

Web address of the manufacturer's data sheet, drawing or product page that the values came from.

### Source Revision

`source_revision` · text · `null` when not published.

Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any leading zeros.

### 3D Model URL

`model_url` · web address · `null` when not published.

Web address of a 3D model of the labware, such as a STEP or GLB file.
