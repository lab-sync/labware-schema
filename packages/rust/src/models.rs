//! Labware definitions.
//!
//! Generated from schema/ by `python -m generator build`. Do not edit.

use std::collections::BTreeMap;

use serde::{Deserialize, Deserializer, Serialize};
use serde_json::Value;

/// JSON has one kind of number, so 8.0 is as much a count as 8.
fn whole_number<'de, D: Deserializer<'de>>(deserializer: D) -> Result<Option<u32>, D::Error> {
    match Option::<f64>::deserialize(deserializer)? {
        None => Ok(None),
        Some(n) if n.fract() == 0.0 && (0.0..=f64::from(u32::MAX)).contains(&n) => Ok(Some(n as u32)),
        Some(n) => Err(serde::de::Error::custom(format!("{n} is not a whole number from 0 to {}", u32::MAX))),
    }
}

checked_definition! {
/// A plate or reservoir: one or more wells in a single molded part, usually on the standard
/// footprint.
#[derive(Debug, Clone, PartialEq, Serialize)]
#[non_exhaustive]
pub struct PlateDefinition {
    /// Unique identifier of the definition, usually the manufacturer and part number in lowercase,
    /// such as corning_3342. Other records refer to the labware by this name.
    pub name: String,
    /// Free text about the labware: what it is for, which part numbers it covers, and where its
    /// numbers came from.
    #[serde(default)]
    pub description: String,
    /// Company that makes the labware, not the distributor that sells it. Empty if unknown.
    #[serde(default)]
    pub manufacturer: String,
    /// The manufacturer's own name for the product, as printed on its catalog page or data sheet.
    #[serde(default)]
    pub product_name: String,
    /// The manufacturer's catalog or order number (SKU) for exactly this item. Variants with
    /// different geometry get their own definition.
    #[serde(default)]
    pub part_number: String,
    /// Short name for the kind of plate, normally the well count followed by the type: "96 Well
    /// Plate", "96 Deep Well Plate", "Reservoir 12 Cavity".
    #[serde(default)]
    pub labware_format: String,
    /// Outside length of the base footprint, along the direction in which column numbers increase
    /// (X). 127.76 mm on standard-footprint labware.
    ///
    /// Measured: Horizontally between the left and right outside edges of the base, at the resting
    /// plane. No lid.
    ///
    /// Not the length of the narrower skirt above the flange.
    ///
    /// Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
    #[serde(default)]
    pub length_mm: Option<f64>,
    /// Outside width of the base footprint, along the direction in which row letters advance (Y).
    /// 85.48 mm on standard-footprint labware.
    ///
    /// Measured: Horizontally between the back (row A side) and front outside edges of the base, at
    /// the resting plane. No lid.
    ///
    /// Not the width of the narrower skirt above the flange.
    ///
    /// Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
    #[serde(default)]
    pub width_mm: Option<f64>,
    /// Overall height of the plate without a lid. Includes well chimneys and a perimeter wall if
    /// the plate has them.
    ///
    /// Measured: Vertically from the resting plane up to the highest point of the plate. No lid,
    /// seal or contents.
    ///
    /// Not the pitch between successive plates in a stack.
    ///
    /// Standard: ANSI/SLAS 2-2004, section 4.1.1.2 (overall plate height).
    #[serde(default)]
    pub height_mm: Option<f64>,
    /// Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers.
    /// Weigh a lid on its own, a rack without tubes and a tip box without tips.
    ///
    /// Measured: Use the published mass of the bare item. Leave unset if only a shipping weight,
    /// pack weight or loaded assembly mass is available.
    #[serde(default)]
    pub empty_mass_g: Option<f64>,
    /// Height of the flange, the wider rim around the base of the plate. ANSI/SLAS calls it the
    /// bottom outside flange; it is often loosely called the skirt. 0 on a plate with no flange,
    /// which includes a semi-skirted plate; record a semi-skirt in Semi-Skirt Drop.
    ///
    /// Measured: Vertically from the resting plane to the top edge of the flange where the outside
    /// wall steps inward. Measure away from any raised center projection.
    ///
    /// Not the external clearance under the wells, and not the skirt, the wall that hangs from the
    /// top deck, which Skirt Type and Semi-Skirt Drop describe.
    ///
    /// Standard: ANSI/SLAS 3-2004 (flange height).
    #[serde(default)]
    pub flange_height_mm: Option<f64>,
    /// Span of the raised rectangular section centered on a long side of the flange. Use 0 when the
    /// flange has no center projection.
    ///
    /// Measured: Along X between the left and right edges of the projection where it rises from the
    /// ordinary flange. Measure one projection even when both long sides have one.
    ///
    /// Standard: ANSI/SLAS 3-2004, section 4.4.2.2 and Figure 1.
    #[serde(default)]
    pub flange_center_projection_length_mm: Option<f64>,
    /// Height of the flange at the raised center of a long side. Use 0 when the flange has no
    /// center projection.
    ///
    /// Measured: Vertically from the resting plane to the top edge of the center projection. If the
    /// projection is present, subtract Flange Height to get the rise above the surrounding flange.
    ///
    /// Not the additional rise above the surrounding flange.
    ///
    /// Standard: ANSI/SLAS 3-2004, section 4.4.2.3 and Figure 1.
    #[serde(default)]
    pub flange_center_projection_height_mm: Option<f64>,
    /// Overall height of the plate with the lid named in reference_lid_name fully seated.
    ///
    /// Measured: Vertically from the resting plane up to the highest point of the lid, with the lid
    /// resting on the plate.
    ///
    /// Not the height of the lid by itself or the pitch between successive lidded plates.
    #[serde(default)]
    pub lidded_height_mm: Option<f64>,
    /// Gap under the wells: how far the outside of the well bottoms sits above the surface the
    /// plate rests on. Also called external clearance to the plate bottom.
    ///
    /// Measured: Vertically from the resting plane up to the lowest outside surface of the well
    /// bottoms. Plate empty, no lid.
    ///
    /// Not the height of the floor inside the well (well bottom elevation), which also includes
    /// Well Bottom Thickness.
    ///
    /// Standard: ANSI/SLAS 2-2004, section 4.1.3 (external clearance to the plate bottom).
    #[serde(default)]
    pub well_bottom_clearance_mm: Option<f64>,
    /// How far the skirt, the outer wall that hangs from the edge of the top deck, reaches down
    /// around the wells. This decides how the plate sits in a nest and whether a robot can grip it.
    /// Mostly relevant to PCR plates; other plates are normally skirted.
    #[serde(default = "default_plate_skirt_type")]
    pub skirt_type: String,
    /// How far a semi-skirt reaches down from the top deck. A semi-skirt hangs from the edge of the
    /// deck and ends above the resting plane, leaving the lower part of the wells exposed. 0 on a
    /// skirted or unskirted plate.
    ///
    /// Measured: Vertically from the top deck down to the lower edge of the skirt, on a long side
    /// of the plate. Away from any notch or cutout in the skirt.
    ///
    /// Not Flange Height, which is measured up from the resting plane to the top of the rim at the
    /// base of a plate.
    #[serde(default)]
    pub semi_skirt_drop_mm: Option<f64>,
    /// Outside length of the flange at its top edge. Slightly less than Length because molded walls
    /// lean inward.
    ///
    /// Measured: Horizontally along X between the left and right outside faces of the flange, at
    /// the height of the top of the flange.
    ///
    /// Not the length of the skirt just above the flange, which is Skirt Above Flange Length.
    #[serde(default)]
    pub top_of_flange_length_mm: Option<f64>,
    /// Outside width of the flange at its top edge. Slightly less than Width because molded walls
    /// lean inward.
    ///
    /// Measured: Horizontally along Y between the back and front outside faces of the flange, at
    /// the height of the top of the flange.
    ///
    /// Not the width of the skirt just above the flange, which is Skirt Above Flange Width.
    #[serde(default)]
    pub top_of_flange_width_mm: Option<f64>,
    /// Outside length of the skirt, the plate's outer wall, where it rises from the flange after
    /// stepping inward.
    ///
    /// Measured: Horizontally along X between the left and right outside faces of the skirt, just
    /// above the top of the flange.
    ///
    /// Not the length of the flange itself, which is Top of Flange Length.
    #[serde(default)]
    pub skirt_above_flange_length_mm: Option<f64>,
    /// Outside width of the skirt, the plate's outer wall, where it rises from the flange after
    /// stepping inward.
    ///
    /// Measured: Horizontally along Y between the back and front outside faces of the skirt, just
    /// above the top of the flange.
    ///
    /// Not the width of the flange itself, which is Top of Flange Width.
    #[serde(default)]
    pub skirt_above_flange_width_mm: Option<f64>,
    /// Outside length of the plate body at its top face. This is the part a lid, or the plate
    /// stacked above, fits around.
    ///
    /// Measured: Horizontally along X between the left and right outside faces of the body, at its
    /// top edge. No lid.
    #[serde(default)]
    pub top_of_plate_length_mm: Option<f64>,
    /// Outside width of the plate body at its top face. This is the part a lid, or the plate
    /// stacked above, fits around.
    ///
    /// Measured: Horizontally along Y between the back and front outside faces of the body, at its
    /// top edge. No lid.
    #[serde(default)]
    pub top_of_plate_width_mm: Option<f64>,
    /// Thickness of the top deck, the flat sheet between the wells that the wells hang from. Most
    /// visible on a PCR plate, where the wells stand apart underneath as separate tubes.
    ///
    /// Measured: Vertically through the deck between two wells, from its top surface to its
    /// underside. Away from any rib, chimney or perimeter wall.
    ///
    /// Not Well Bottom Thickness, which is measured through the floor of a well.
    #[serde(default)]
    pub deck_thickness_mm: Option<f64>,
    /// Number of rows of wells. Rows are lettered from the back (A, B, C, ...) and run left to
    /// right.
    #[serde(default, deserialize_with = "whole_number")]
    pub rows: Option<u32>,
    /// Number of columns of wells. Columns are numbered from the left (1, 2, 3, ...) and run back
    /// to front.
    #[serde(default, deserialize_with = "whole_number")]
    pub columns: Option<u32>,
    /// How far the center of well A1 is from the left edge of the footprint. A1 is at the back left
    /// when viewed from above.
    ///
    /// Measured: Horizontally along X from the left outside edge of the footprint to the center of
    /// well A1.
    ///
    /// Not measured from the edge of the narrower skirt above the flange, and not from the center
    /// of the labware.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well column position).
    #[serde(default)]
    pub a1_center_x_mm: Option<f64>,
    /// How far the center of well A1 is from the back edge of the footprint, the edge nearest row
    /// A.
    ///
    /// Measured: Horizontally along Y from the back outside edge of the footprint to the center of
    /// well A1.
    ///
    /// Not measured from the front edge, as software with its origin at the front left would do.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well row position).
    #[serde(default)]
    pub a1_center_y_mm: Option<f64>,
    /// Spacing between adjacent rows of wells or cavities, such as A and B. Use Floor Row Pitch for
    /// the pattern inside a cavity.
    ///
    /// Measured: Horizontally along Y between the centers of wells in the same column of successive
    /// rows. Zero for a single row, even when the floor has a pattern.
    ///
    /// Not the gap between the walls of two wells, and not the spacing within a row, which is
    /// Column Pitch.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well row position).
    #[serde(default)]
    pub row_pitch_mm: Option<f64>,
    /// Spacing between adjacent columns of wells or cavities, such as 1 and 2. Use Floor Column
    /// Pitch for the pattern inside a cavity.
    ///
    /// Measured: Horizontally along X between the centers of wells in the same row of successive
    /// columns. Zero for a single column, even when the floor has a pattern.
    ///
    /// Not the gap between the walls of two wells, and not the spacing within a column, which is
    /// Row Pitch.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well column position).
    #[serde(default)]
    pub column_pitch_mm: Option<f64>,
    /// Total volume one well holds when filled to the brim. Also called total well volume or full
    /// capacity.
    ///
    /// Measured: Liquid level with the well opening, with a flat surface. If only a recommended
    /// maximum is published, record it under Max Working Well Volume and leave this field unset.
    ///
    /// Not the working volume, which is the smaller amount recommended for use.
    #[serde(default)]
    pub max_well_volume_ul: Option<f64>,
    /// The smallest volume the manufacturer recommends for use in one well or reservoir cavity.
    ///
    /// Measured: Use the published lower working limit per well. Leave unset if the manufacturer
    /// gives only the maximum working volume or the full capacity.
    #[serde(default)]
    pub min_working_well_volume_ul: Option<f64>,
    /// The largest volume the manufacturer recommends for use in one well or reservoir cavity.
    ///
    /// Measured: Use the published upper working limit per well. Leave unset if the manufacturer
    /// gives only the minimum working volume or the full capacity.
    #[serde(default)]
    pub max_working_well_volume_ul: Option<f64>,
    /// Outline of a well opening viewed from above, independent of the shape of the floor.
    #[serde(default)]
    pub well_opening_shape: Option<String>,
    /// Inside size of the well opening along X. The diameter of a circular well; the
    /// corner-to-corner distance of a diamond well.
    ///
    /// Measured: Horizontally along X between the inside walls of the well, at the well opening.
    ///
    /// Not the size at the bottom of the well, which is smaller when the walls taper.
    #[serde(default)]
    pub well_length_mm: Option<f64>,
    /// Inside size of the well opening along Y. The same as Well Length on circular, square and
    /// diamond wells.
    ///
    /// Measured: Horizontally along Y between the inside walls of the well, at the well opening.
    ///
    /// Not the size at the bottom of the well, which is smaller when the walls taper.
    #[serde(default)]
    pub well_width_mm: Option<f64>,
    /// Inside radius of a rounded corner on a square, rectangular or diamond-shaped opening. Zero
    /// for a sharp corner.
    ///
    /// Measured: In the horizontal plane of the opening, from the center of the corner arc to the
    /// inside wall. Leave unset for a circular opening.
    ///
    /// Not the radius where the wall meets the floor.
    #[serde(default)]
    pub well_opening_corner_radius_mm: Option<f64>,
    /// Full inside depth of the well, down to its deepest point.
    ///
    /// Measured: Vertically from the well opening down to the lowest point inside the well. Where
    /// wells have chimneys, the opening is the rim of the chimney.
    ///
    /// Not the height of the plate minus the gap underneath, which also includes Well Bottom
    /// Thickness.
    ///
    /// Standard: ANSI/SLAS 6-2012, section 3.9 (well depth).
    #[serde(default)]
    pub well_depth_mm: Option<f64>,
    /// Inside profile of a single well or cavity. Use patterned for a reservoir floor with an array
    /// of features. Specify the shape, counts and spacing within each cavity in the Reservoir Floor
    /// fields.
    #[serde(default)]
    pub well_bottom_shape: Option<String>,
    /// Inside size of the well along X at the level where the shaped bottom begins. On a flat well,
    /// the size of the flat floor.
    ///
    /// Measured: Horizontally along X between the inside walls, at Well Bottom Transition Depth.
    /// Measured to the sharp corner, ignoring any small fillet.
    ///
    /// Not the size of the opening, which is Well Length.
    ///
    /// Standard: ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).
    #[serde(default)]
    pub well_bottom_edge_length_mm: Option<f64>,
    /// Inside size of the well along Y at the level where the shaped bottom begins. On a flat well,
    /// the size of the flat floor.
    ///
    /// Measured: Horizontally along Y between the inside walls, at Well Bottom Transition Depth.
    /// Measured to the sharp corner, ignoring any small fillet.
    ///
    /// Not the size of the opening, which is Well Width.
    ///
    /// Standard: ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).
    #[serde(default)]
    pub well_bottom_edge_width_mm: Option<f64>,
    /// Depth at which the straight part of the well ends and the shaped bottom begins. For a flat
    /// well without a fillet, use the full well depth.
    ///
    /// Measured: Vertically from the well opening down to the start of the bottom profile. On a
    /// C-bottom well, use the point where the wall becomes tangent to the fillet.
    ///
    /// Not the height of the shaped bottom itself (that is Well Depth minus this value), and not
    /// the gap under the plate.
    #[serde(default)]
    pub well_bottom_transition_depth_mm: Option<f64>,
    /// Inside radius of the curved transition from the side wall to a flat floor, as on a C-bottom
    /// well.
    ///
    /// Measured: In a vertical section perpendicular to the wall, from the center of the fillet arc
    /// to its inside surface. Zero for a sharp junction.
    ///
    /// Not the radius of a fully rounded U-bottom or the corner radius seen from above.
    #[serde(default)]
    pub well_bottom_fillet_radius_mm: Option<f64>,
    /// Thickness of the material forming the bottom of the well. Given in micrometers, not
    /// millimeters: 0.19 mm is 190.
    ///
    /// Measured: Vertically through the bottom, from the inside surface at the lowest point of the
    /// well to the outside surface below it. The average over the plate where the source gives one.
    ///
    /// Not the clearance between the resting plane and the outside of the well bottom.
    ///
    /// Standard: ANSI/SLAS 6-2012, section 3.10 (bottom thickness).
    #[serde(default)]
    pub well_bottom_thickness_um: Option<f64>,
    /// Thickness of the side wall of a well. Matters where each well has a wall of its own under
    /// the deck, as the tubes of a PCR plate do.
    ///
    /// Measured: Horizontally through the side wall of one well, from its inside face to its
    /// outside face, just below the top deck. Away from any rib joining it to its neighbors.
    ///
    /// Not Well Chimney Thickness, which is the collar above the deck, and not Well Bottom
    /// Thickness, which is measured through the floor.
    #[serde(default)]
    pub well_wall_thickness_mm: Option<f64>,
    /// Nominal height of the inside floor of a flat-bottom well above the resting plane.
    ///
    /// Measured: Vertically up from the resting plane to the inside floor at the well center. Use a
    /// published nominal value for the plate.
    ///
    /// Not the clearance to the outside of the well bottom, which excludes the bottom material.
    ///
    /// Standard: ANSI/SLAS 6-2012, section 3.6 (well bottom elevation).
    #[serde(default)]
    pub well_bottom_elevation_mm: Option<f64>,
    /// Maximum permitted difference in well bottom elevation across one flat-bottom plate.
    ///
    /// Measured: Subtract the lowest elevation at any well center from the highest one on the same
    /// plate, both measured from the resting plane. Record the published upper limit.
    ///
    /// Not the variation within one well or the tolerance on nominal elevation.
    ///
    /// Standard: ANSI/SLAS 6-2012, section 3.7 (well bottom elevation variation).
    #[serde(default)]
    pub well_bottom_elevation_variation_mm: Option<f64>,
    /// Shape of a repeating feature inside a reservoir cavity. Use Floor Rows and Floor Columns to
    /// specify the layout within each cavity.
    #[serde(default)]
    pub floor_feature_shape: Option<String>,
    /// Number of rows of floor features in each cavity. Count features within a single cavity even
    /// when the reservoir contains several cavities.
    #[serde(default, deserialize_with = "whole_number")]
    pub floor_rows: Option<u32>,
    /// Number of columns of floor features in each cavity. Count features within a single cavity
    /// even when the reservoir contains several cavities.
    #[serde(default, deserialize_with = "whole_number")]
    pub floor_columns: Option<u32>,
    /// Distance along X from the left inside edge of the cavity opening to the center of the first
    /// floor feature.
    ///
    /// Measured: In top view, measure along X from the left bound of the opening to the feature in
    /// the back row and leftmost column of this cavity.
    ///
    /// Not a distance from the outside of the plate.
    #[serde(default)]
    pub floor_first_center_x_mm: Option<f64>,
    /// Distance along Y from the back inside edge of the cavity opening to the center of the first
    /// floor feature.
    ///
    /// Measured: In top view, measure along Y from the back bound of the opening to the feature in
    /// the back row and leftmost column of this cavity.
    ///
    /// Not a distance from the outside of the plate.
    #[serde(default)]
    pub floor_first_center_y_mm: Option<f64>,
    /// Spacing along Y between adjacent rows of floor features in a single reservoir cavity.
    ///
    /// Measured: Measure center to center along Y between features in the same column of the
    /// pattern. Zero for a single row of features.
    ///
    /// Not the spacing between rows of separate cavities.
    #[serde(default)]
    pub floor_row_pitch_mm: Option<f64>,
    /// Spacing along X between adjacent columns of floor features in a single reservoir cavity.
    ///
    /// Measured: Measure center to center along X between features in the same row of the pattern.
    /// Zero for a single column of features.
    ///
    /// Not the spacing between columns of separate cavities.
    #[serde(default)]
    pub floor_column_pitch_mm: Option<f64>,
    /// Material of the plate body, such as polystyrene or polypropylene. Use the well bottom fields
    /// for a bottom made of something else.
    #[serde(default)]
    pub plate_material: String,
    /// Color of the plate body, such as clear, black, white or natural.
    #[serde(default)]
    pub plate_color: String,
    /// Material of the well bottoms, such as glass, film or the same plastic as the body.
    #[serde(default)]
    pub well_bottom_material: String,
    /// Color of the well bottoms. "clear" on a black or white plate means it can be read from
    /// below.
    #[serde(default)]
    pub well_bottom_color: String,
    /// Whether the manufacturer supplies a lid with this item. A compatible lid may be sold
    /// separately even when this item ships without one.
    #[serde(default)]
    pub lid_included: Option<bool>,
    /// Names of the lid definitions verified to fit this item. An empty list means compatibility is
    /// unknown. List order has no significance.
    #[serde(default)]
    pub compatible_lid_names: Vec<String>,
    /// Name of the lid used for all measurements of the covered item. Include this name in
    /// compatible_lid_names. Leave it empty if the lid is unknown. Never infer the reference from
    /// list order.
    #[serde(default)]
    pub reference_lid_name: String,
    /// Vertical pitch between identical plates stacked without lids. A stack of n plates has the
    /// height of one plate plus (n - 1) times this pitch.
    ///
    /// Measured: Vertically from the resting plane of one plate to the resting plane of an
    /// identical plate stacked directly on it. No lids.
    ///
    /// Not the overall height of one plate, and not the height of a whole stack.
    #[serde(default)]
    pub stack_pitch_mm: Option<f64>,
    /// Vertical pitch between identical plates, each covered by the lid named in
    /// reference_lid_name. A stack of n lidded plates has the height of one lidded plate plus (n -
    /// 1) times this pitch.
    ///
    /// Measured: Vertically from the resting plane of one lidded plate to the resting plane of an
    /// identical lidded plate stacked directly on it.
    ///
    /// Not the overall height of one lidded plate, which is Lidded Height.
    #[serde(default)]
    pub lidded_stack_pitch_mm: Option<f64>,
    /// Vertical distance needed to lift the lid named in reference_lid_name clear of the plate
    /// before moving sideways. Leave unset for a lid that stays attached.
    ///
    /// Measured: Vertically from the lid's seated position to its position when sideways movement
    /// may begin.
    ///
    /// Not the thickness or height of the lid.
    #[serde(default)]
    pub lid_lift_height_mm: Option<f64>,
    /// Height at which a robot should grip the item: how far the vertical center of the gripper
    /// pads sits above the surface the item rests on.
    ///
    /// Measured: Vertically from the resting plane up to the vertical center of the gripper pads,
    /// with the item standing on that plane.
    ///
    /// Not measured to the bottom edge of the gripper pads, and not a sideways shift.
    #[serde(default)]
    pub default_grip_offset_mm: Option<f64>,
    /// Height of the gripper pad centers above the plate's resting plane while gripping the seated
    /// lid named in reference_lid_name.
    ///
    /// Measured: Vertically from the plate's resting plane up to the vertical center of the gripper
    /// pads, with the lid seated on the plate.
    ///
    /// Not the grip height of the loose lid. That measurement is default_grip_offset_mm on the lid.
    #[serde(default)]
    pub default_lid_grip_offset_mm: Option<f64>,
    /// Whether the back left corner of the body, the one next to well A1, is cut off at an angle.
    ///
    /// Standard: ANSI/SLAS 3-2004 (chamfers).
    #[serde(default)]
    pub nw_corner_notch: Option<bool>,
    /// Whether the back right corner of the body, next to the last column of row A, is cut off at
    /// an angle.
    ///
    /// Standard: ANSI/SLAS 3-2004 (chamfers).
    #[serde(default)]
    pub ne_corner_notch: Option<bool>,
    /// Whether the front left corner of the body, next to column 1 of the last row, is cut off at
    /// an angle.
    ///
    /// Standard: ANSI/SLAS 3-2004 (chamfers).
    #[serde(default)]
    pub sw_corner_notch: Option<bool>,
    /// Whether the front right corner of the body, next to the last well, is cut off at an angle.
    ///
    /// Standard: ANSI/SLAS 3-2004 (chamfers).
    #[serde(default)]
    pub se_corner_notch: Option<bool>,
    /// How far down the corner notches reach. A notch that stops at the flange has a depth of
    /// Height minus Flange Height.
    ///
    /// Measured: Vertically from the highest point of the plate down to the lower end of the notch.
    ///
    /// Not how far the notch cuts in from the corner when seen from above.
    #[serde(default)]
    pub notch_depth_mm: Option<f64>,
    /// Height of the raised collar around each well. The well opening is at the top of the collar.
    /// 0 on a plate without them.
    ///
    /// Measured: Vertically from the top deck, the flat surface between the wells, up to the rim of
    /// the collar.
    ///
    /// Not the height of the perimeter wall around the whole plate.
    #[serde(default)]
    pub well_chimney_height_mm: Option<f64>,
    /// Wall thickness of the raised collar around each well.
    ///
    /// Measured: Horizontally from the inside face of the collar to its outside face.
    #[serde(default)]
    pub well_chimney_thickness_mm: Option<f64>,
    /// Height of the raised wall around the outer edge of the plate's top. The top deck sits this
    /// far below the top of the wall. 0 on a plate without one.
    ///
    /// Measured: Vertically from the top deck, the flat surface between the wells, up to the top of
    /// the perimeter wall.
    ///
    /// Not the collar around each well, which is Well Chimney Height.
    #[serde(default)]
    pub perimeter_wall_height_mm: Option<f64>,
    /// Thickness of the raised wall around the outer edge of the plate's top.
    ///
    /// Measured: Horizontally from the inside face of the wall to its outside face.
    #[serde(default)]
    pub perimeter_wall_thickness_mm: Option<f64>,
    /// Surface treatment or coating inside the wells, such as "tissue culture treated" or "low
    /// binding". "not treated" means the source says so.
    #[serde(default)]
    pub treatment: Option<String>,
    /// Whether the item is sold sterile. False means it is sold non-sterile, even if it can be
    /// sterilized later.
    #[serde(default)]
    pub sterile: Option<bool>,
    /// Whether the manufacturer itself has confirmed the values in this definition. False means the
    /// values were transcribed or measured by someone else; it does not mean they are wrong.
    ///
    /// Not a statement about the product's own quality certificates.
    #[serde(default)]
    pub manufacturer_certified: bool,
    /// Revision assigned to this catalog definition independently of the schema package version.
    /// Preserve the original revision text.
    #[serde(default)]
    pub definition_revision: Option<String>,
    /// Web address of the manufacturer's data sheet, drawing or product page that the values came
    /// from.
    #[serde(default)]
    pub data_sheet_url: Option<String>,
    /// Revision or issue date printed on the source drawing or data sheet. Keep the original text,
    /// including any leading zeros.
    #[serde(default)]
    pub source_revision: Option<String>,
    /// Web address of a 3D model of the labware, such as a STEP or GLB file.
    #[serde(default)]
    pub model_url: Option<String>,
    /// Fields the schema does not know. They are kept, and written back out.
    #[serde(flatten)]
    pub extra: BTreeMap<String, Value>,
}
}

impl PlateDefinition {
    /// A definition with a name and nothing else known.
    pub fn new(name: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            description: String::new(),
            manufacturer: String::new(),
            product_name: String::new(),
            part_number: String::new(),
            labware_format: String::new(),
            length_mm: None,
            width_mm: None,
            height_mm: None,
            empty_mass_g: None,
            flange_height_mm: None,
            flange_center_projection_length_mm: None,
            flange_center_projection_height_mm: None,
            lidded_height_mm: None,
            well_bottom_clearance_mm: None,
            skirt_type: "skirted".to_owned(),
            semi_skirt_drop_mm: None,
            top_of_flange_length_mm: None,
            top_of_flange_width_mm: None,
            skirt_above_flange_length_mm: None,
            skirt_above_flange_width_mm: None,
            top_of_plate_length_mm: None,
            top_of_plate_width_mm: None,
            deck_thickness_mm: None,
            rows: None,
            columns: None,
            a1_center_x_mm: None,
            a1_center_y_mm: None,
            row_pitch_mm: None,
            column_pitch_mm: None,
            max_well_volume_ul: None,
            min_working_well_volume_ul: None,
            max_working_well_volume_ul: None,
            well_opening_shape: None,
            well_length_mm: None,
            well_width_mm: None,
            well_opening_corner_radius_mm: None,
            well_depth_mm: None,
            well_bottom_shape: None,
            well_bottom_edge_length_mm: None,
            well_bottom_edge_width_mm: None,
            well_bottom_transition_depth_mm: None,
            well_bottom_fillet_radius_mm: None,
            well_bottom_thickness_um: None,
            well_wall_thickness_mm: None,
            well_bottom_elevation_mm: None,
            well_bottom_elevation_variation_mm: None,
            floor_feature_shape: None,
            floor_rows: None,
            floor_columns: None,
            floor_first_center_x_mm: None,
            floor_first_center_y_mm: None,
            floor_row_pitch_mm: None,
            floor_column_pitch_mm: None,
            plate_material: String::new(),
            plate_color: String::new(),
            well_bottom_material: String::new(),
            well_bottom_color: String::new(),
            lid_included: None,
            compatible_lid_names: Vec::new(),
            reference_lid_name: String::new(),
            stack_pitch_mm: None,
            lidded_stack_pitch_mm: None,
            lid_lift_height_mm: None,
            default_grip_offset_mm: None,
            default_lid_grip_offset_mm: None,
            nw_corner_notch: None,
            ne_corner_notch: None,
            sw_corner_notch: None,
            se_corner_notch: None,
            notch_depth_mm: None,
            well_chimney_height_mm: None,
            well_chimney_thickness_mm: None,
            perimeter_wall_height_mm: None,
            perimeter_wall_thickness_mm: None,
            treatment: None,
            sterile: None,
            manufacturer_certified: false,
            definition_revision: None,
            data_sheet_url: None,
            source_revision: None,
            model_url: None,
            extra: BTreeMap::new(),
        }
    }

    /// Check reference names after editing. Deserialization runs this check automatically.
    pub fn validate_references(&self) -> Result<(), &'static str> {
        if !self.reference_lid_name.is_empty() && !self.compatible_lid_names.contains(&self.reference_lid_name) {
            return Err("reference_lid_name must be listed in compatible_lid_names");
        }
        Ok(())
    }
}

fn default_plate_skirt_type() -> String {
    "skirted".to_owned()
}

/// A single tube, with or without a cap.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct TubeDefinition {
    /// Unique identifier of the definition, usually the manufacturer and part number in lowercase,
    /// such as corning_3342. Other records refer to the labware by this name.
    pub name: String,
    /// Free text about the labware: what it is for, which part numbers it covers, and where its
    /// numbers came from.
    #[serde(default)]
    pub description: String,
    /// Company that makes the labware, not the distributor that sells it. Empty if unknown.
    #[serde(default)]
    pub manufacturer: String,
    /// The manufacturer's own name for the product, as printed on its catalog page or data sheet.
    #[serde(default)]
    pub product_name: String,
    /// The manufacturer's catalog or order number (SKU) for exactly this item. Variants with
    /// different geometry get their own definition.
    #[serde(default)]
    pub part_number: String,
    /// Short name for the size class of the tube, such as "96 Format" for tubes that fit a
    /// 96-position rack or "1.5 mL Microcentrifuge".
    #[serde(default)]
    pub labware_format: String,
    /// Height of the tube body without its cap, including any skirt it stands on.
    ///
    /// Measured: Along the tube's axis from its lowest outside point to its rim. Cap removed.
    ///
    /// Not the inside depth of the tube.
    #[serde(default)]
    pub height_mm: Option<f64>,
    /// Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers.
    /// Weigh a lid on its own, a rack without tubes and a tip box without tips.
    ///
    /// Measured: Use the published mass of the bare item. Leave unset if only a shipping weight,
    /// pack weight or loaded assembly mass is available.
    #[serde(default)]
    pub empty_mass_g: Option<f64>,
    /// Height of the tube with its cap fully closed.
    ///
    /// Measured: Along the tube's axis from its lowest outside point to the highest point of the
    /// cap.
    #[serde(default)]
    pub height_with_cap_mm: Option<f64>,
    /// Largest outside diameter of the tube body without its cap. On a tube with a collar around
    /// its mouth, the body below the collar.
    ///
    /// Measured: Across the outside of the tube at its widest point, ignoring the cap, any hinge
    /// and any collar around the mouth.
    ///
    /// Not the size of the rack hole it fits, and not the collar, which is Collar Outer Diameter.
    #[serde(default)]
    pub outer_diameter_mm: Option<f64>,
    /// Largest outside diameter of the closed tube: the wider of the body and the cap. This is the
    /// clearance the tube needs beside its neighbors.
    ///
    /// Measured: Across the outside at the widest point of the tube or its cap, with the cap closed
    /// and ignoring any hinge.
    ///
    /// Not the diameter of the cap alone, which is Cap Outer Diameter.
    #[serde(default)]
    pub outer_diameter_with_cap_mm: Option<f64>,
    /// Inside diameter of the tube at its opening. Also called the bore.
    ///
    /// Measured: Across the inside of the tube at the rim. Cap removed.
    #[serde(default)]
    pub inner_diameter_mm: Option<f64>,
    /// Interior depth of the tube, including any tapered or rounded bottom.
    ///
    /// Measured: Along the tube axis from the rim down to the deepest point inside the empty tube
    /// with its cap removed.
    ///
    /// Not the outside height, which includes the bottom material and any supporting skirt.
    #[serde(default)]
    pub inner_depth_mm: Option<f64>,
    /// Depth at which the straight wall of the tube ends and the tapered or rounded bottom begins.
    /// Equal to Inner Depth on a flat-bottom tube.
    ///
    /// Measured: Along the tube axis from the rim down to the level where the inside wall starts to
    /// narrow toward the bottom. Cap removed.
    ///
    /// Not the height of the shaped bottom, which is Inner Depth minus this.
    #[serde(default)]
    pub bottom_transition_depth_mm: Option<f64>,
    /// Inside diameter at the lower end of a conical bottom: the small flat or rounded tip that the
    /// taper runs down to. 0 when the cone ends in a point.
    ///
    /// Measured: Across the inside of the tube at the level where the taper ends and the tip
    /// begins.
    ///
    /// Not the bore at the rim, which is Inner Diameter.
    #[serde(default)]
    pub bottom_inner_diameter_mm: Option<f64>,
    /// Height of the skirt at the base of the tube, the ring that lets a round or conical tube
    /// stand by itself. 0 on a tube without one.
    ///
    /// Measured: Along the tube's axis from the lowest edge of the skirt to its top, where it meets
    /// the tube wall.
    #[serde(default)]
    pub skirt_height_mm: Option<f64>,
    /// Shape of the inside bottom of the tube. A tube with a skirt can be conical inside and still
    /// stand flat.
    #[serde(default)]
    pub bottom_shape: Option<String>,
    /// Height of the collar, the thicker band around the mouth of the tube that a rack or rotor can
    /// hold it by. 0 on a tube without one.
    ///
    /// Measured: Along the tube's axis from the underside of the collar, where it meets the tube
    /// wall, to the rim.
    #[serde(default)]
    pub collar_height_mm: Option<f64>,
    /// Outside diameter of the collar around the mouth of the tube.
    ///
    /// Measured: Across the outside of the collar at its widest point, ignoring the cap and any
    /// hinge.
    ///
    /// Not Outer Diameter, which is the body below the collar.
    #[serde(default)]
    pub collar_outer_diameter_mm: Option<f64>,
    /// Total volume the tube holds when filled to the brim.
    ///
    /// Measured: Liquid level with the rim, cap removed.
    ///
    /// Not the working volume, and not the size in the product name if that is a rounded figure.
    #[serde(default)]
    pub max_volume_ul: Option<f64>,
    /// Largest volume recommended for use, leaving room for the cap, for mixing or for the liquid
    /// to expand when frozen.
    ///
    /// Measured: As published by the manufacturer. Leave unset rather than copying Max Volume.
    ///
    /// Not the full capacity, which is Max Volume.
    #[serde(default)]
    pub working_volume_ul: Option<f64>,
    /// Volume left in the tube that a pipette cannot recover.
    ///
    /// Measured: As published by the manufacturer. Depends on the tip and the pipetting method.
    #[serde(default)]
    pub dead_volume_ul: Option<f64>,
    /// Which side of the tube the screw thread is on. The cap screws over an external thread and
    /// into an internal one.
    #[serde(default)]
    pub thread_type: String,
    /// Whether the tube comes with a cap, attached or separate.
    #[serde(default)]
    pub has_cap: Option<bool>,
    /// How the cap closes the tube.
    #[serde(default)]
    pub cap_type: String,
    /// Whether the cap is joined to the tube by a hinge, so that it stays on the tube when open.
    #[serde(default)]
    pub has_cap_hinge: Option<bool>,
    /// Projection of the fully closed cap above the tube rim. Add this distance to the uncapped
    /// height to obtain the height with cap.
    ///
    /// Measured: Along the tube's axis from the rim of the tube to the highest point of the closed
    /// cap.
    ///
    /// Not the full height of the cap by itself, part of which sits over or inside the tube.
    #[serde(default)]
    pub cap_projection_above_rim_mm: Option<f64>,
    /// Outside diameter of the cap by itself.
    ///
    /// Measured: Across the outside of the cap at its widest point, ignoring any hinge or tab.
    ///
    /// Not the widest point of the capped tube, which is Outer Diameter With Cap.
    #[serde(default)]
    pub cap_outer_diameter_mm: Option<f64>,
    /// Largest width of the closed tube across its cap and hinge. This is the clearance a hinged
    /// tube needs in the direction of its hinge.
    ///
    /// Measured: Across the closed tube through its axis and the middle of the hinge, from the
    /// outermost point of the hinge to the outermost point on the opposite side, including any tab
    /// for opening the cap.
    ///
    /// Not Outer Diameter With Cap, which ignores the hinge.
    #[serde(default)]
    pub width_with_hinge_mm: Option<f64>,
    /// Color of the cap as sold, such as blue or natural. "assorted" when one part number comes in
    /// several colors.
    #[serde(default)]
    pub cap_color: String,
    /// Whether the tube carries a 2D code such as Data Matrix, usually on its base.
    #[serde(default)]
    pub has_2d_barcode: Option<bool>,
    /// Whether the tube carries a linear barcode, usually on its side.
    #[serde(default)]
    pub has_1d_barcode: Option<bool>,
    /// Whether the tube carries a printed number or text that a person can read.
    #[serde(default)]
    pub has_human_readable_number: Option<bool>,
    /// Material of the tube body, such as polypropylene. Excludes the cap.
    #[serde(default)]
    pub material: String,
    /// Color of the tube body. Excludes the cap.
    #[serde(default)]
    pub color: String,
    /// Lowest temperature the tube is rated for.
    ///
    /// Measured: As published by the manufacturer, in degrees Celsius, with the cap closed.
    #[serde(default)]
    pub minimum_temperature_c: Option<f64>,
    /// Highest temperature the tube is rated for.
    ///
    /// Measured: As published by the manufacturer, in degrees Celsius.
    #[serde(default)]
    pub maximum_temperature_c: Option<f64>,
    /// Whether the item is sold sterile. False means it is sold non-sterile, even if it can be
    /// sterilized later.
    #[serde(default)]
    pub sterile: Option<bool>,
    /// Whether the manufacturer certifies the tube free of enzymes that break down DNA (DNase) and
    /// RNA (RNase).
    #[serde(default)]
    pub dnase_rnase_free: Option<bool>,
    /// Whether the manufacturer certifies the tube free of substances that inhibit PCR.
    #[serde(default)]
    pub pcr_inhibitor_free: Option<bool>,
    /// Revision assigned to this catalog definition independently of the schema package version.
    /// Preserve the original revision text.
    #[serde(default)]
    pub definition_revision: Option<String>,
    /// Revision or issue date printed on the source drawing or data sheet. Keep the original text,
    /// including any leading zeros.
    #[serde(default)]
    pub source_revision: Option<String>,
    /// Whether the manufacturer itself has confirmed the values in this definition. False means the
    /// values were transcribed or measured by someone else; it does not mean they are wrong.
    ///
    /// Not a statement about the product's own quality certificates.
    #[serde(default)]
    pub manufacturer_certified: bool,
    /// Web address of the manufacturer's data sheet, drawing or product page that the values came
    /// from.
    #[serde(default)]
    pub data_sheet_url: Option<String>,
    /// Web address of a 3D model of the labware, such as a STEP or GLB file.
    #[serde(default)]
    pub model_url: Option<String>,
    /// Fields the schema does not know. They are kept, and written back out.
    #[serde(flatten)]
    pub extra: BTreeMap<String, Value>,
}

impl TubeDefinition {
    /// A definition with a name and nothing else known.
    pub fn new(name: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            description: String::new(),
            manufacturer: String::new(),
            product_name: String::new(),
            part_number: String::new(),
            labware_format: String::new(),
            height_mm: None,
            empty_mass_g: None,
            height_with_cap_mm: None,
            outer_diameter_mm: None,
            outer_diameter_with_cap_mm: None,
            inner_diameter_mm: None,
            inner_depth_mm: None,
            bottom_transition_depth_mm: None,
            bottom_inner_diameter_mm: None,
            skirt_height_mm: None,
            bottom_shape: None,
            collar_height_mm: None,
            collar_outer_diameter_mm: None,
            max_volume_ul: None,
            working_volume_ul: None,
            dead_volume_ul: None,
            thread_type: String::new(),
            has_cap: None,
            cap_type: String::new(),
            has_cap_hinge: None,
            cap_projection_above_rim_mm: None,
            cap_outer_diameter_mm: None,
            width_with_hinge_mm: None,
            cap_color: String::new(),
            has_2d_barcode: None,
            has_1d_barcode: None,
            has_human_readable_number: None,
            material: String::new(),
            color: String::new(),
            minimum_temperature_c: None,
            maximum_temperature_c: None,
            sterile: None,
            dnase_rnase_free: None,
            pcr_inhibitor_free: None,
            definition_revision: None,
            source_revision: None,
            manufacturer_certified: false,
            data_sheet_url: None,
            model_url: None,
            extra: BTreeMap::new(),
        }
    }
}

checked_definition! {
/// A rack that holds tubes in a grid. Describes the empty rack; the tubes have their own
/// definitions.
#[derive(Debug, Clone, PartialEq, Serialize)]
#[non_exhaustive]
pub struct TubeRackDefinition {
    /// Unique identifier of the definition, usually the manufacturer and part number in lowercase,
    /// such as corning_3342. Other records refer to the labware by this name.
    pub name: String,
    /// Free text about the labware: what it is for, which part numbers it covers, and where its
    /// numbers came from.
    #[serde(default)]
    pub description: String,
    /// Company that makes the labware, not the distributor that sells it. Empty if unknown.
    #[serde(default)]
    pub manufacturer: String,
    /// The manufacturer's own name for the product, as printed on its catalog page or data sheet.
    #[serde(default)]
    pub product_name: String,
    /// The manufacturer's catalog or order number (SKU) for exactly this item. Variants with
    /// different geometry get their own definition.
    #[serde(default)]
    pub part_number: String,
    /// Short name for the kind of rack, normally the number of tube positions, such as "96 Format"
    /// or "24 Tube Rack".
    #[serde(default)]
    pub labware_format: String,
    /// Outside length of the base footprint, along the direction in which column numbers increase
    /// (X). 127.76 mm on standard-footprint labware.
    ///
    /// Measured: Horizontally between the left and right outside edges of the base, at the resting
    /// plane. No lid.
    ///
    /// Not the length of the narrower body above the flange.
    ///
    /// Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
    #[serde(default)]
    pub length_mm: Option<f64>,
    /// Outside width of the base footprint, along the direction in which row letters advance (Y).
    /// 85.48 mm on standard-footprint labware.
    ///
    /// Measured: Horizontally between the back (row A side) and front outside edges of the base, at
    /// the resting plane. No lid.
    ///
    /// Not the width of the narrower body above the flange.
    ///
    /// Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
    #[serde(default)]
    pub width_mm: Option<f64>,
    /// Height of the rack body by itself, without tubes or a lid.
    ///
    /// Measured: Vertically from the resting plane up to the highest point of the rack. No lid and
    /// no tubes.
    ///
    /// Not the height with tubes in place, which is Height plus Tube Protrusion.
    #[serde(default)]
    pub height_mm: Option<f64>,
    /// Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers.
    /// Weigh a lid on its own, a rack without tubes and a tip box without tips.
    ///
    /// Measured: Use the published mass of the bare item. Leave unset if only a shipping weight,
    /// pack weight or loaded assembly mass is available.
    #[serde(default)]
    pub empty_mass_g: Option<f64>,
    /// Height of the flange, the wider rim around the base of the rack.
    ///
    /// Measured: Vertically from the resting plane up to the top edge of the flange, where the
    /// outside wall steps inward.
    ///
    /// Standard: ANSI/SLAS 3-2004 (flange height).
    #[serde(default)]
    pub flange_height_mm: Option<f64>,
    /// Height each extra rack adds to a stack of racks without lids. A stack of n racks is Height +
    /// (n - 1) x Stack Pitch.
    ///
    /// Measured: Vertically from the resting plane of one rack to the resting plane of an identical
    /// rack stacked directly on it. No lids or tubes.
    ///
    /// Not the overall height of one rack, and not the height of a whole stack.
    #[serde(default)]
    pub stack_pitch_mm: Option<f64>,
    /// Overall height of the rack with the lid named in reference_lid_name fully seated.
    ///
    /// Measured: Vertically from the resting plane up to the highest point of the lid, with the lid
    /// closed on the rack.
    ///
    /// Not the height of the lid by itself.
    #[serde(default)]
    pub lidded_height_mm: Option<f64>,
    /// Number of rows of tube positions. Rows are lettered from the back (A, B, C, ...) and run
    /// left to right.
    #[serde(default, deserialize_with = "whole_number")]
    pub rows: Option<u32>,
    /// Number of columns of tube positions. Columns are numbered from the left (1, 2, 3, ...) and
    /// run back to front.
    #[serde(default, deserialize_with = "whole_number")]
    pub columns: Option<u32>,
    /// How far the center of tube position A1 is from the left edge of the footprint. A1 is at the
    /// back left when viewed from above.
    ///
    /// Measured: Horizontally along X from the left outside edge of the footprint to the center of
    /// tube position A1.
    ///
    /// Not measured from the edge of the narrower body above the flange, and not from the center of
    /// the labware.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well column position).
    #[serde(default)]
    pub a1_center_x_mm: Option<f64>,
    /// How far the center of tube position A1 is from the back edge of the footprint, the edge
    /// nearest row A.
    ///
    /// Measured: Horizontally along Y from the back outside edge of the footprint to the center of
    /// tube position A1.
    ///
    /// Not measured from the front edge, as software with its origin at the front left would do.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well row position).
    #[serde(default)]
    pub a1_center_y_mm: Option<f64>,
    /// Spacing between neighboring rows, such as A and B.
    ///
    /// Measured: Horizontally along Y from the center of a tube position in one row to the center
    /// of the tube position in the same column of the next row. 0 when there is only one row.
    ///
    /// Not the gap between the walls of two tube positions, and not the spacing within a row, which
    /// is Column Pitch.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well row position).
    #[serde(default)]
    pub row_pitch_mm: Option<f64>,
    /// Spacing between neighboring columns, such as 1 and 2.
    ///
    /// Measured: Horizontally along X from the center of a tube position in one column to the
    /// center of the tube position in the same row of the next column. 0 when there is only one
    /// column.
    ///
    /// Not the gap between the walls of two tube positions, and not the spacing within a column,
    /// which is Row Pitch.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well column position).
    #[serde(default)]
    pub column_pitch_mm: Option<f64>,
    /// Outline of a tube position at its opening, viewed from above.
    #[serde(default)]
    pub hole_shape: Option<String>,
    /// Inside span of a tube position along X. For circular and square holes, record only this
    /// span. Use the diameter for a circle and the distance between opposite walls for a square.
    ///
    /// Measured: Horizontally along X between the left and right inside faces of the empty rack
    /// opening.
    #[serde(default)]
    pub hole_opening_length_mm: Option<f64>,
    /// Inside span of a rectangular tube position along Y. For circular and square holes, leave
    /// this unset and use Hole Opening Length for both axes.
    ///
    /// Measured: Horizontally along Y between the back and front inside faces of the empty rack
    /// opening.
    #[serde(default)]
    pub hole_opening_width_mm: Option<f64>,
    /// How deep a tube can sit in the rack.
    ///
    /// Measured: Vertically from the opening of the hole down to the surface that supports the
    /// tube.
    ///
    /// Not the overall height of the rack.
    #[serde(default)]
    pub hole_depth_mm: Option<f64>,
    /// How far a seated tube stands above the rack, for the tube named in reference_tube_name.
    ///
    /// Measured: Vertically from the top of the rack up to the highest point of the closed cap,
    /// with the tube fully seated. No lid.
    ///
    /// Not the whole height of the tube, part of which sits inside the rack.
    #[serde(default)]
    pub tube_protrusion_mm: Option<f64>,
    /// Height of the open rim for the specific tube identified by reference_tube_name. Leave unset
    /// if the tube is ambiguous.
    ///
    /// Measured: Vertically from the rack resting plane up to the rim of the fully seated tube with
    /// the cap and rack lid removed.
    #[serde(default)]
    pub seated_rim_z_mm: Option<f64>,
    /// Height of the closed cap for the specific tube identified by reference_tube_name. Leave
    /// unset if the tube or cap is ambiguous.
    ///
    /// Measured: Vertically from the rack resting plane up to the highest point of the fully seated
    /// tube with its cap closed and the rack lid removed.
    ///
    /// Not Tube Protrusion, which starts at the top of the rack.
    #[serde(default)]
    pub seated_cap_top_z_mm: Option<f64>,
    /// Catalog name of the tube used to measure the seated heights and protrusion. Use a name from
    /// compatible_tube_names or leave this field empty if unknown.
    #[serde(default)]
    pub reference_tube_name: String,
    /// Names of the tube definitions verified to fit this rack. Use the name field of each
    /// definition. An empty list means compatibility is unknown.
    #[serde(default)]
    pub compatible_tube_names: Vec<String>,
    /// Material of the rack body, such as polypropylene or polycarbonate.
    #[serde(default)]
    pub rack_material: String,
    /// Color of the rack body as sold, such as clear, black or white. Excludes the lid.
    #[serde(default)]
    pub rack_color: String,
    /// The manufacturer's name for how the rack is built, such as Azenta's HighBase and LowBase.
    #[serde(default)]
    pub rack_style: String,
    /// Whether the tube positions are open underneath, so that codes on the tube bases can be read
    /// from below without lifting the tubes.
    #[serde(default)]
    pub has_open_bottom: Option<bool>,
    /// Whether the manufacturer supplies a lid with this item. A compatible lid may be sold
    /// separately even when this item ships without one.
    #[serde(default)]
    pub lid_included: Option<bool>,
    /// Names of the lid definitions verified to fit this item. An empty list means compatibility is
    /// unknown. List order has no significance.
    #[serde(default)]
    pub compatible_lid_names: Vec<String>,
    /// Name of the lid used for all measurements of the covered item. Include this name in
    /// compatible_lid_names. Leave it empty if the lid is unknown. Never infer the reference from
    /// list order.
    #[serde(default)]
    pub reference_lid_name: String,
    /// Whether a lock engages on this rack with the lid named in reference_lid_name. Record true
    /// for a confirmed lock, false for a confirmed nonlocking fit and null if unknown. Use this
    /// field for the pair even if the lid design is classified as locking.
    #[serde(default)]
    pub has_lidlock: Option<bool>,
    /// Whether the rack keeps tubes from turning during screw cap removal or replacement, for
    /// example with a TwistLock feature.
    #[serde(default)]
    pub prevents_tube_rotation: Option<bool>,
    /// Whether the rack holds tubes in place so that they do not lift or fall out when the rack is
    /// moved or turned over.
    #[serde(default)]
    pub has_tubelock: Option<bool>,
    /// Whether the rack itself, not its tubes, carries a 2D code such as Data Matrix.
    #[serde(default)]
    pub has_rack_2d_barcode: Option<bool>,
    /// Whether the rack itself, not its tubes, carries a linear barcode.
    #[serde(default)]
    pub has_rack_1d_barcode: Option<bool>,
    /// Height at which a robot should grip the item: how far the vertical center of the gripper
    /// pads sits above the surface the item rests on.
    ///
    /// Measured: Vertically from the resting plane up to the vertical center of the gripper pads,
    /// with the item standing on that plane.
    ///
    /// Not measured to the bottom edge of the gripper pads, and not a sideways shift.
    #[serde(default)]
    pub default_grip_offset_mm: Option<f64>,
    /// Revision assigned to this catalog definition independently of the schema package version.
    /// Preserve the original revision text.
    #[serde(default)]
    pub definition_revision: Option<String>,
    /// Revision or issue date printed on the source drawing or data sheet. Keep the original text,
    /// including any leading zeros.
    #[serde(default)]
    pub source_revision: Option<String>,
    /// Whether the manufacturer itself has confirmed the values in this definition. False means the
    /// values were transcribed or measured by someone else; it does not mean they are wrong.
    ///
    /// Not a statement about the product's own quality certificates.
    #[serde(default)]
    pub manufacturer_certified: bool,
    /// Web address of the manufacturer's data sheet, drawing or product page that the values came
    /// from.
    #[serde(default)]
    pub data_sheet_url: Option<String>,
    /// Web address of a 3D model of the labware, such as a STEP or GLB file.
    #[serde(default)]
    pub model_url: Option<String>,
    /// Fields the schema does not know. They are kept, and written back out.
    #[serde(flatten)]
    pub extra: BTreeMap<String, Value>,
}
}

impl TubeRackDefinition {
    /// A definition with a name and nothing else known.
    pub fn new(name: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            description: String::new(),
            manufacturer: String::new(),
            product_name: String::new(),
            part_number: String::new(),
            labware_format: String::new(),
            length_mm: None,
            width_mm: None,
            height_mm: None,
            empty_mass_g: None,
            flange_height_mm: None,
            stack_pitch_mm: None,
            lidded_height_mm: None,
            rows: None,
            columns: None,
            a1_center_x_mm: None,
            a1_center_y_mm: None,
            row_pitch_mm: None,
            column_pitch_mm: None,
            hole_shape: None,
            hole_opening_length_mm: None,
            hole_opening_width_mm: None,
            hole_depth_mm: None,
            tube_protrusion_mm: None,
            seated_rim_z_mm: None,
            seated_cap_top_z_mm: None,
            reference_tube_name: String::new(),
            compatible_tube_names: Vec::new(),
            rack_material: String::new(),
            rack_color: String::new(),
            rack_style: String::new(),
            has_open_bottom: None,
            lid_included: None,
            compatible_lid_names: Vec::new(),
            reference_lid_name: String::new(),
            has_lidlock: None,
            prevents_tube_rotation: None,
            has_tubelock: None,
            has_rack_2d_barcode: None,
            has_rack_1d_barcode: None,
            default_grip_offset_mm: None,
            definition_revision: None,
            source_revision: None,
            manufacturer_certified: false,
            data_sheet_url: None,
            model_url: None,
            extra: BTreeMap::new(),
        }
    }

    /// Check reference names after editing. Deserialization runs this check automatically.
    pub fn validate_references(&self) -> Result<(), &'static str> {
        if !self.reference_tube_name.is_empty() && !self.compatible_tube_names.contains(&self.reference_tube_name) {
            return Err("reference_tube_name must be listed in compatible_tube_names");
        }
        if !self.reference_lid_name.is_empty() && !self.compatible_lid_names.contains(&self.reference_lid_name) {
            return Err("reference_lid_name must be listed in compatible_lid_names");
        }
        Ok(())
    }
}

checked_definition! {
/// A box or stack of pipette tips. Describes the box with its tips; the tip has its own definition.
#[derive(Debug, Clone, PartialEq, Serialize)]
#[non_exhaustive]
pub struct PipetteTipBoxDefinition {
    /// Unique identifier of the definition, usually the manufacturer and part number in lowercase,
    /// such as corning_3342. Other records refer to the labware by this name.
    pub name: String,
    /// Free text about the labware: what it is for, which part numbers it covers, and where its
    /// numbers came from.
    #[serde(default)]
    pub description: String,
    /// Company that makes the labware, not the distributor that sells it. Empty if unknown.
    #[serde(default)]
    pub manufacturer: String,
    /// The manufacturer's own name for the product, as printed on its catalog page or data sheet.
    #[serde(default)]
    pub product_name: String,
    /// The manufacturer's catalog or order number (SKU) for exactly this item. Variants with
    /// different geometry get their own definition.
    #[serde(default)]
    pub part_number: String,
    /// Short name for the kind of box, normally the number of tips, such as "96 Tip Box".
    #[serde(default)]
    pub labware_format: String,
    /// How the tips are packed: each in its own hole, or nested inside one another in several
    /// layers.
    #[serde(default)]
    pub container_format: Option<String>,
    /// Number of layers of tips supplied together. A single deck of tips counts as one layer
    /// regardless of its row and column counts.
    #[serde(default, deserialize_with = "whole_number")]
    pub tip_layer_count: Option<u32>,
    /// Outside length of the base footprint, along the direction in which column numbers increase
    /// (X). 127.76 mm on standard-footprint labware.
    ///
    /// Measured: Horizontally between the left and right outside edges of the base, at the resting
    /// plane. No lid.
    ///
    /// Not the length of the narrower body above the flange.
    ///
    /// Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
    #[serde(default)]
    pub length_mm: Option<f64>,
    /// Outside width of the base footprint, along the direction in which row letters advance (Y).
    /// 85.48 mm on standard-footprint labware.
    ///
    /// Measured: Horizontally between the back (row A side) and front outside edges of the base, at
    /// the resting plane. No lid.
    ///
    /// Not the width of the narrower body above the flange.
    ///
    /// Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
    #[serde(default)]
    pub width_mm: Option<f64>,
    /// Height up to the top of the perforated deck that supports the tips. In a multilayer stack
    /// use the uppermost seated deck.
    ///
    /// Measured: Vertically from the resting plane up to the top of the deck. No lid.
    ///
    /// Not the overall height, which also includes the part of the tips above the deck.
    #[serde(default)]
    pub tip_deck_height_mm: Option<f64>,
    /// Overall height of the open box loaded with the tips named in reference_tip_name. Tip Deck
    /// Height + Tip Protrusion = Height.
    ///
    /// Measured: Vertically from the resting plane up to the top of the seated tips. No lid.
    ///
    /// Not the height of the box without tips, which is Tip Deck Height.
    #[serde(default)]
    pub height_mm: Option<f64>,
    /// Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers.
    /// Weigh a lid on its own, a rack without tubes and a tip box without tips.
    ///
    /// Measured: Use the published mass of the bare item. Leave unset if only a shipping weight,
    /// pack weight or loaded assembly mass is available.
    #[serde(default)]
    pub empty_mass_g: Option<f64>,
    /// Overall height of the tip box with the lid named in reference_lid_name fully seated.
    ///
    /// Measured: Vertically from the resting plane up to the highest point of the closed lid.
    ///
    /// Not the height of the lid by itself.
    #[serde(default)]
    pub lidded_height_mm: Option<f64>,
    /// Height of the flange, the wider rim around the base of the box.
    ///
    /// Measured: Vertically from the resting plane up to the top edge of the flange, where the
    /// outside wall steps inward.
    ///
    /// Standard: ANSI/SLAS 3-2004 (flange height).
    #[serde(default)]
    pub flange_height_mm: Option<f64>,
    /// Height each extra box adds to a stack of boxes without lids. Smaller than Height, because
    /// the tips reach up into the box above. A stack of n boxes is Height + (n - 1) x Stack Pitch.
    ///
    /// Measured: Vertically from the resting plane of one box to the resting plane of an identical
    /// box stacked directly on it. No lids.
    ///
    /// Not the overall height of one box, and not the height of a whole stack.
    #[serde(default)]
    pub stack_pitch_mm: Option<f64>,
    /// Height between adjacent tip decks within one stack of tips. Leave unset for a single layer.
    ///
    /// Measured: Vertically from the top of one deck to the top of the next deck above it, with
    /// both layers fully seated as supplied.
    ///
    /// Not the pitch between two complete boxes stacked on each other.
    #[serde(default)]
    pub layer_pitch_mm: Option<f64>,
    /// Number of rows of tip positions. Rows are lettered from the back (A, B, C, ...) and run left
    /// to right.
    #[serde(default, deserialize_with = "whole_number")]
    pub rows: Option<u32>,
    /// Number of columns of tip positions. Columns are numbered from the left (1, 2, 3, ...) and
    /// run back to front.
    #[serde(default, deserialize_with = "whole_number")]
    pub columns: Option<u32>,
    /// How far the center of tip position A1 is from the left edge of the footprint. A1 is at the
    /// back left when viewed from above.
    ///
    /// Measured: Horizontally along X from the left outside edge of the footprint to the center of
    /// tip position A1.
    ///
    /// Not measured from the edge of the narrower body above the flange, and not from the center of
    /// the labware.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well column position).
    #[serde(default)]
    pub a1_center_x_mm: Option<f64>,
    /// How far the center of tip position A1 is from the back edge of the footprint, the edge
    /// nearest row A.
    ///
    /// Measured: Horizontally along Y from the back outside edge of the footprint to the center of
    /// tip position A1.
    ///
    /// Not measured from the front edge, as software with its origin at the front left would do.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well row position).
    #[serde(default)]
    pub a1_center_y_mm: Option<f64>,
    /// Spacing between neighboring rows, such as A and B.
    ///
    /// Measured: Horizontally along Y from the center of a tip position in one row to the center of
    /// the tip position in the same column of the next row. 0 when there is only one row.
    ///
    /// Not the gap between the walls of two tip positions, and not the spacing within a row, which
    /// is Column Pitch.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well row position).
    #[serde(default)]
    pub row_pitch_mm: Option<f64>,
    /// Spacing between neighboring columns, such as 1 and 2.
    ///
    /// Measured: Horizontally along X from the center of a tip position in one column to the center
    /// of the tip position in the same row of the next column. 0 when there is only one column.
    ///
    /// Not the gap between the walls of two tip positions, and not the spacing within a column,
    /// which is Row Pitch.
    ///
    /// Standard: ANSI/SLAS 4-2004 (well column position).
    #[serde(default)]
    pub column_pitch_mm: Option<f64>,
    /// Diameter of the holes in the deck that the tips hang in.
    ///
    /// Measured: Horizontally across the inside of the hole at the top of the deck.
    ///
    /// Not the diameter of the tip.
    #[serde(default)]
    pub hole_diameter_mm: Option<f64>,
    /// Room for a tip below the deck.
    ///
    /// Measured: Vertically from the top of the deck down to the first surface below the hole.
    ///
    /// Not the thickness of the deck, and not the length of the tip.
    #[serde(default)]
    pub hole_depth_mm: Option<f64>,
    /// How far the seated tips named in reference_tip_name stand above the deck.
    ///
    /// Measured: Vertically from the top of the deck up to the wide end of a seated tip.
    ///
    /// Not how far the tips hang below the deck.
    #[serde(default)]
    pub tip_protrusion_mm: Option<f64>,
    /// Catalog name of the tip used to measure the loaded box height and tip protrusion. Use a name
    /// from compatible_tip_names or leave this field empty if unknown.
    #[serde(default)]
    pub reference_tip_name: String,
    /// Material of the box, such as polypropylene.
    #[serde(default)]
    pub box_material: String,
    /// Color of the box body as sold, such as clear or blue. Excludes the lid and the tips.
    #[serde(default)]
    pub box_color: String,
    /// Whether the manufacturer supplies a lid with this item. A compatible lid may be sold
    /// separately even when this item ships without one.
    #[serde(default)]
    pub lid_included: Option<bool>,
    /// Names of the lid definitions verified to fit this item. An empty list means compatibility is
    /// unknown. List order has no significance.
    #[serde(default)]
    pub compatible_lid_names: Vec<String>,
    /// Name of the lid used for all measurements of the covered item. Include this name in
    /// compatible_lid_names. Leave it empty if the lid is unknown. Never infer the reference from
    /// list order.
    #[serde(default)]
    pub reference_lid_name: String,
    /// Whether the tips in the box have filters.
    #[serde(default)]
    pub is_filtered: Option<bool>,
    /// Whether the box of tips is sold sterile.
    #[serde(default)]
    pub sterile: Option<bool>,
    /// Whether the box and its tips can be sterilized in an autoclave.
    #[serde(default)]
    pub is_autoclavable: Option<bool>,
    /// Whether the box base has the standard ANSI/SLAS 1 footprint with nominal dimensions of
    /// 127.76 x 85.48 mm. This field covers the footprint only.
    ///
    /// Standard: ANSI/SLAS 1-2004.
    #[serde(default)]
    pub has_ansi_slas_footprint: Option<bool>,
    /// Names of the pipette tip definitions verified to fit this box. Use the name field of each
    /// definition. An empty list means compatibility is unknown.
    #[serde(default)]
    pub compatible_tip_names: Vec<String>,
    /// Pipetting heads or channels the tips fit, such as 1000_uL_channel or 96_multiprobe_head. An
    /// empty list means no information, not that nothing fits.
    #[serde(default)]
    pub pipetting_channel_compat: Vec<String>,
    /// Liquid handlers the tips are made for, such as microlab_star. An empty list means no
    /// information, not that nothing fits.
    #[serde(default)]
    pub platform_compat: Vec<String>,
    /// Height at which a robot should grip the item: how far the vertical center of the gripper
    /// pads sits above the surface the item rests on.
    ///
    /// Measured: Vertically from the resting plane up to the vertical center of the gripper pads,
    /// with the item standing on that plane.
    ///
    /// Not measured to the bottom edge of the gripper pads, and not a sideways shift.
    #[serde(default)]
    pub default_grip_offset_mm: Option<f64>,
    /// Revision assigned to this catalog definition independently of the schema package version.
    /// Preserve the original revision text.
    #[serde(default)]
    pub definition_revision: Option<String>,
    /// Revision or issue date printed on the source drawing or data sheet. Keep the original text,
    /// including any leading zeros.
    #[serde(default)]
    pub source_revision: Option<String>,
    /// Whether the manufacturer itself has confirmed the values in this definition. False means the
    /// values were transcribed or measured by someone else; it does not mean they are wrong.
    ///
    /// Not a statement about the product's own quality certificates.
    #[serde(default)]
    pub manufacturer_certified: bool,
    /// Web address of the manufacturer's data sheet, drawing or product page that the values came
    /// from.
    #[serde(default)]
    pub data_sheet_url: Option<String>,
    /// Web address of a 3D model of the labware, such as a STEP or GLB file.
    #[serde(default)]
    pub model_url: Option<String>,
    /// Fields the schema does not know. They are kept, and written back out.
    #[serde(flatten)]
    pub extra: BTreeMap<String, Value>,
}
}

impl PipetteTipBoxDefinition {
    /// A definition with a name and nothing else known.
    pub fn new(name: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            description: String::new(),
            manufacturer: String::new(),
            product_name: String::new(),
            part_number: String::new(),
            labware_format: String::new(),
            container_format: None,
            tip_layer_count: None,
            length_mm: None,
            width_mm: None,
            tip_deck_height_mm: None,
            height_mm: None,
            empty_mass_g: None,
            lidded_height_mm: None,
            flange_height_mm: None,
            stack_pitch_mm: None,
            layer_pitch_mm: None,
            rows: None,
            columns: None,
            a1_center_x_mm: None,
            a1_center_y_mm: None,
            row_pitch_mm: None,
            column_pitch_mm: None,
            hole_diameter_mm: None,
            hole_depth_mm: None,
            tip_protrusion_mm: None,
            reference_tip_name: String::new(),
            box_material: String::new(),
            box_color: String::new(),
            lid_included: None,
            compatible_lid_names: Vec::new(),
            reference_lid_name: String::new(),
            is_filtered: None,
            sterile: None,
            is_autoclavable: None,
            has_ansi_slas_footprint: None,
            compatible_tip_names: Vec::new(),
            pipetting_channel_compat: Vec::new(),
            platform_compat: Vec::new(),
            default_grip_offset_mm: None,
            definition_revision: None,
            source_revision: None,
            manufacturer_certified: false,
            data_sheet_url: None,
            model_url: None,
            extra: BTreeMap::new(),
        }
    }

    /// Check reference names after editing. Deserialization runs this check automatically.
    pub fn validate_references(&self) -> Result<(), &'static str> {
        if !self.reference_tip_name.is_empty() && !self.compatible_tip_names.contains(&self.reference_tip_name) {
            return Err("reference_tip_name must be listed in compatible_tip_names");
        }
        if !self.reference_lid_name.is_empty() && !self.compatible_lid_names.contains(&self.reference_lid_name) {
            return Err("reference_lid_name must be listed in compatible_lid_names");
        }
        Ok(())
    }
}

/// A single disposable pipette tip.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct PipetteTipDefinition {
    /// Unique identifier of the definition, usually the manufacturer and part number in lowercase,
    /// such as corning_3342. Other records refer to the labware by this name.
    pub name: String,
    /// Free text about the labware: what it is for, which part numbers it covers, and where its
    /// numbers came from.
    #[serde(default)]
    pub description: String,
    /// Company that makes the labware, not the distributor that sells it. Empty if unknown.
    #[serde(default)]
    pub manufacturer: String,
    /// The manufacturer's own name for the product, as printed on its catalog page or data sheet.
    #[serde(default)]
    pub product_name: String,
    /// The manufacturer's catalog or order number (SKU) for exactly this item. Variants with
    /// different geometry get their own definition.
    #[serde(default)]
    pub part_number: String,
    /// Tip size stated by the manufacturer on the package or in the catalog. The actual capacity
    /// may be larger.
    ///
    /// Measured: Use the labeled size of one tip in microliters. Leave unset if only a capacity or
    /// working range is given.
    #[serde(default)]
    pub nominal_volume_ul: Option<f64>,
    /// Total volume the tip holds when filled completely. A filter tip is full when liquid reaches
    /// the filter.
    ///
    /// Measured: From the open end of the tip up to the filter, or up to the end of the pipette
    /// when there is no filter.
    ///
    /// Not the size printed on the box if that is rounded: a "1000 uL" tip may hold 1070 uL.
    #[serde(default)]
    pub volume_ul: Option<f64>,
    /// Largest volume recommended for use. Smaller than Volume where the manufacturer leaves an air
    /// gap below the filter or pipette.
    ///
    /// Measured: As published by the manufacturer. Leave unset rather than copying Volume.
    ///
    /// Not the full capacity, which is Volume.
    #[serde(default)]
    pub working_volume_ul: Option<f64>,
    /// Volume left in the tip after it has been emptied as far as it can be.
    ///
    /// Measured: As published by the manufacturer. Depends on the pipetting method.
    #[serde(default)]
    pub dead_volume_ul: Option<f64>,
    /// Overall length of the tip by itself.
    ///
    /// Measured: Along the tip's axis from the wide end that fits on the pipette to the narrow open
    /// end. Not mounted.
    ///
    /// Not the length that sticks out once the tip is on a pipette, which is shorter.
    #[serde(default)]
    pub length_mm: Option<f64>,
    /// Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers.
    /// Weigh a lid on its own, a rack without tubes and a tip box without tips.
    ///
    /// Measured: Use the published mass of the bare item. Leave unset if only a shipping weight,
    /// pack weight or loaded assembly mass is available.
    #[serde(default)]
    pub empty_mass_g: Option<f64>,
    /// Distance the fully mounted tip projects below the reference plane of the head identified by
    /// Mounted Length Head ID.
    ///
    /// Measured: Along the tip axis from the specified head datum down to the open end of a fully
    /// seated tip. Leave unset if the head or datum is unknown.
    ///
    /// Not the overall length of the loose tip.
    #[serde(default)]
    pub mounted_length_mm: Option<f64>,
    /// Identifier of the pipetting head whose mounting datum applies to Mounted Length. Other
    /// compatible heads may have different mounting depths.
    #[serde(default)]
    pub mounted_length_head_id: Option<String>,
    /// Outside diameter of the tip at its wide end, where it fits on the pipette.
    ///
    /// Measured: Across the outside of the tip at its wide end.
    ///
    /// Not the outside diameter at the narrow end, which is Tip Outer Diameter.
    #[serde(default)]
    pub shaft_outer_diameter_mm: Option<f64>,
    /// Inside diameter of the tip at its wide end, where the pipette goes in.
    ///
    /// Measured: Across the inside of the tip at its wide end.
    ///
    /// Not the size of the opening liquid passes through, which is Tip Inner Diameter.
    #[serde(default)]
    pub shaft_inner_diameter_mm: Option<f64>,
    /// Outside diameter of the tip at its narrow end, the part that enters a well.
    ///
    /// Measured: Across the outside of the tip at its narrow open end.
    ///
    /// Not the outside diameter at the wide end, which is Shaft Outer Diameter.
    #[serde(default)]
    pub tip_outer_diameter_mm: Option<f64>,
    /// Inside diameter of the opening that liquid passes through. Also called the orifice or bore.
    ///
    /// Measured: Across the inside of the tip at its narrow open end.
    ///
    /// Not the inside diameter at the wide end, which is Shaft Inner Diameter.
    #[serde(default)]
    pub tip_inner_diameter_mm: Option<f64>,
    /// Whether the tip contains a filter that keeps liquid and aerosols out of the pipette. Also
    /// called a barrier tip.
    #[serde(default)]
    pub has_filter: Option<bool>,
    /// Material of the filter, such as polyethylene. Empty when there is no filter.
    #[serde(default)]
    pub filter_material: String,
    /// Whether the inside of the tip is made or treated so that less liquid sticks to it.
    #[serde(default)]
    pub low_retention: Option<bool>,
    /// Whether the item is sold sterile. False means it is sold non-sterile, even if it can be
    /// sterilized later.
    #[serde(default)]
    pub sterile: Option<bool>,
    /// Whether the tip conducts electricity, which lets the pipette detect the liquid surface by
    /// capacitance. Conductive tips are usually black.
    #[serde(default)]
    pub is_conductive: Option<bool>,
    /// General shape of the tip.
    #[serde(default)]
    pub tip_type: Option<String>,
    /// Pipetting heads or channels the tip fits, such as 1000_uL_channel or 96_multiprobe_head. An
    /// empty list means no information, not that nothing fits.
    #[serde(default)]
    pub pipetting_channel_compat: Vec<String>,
    /// Liquid handlers the tip is made for, such as microlab_star. An empty list means no
    /// information, not that nothing fits.
    #[serde(default)]
    pub platform_compat: Vec<String>,
    /// Contaminants the manufacturer certifies the tip free of, such as dnase_free or pyrogen_free.
    /// An empty list means none are stated.
    #[serde(default)]
    pub purity_certifications: Vec<String>,
    /// Material of the tip, such as polypropylene. Excludes the filter.
    #[serde(default)]
    pub material: String,
    /// Color of the tip body as sold, such as clear or black. Black usually means a conductive tip.
    #[serde(default)]
    pub color: String,
    /// Revision assigned to this catalog definition independently of the schema package version.
    /// Preserve the original revision text.
    #[serde(default)]
    pub definition_revision: Option<String>,
    /// Revision or issue date printed on the source drawing or data sheet. Keep the original text,
    /// including any leading zeros.
    #[serde(default)]
    pub source_revision: Option<String>,
    /// Whether the manufacturer itself has confirmed the values in this definition. False means the
    /// values were transcribed or measured by someone else; it does not mean they are wrong.
    ///
    /// Not a statement about the product's own quality certificates.
    #[serde(default)]
    pub manufacturer_certified: bool,
    /// Web address of the manufacturer's data sheet, drawing or product page that the values came
    /// from.
    #[serde(default)]
    pub data_sheet_url: Option<String>,
    /// Web address of a 3D model of the labware, such as a STEP or GLB file.
    #[serde(default)]
    pub model_url: Option<String>,
    /// Fields the schema does not know. They are kept, and written back out.
    #[serde(flatten)]
    pub extra: BTreeMap<String, Value>,
}

impl PipetteTipDefinition {
    /// A definition with a name and nothing else known.
    pub fn new(name: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            description: String::new(),
            manufacturer: String::new(),
            product_name: String::new(),
            part_number: String::new(),
            nominal_volume_ul: None,
            volume_ul: None,
            working_volume_ul: None,
            dead_volume_ul: None,
            length_mm: None,
            empty_mass_g: None,
            mounted_length_mm: None,
            mounted_length_head_id: None,
            shaft_outer_diameter_mm: None,
            shaft_inner_diameter_mm: None,
            tip_outer_diameter_mm: None,
            tip_inner_diameter_mm: None,
            has_filter: None,
            filter_material: String::new(),
            low_retention: None,
            sterile: None,
            is_conductive: None,
            tip_type: None,
            pipetting_channel_compat: Vec::new(),
            platform_compat: Vec::new(),
            purity_certifications: Vec::new(),
            material: String::new(),
            color: String::new(),
            definition_revision: None,
            source_revision: None,
            manufacturer_certified: false,
            data_sheet_url: None,
            model_url: None,
            extra: BTreeMap::new(),
        }
    }
}

/// A rigid cover for a plate, tube rack or tip box, including hinged covers. Sealing mats and films
/// are outside this type. Measure a detached lid open side down. For a permanently attached lid,
/// leave measurements that require a loose lid unset.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[non_exhaustive]
pub struct LidDefinition {
    /// Unique identifier of the definition, usually the manufacturer and part number in lowercase,
    /// such as corning_3342. Other records refer to the labware by this name.
    pub name: String,
    /// Free text about the labware: what it is for, which part numbers it covers, and where its
    /// numbers came from.
    #[serde(default)]
    pub description: String,
    /// Company that makes the labware, not the distributor that sells it. Empty if unknown.
    #[serde(default)]
    pub manufacturer: String,
    /// The manufacturer's own name for the product, as printed on its catalog page or data sheet.
    #[serde(default)]
    pub product_name: String,
    /// The manufacturer's catalog or order number (SKU) for exactly this item. Variants with
    /// different geometry get their own definition.
    #[serde(default)]
    pub part_number: String,
    /// Short description of the intended format, such as 96 Well Plate Lid. Use
    /// compatible_lid_names on each item to record known fits.
    #[serde(default)]
    pub labware_format: String,
    /// Primary attachment design of the lid. Use hinged if it pivots, even when it also locks. For
    /// a tube rack, record whether the reference lid actually locks on that rack in has_lidlock.
    #[serde(default)]
    pub lid_type: Option<String>,
    /// Maximum outside span of the lid along X, parallel to the long side of the item it covers.
    ///
    /// Measured: Measure between the leftmost and rightmost surfaces, including any projecting tabs
    /// or hinge parts.
    #[serde(default)]
    pub length_mm: Option<f64>,
    /// Maximum outside span of the lid along Y, parallel to the short side of the item it covers.
    ///
    /// Measured: Measure between the backmost and frontmost surfaces, including any projecting tabs
    /// or hinge parts.
    #[serde(default)]
    pub width_mm: Option<f64>,
    /// Overall height of the lid resting on its own, including any raised stacking rim.
    ///
    /// Measured: Place the lid open side down and measure vertically from its resting plane to its
    /// highest point.
    ///
    /// Not the height of the covered item or the height the lid adds when seated.
    #[serde(default)]
    pub height_mm: Option<f64>,
    /// Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers.
    /// Weigh a lid on its own, a rack without tubes and a tip box without tips.
    ///
    /// Measured: Use the published mass of the bare item. Leave unset if only a shipping weight,
    /// pack weight or loaded assembly mass is available.
    #[serde(default)]
    pub empty_mass_g: Option<f64>,
    /// Clear span along X inside the lower opening that fits over the covered item.
    ///
    /// Measured: Measure between the inside faces of the left and right walls at the lower rim,
    /// midway between the front and back.
    #[serde(default)]
    pub inner_length_mm: Option<f64>,
    /// Clear span along Y inside the lower opening that fits over the covered item.
    ///
    /// Measured: Measure between the inside faces of the back and front walls at the lower rim,
    /// midway between the left and right ends.
    #[serde(default)]
    pub inner_width_mm: Option<f64>,
    /// Depth of the cavity inside the lid at the center of its opening. Internal features elsewhere
    /// can reduce local clearance.
    ///
    /// Measured: Measure vertically from the plane of the lower opening to the inner face of the
    /// roof at the center of the lid.
    #[serde(default)]
    pub inner_depth_mm: Option<f64>,
    /// Height each additional identical lid adds to a stack of loose lids. Leave unset if the lids
    /// cannot be stacked separately.
    ///
    /// Measured: Measure vertically from the resting plane of one lid to that of the next lid
    /// stacked directly on it, both open side down.
    ///
    /// Not the pitch of a stack of covered plates.
    #[serde(default)]
    pub stack_pitch_mm: Option<f64>,
    /// Height of the gripper pad centers when picking up the lid on its own. Leave unset if the lid
    /// cannot be handled separately.
    ///
    /// Measured: Rest the detached lid open side down. Measure vertically from its resting plane to
    /// the center of the gripper pads on the side walls.
    ///
    /// Not the grip height of a seated lid. That measurement is default_lid_grip_offset_mm on the
    /// plate.
    #[serde(default)]
    pub default_grip_offset_mm: Option<f64>,
    /// Whether the lid's back left corner is chamfered. Viewed from above with the lid seated, this
    /// corner is over A1.
    #[serde(default)]
    pub nw_corner_notch: Option<bool>,
    /// Whether the lid's back right corner is chamfered. Viewed from above with the lid seated,
    /// this corner is over the last column of row A.
    #[serde(default)]
    pub ne_corner_notch: Option<bool>,
    /// Whether the lid's front left corner is chamfered. Viewed from above with the lid seated,
    /// this corner is over column 1 of the last row.
    #[serde(default)]
    pub sw_corner_notch: Option<bool>,
    /// Whether the lid's front right corner is chamfered. Viewed from above with the lid seated,
    /// this corner is over the last column of the last row.
    #[serde(default)]
    pub se_corner_notch: Option<bool>,
    /// How far down the lid's corner chamfers extend. A full-height chamfer reaches the resting
    /// plane and has the same depth as the lid's height.
    ///
    /// Measured: Measure vertically from the highest point of the lid to the lower end of the
    /// chamfer. Use 0 for a lid with no corner notches. Leave unset if depths differ or are
    /// unknown.
    ///
    /// Not the horizontal distance cut away from the corner.
    #[serde(default)]
    pub notch_depth_mm: Option<f64>,
    /// Primary material of the lid body, such as polystyrene or polypropylene.
    #[serde(default)]
    pub material: String,
    /// Color of the lid body as sold, such as clear or black.
    #[serde(default)]
    pub color: String,
    /// Whether the lid is designed to allow gas exchange through vents or intentional gaps when
    /// seated.
    #[serde(default)]
    pub vented: Option<bool>,
    /// Whether the underside has individual rings aligned with the wells to guide condensation.
    #[serde(default)]
    pub has_condensation_rings: Option<bool>,
    /// Whether the manufacturer supplies the lid sterile.
    #[serde(default)]
    pub sterile: Option<bool>,
    /// Whether the manufacturer specifies that the lid can be autoclaved.
    #[serde(default)]
    pub is_autoclavable: Option<bool>,
    /// Revision assigned to this catalog definition independently of the schema package version.
    /// Preserve the original revision text.
    #[serde(default)]
    pub definition_revision: Option<String>,
    /// Revision or issue date printed on the source drawing or data sheet. Keep the original text,
    /// including any leading zeros.
    #[serde(default)]
    pub source_revision: Option<String>,
    /// Whether the manufacturer itself has confirmed the values in this definition. False means the
    /// values were transcribed or measured by someone else; it does not mean they are wrong.
    ///
    /// Not a statement about the product's own quality certificates.
    #[serde(default)]
    pub manufacturer_certified: bool,
    /// Web address of the manufacturer's data sheet, drawing or product page that the values came
    /// from.
    #[serde(default)]
    pub data_sheet_url: Option<String>,
    /// Web address of a 3D model of the labware, such as a STEP or GLB file.
    #[serde(default)]
    pub model_url: Option<String>,
    /// Fields the schema does not know. They are kept, and written back out.
    #[serde(flatten)]
    pub extra: BTreeMap<String, Value>,
}

impl LidDefinition {
    /// A definition with a name and nothing else known.
    pub fn new(name: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            description: String::new(),
            manufacturer: String::new(),
            product_name: String::new(),
            part_number: String::new(),
            labware_format: String::new(),
            lid_type: None,
            length_mm: None,
            width_mm: None,
            height_mm: None,
            empty_mass_g: None,
            inner_length_mm: None,
            inner_width_mm: None,
            inner_depth_mm: None,
            stack_pitch_mm: None,
            default_grip_offset_mm: None,
            nw_corner_notch: None,
            ne_corner_notch: None,
            sw_corner_notch: None,
            se_corner_notch: None,
            notch_depth_mm: None,
            material: String::new(),
            color: String::new(),
            vented: None,
            has_condensation_rings: None,
            sterile: None,
            is_autoclavable: None,
            definition_revision: None,
            source_revision: None,
            manufacturer_certified: false,
            data_sheet_url: None,
            model_url: None,
            extra: BTreeMap::new(),
        }
    }
}
