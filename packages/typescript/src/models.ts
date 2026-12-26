// Generated from schema/ by `python -m generator build`. Do not edit.

/**
 * How far the skirt, the outer wall that hangs from the edge of a plate's top deck, reaches down.
 *
 * Any other text is allowed too; these are the known values.
 */
export type SkirtType =
  | "skirted"
  | "semi-skirted"
  | "unskirted"
  | (string & {});

/**
 * Shape of a well opening seen from above.
 *
 * Any other text is allowed too; these are the known values.
 */
export type WellOpeningShape =
  | "circular"
  | "square"
  | "rectangular"
  | "diamond"
  | (string & {});

/**
 * Shape of the inside bottom of a well. The family groups names that mean the same geometry.
 *
 * Any other text is allowed too; these are the known values.
 */
export type WellBottomShape =
  | "flat"
  | "conical"
  | "pcr"
  | "v"
  | "pyramid"
  | "patterned"
  | "spheroid"
  | "round"
  | "u"
  | "c"
  | (string & {});

/**
 * Shape of the inside bottom of a tube.
 *
 * Any other text is allowed too; these are the known values.
 */
export type TubeBottomShape =
  | "flat"
  | "round"
  | "conical"
  | "v"
  | "u"
  | (string & {});

/**
 * How a tube's cap closes.
 *
 * Any other text is allowed too; these are the known values.
 */
export type TubeCapType =
  | "screw"
  | "screw-auto-friendly"
  | "septum-tpe"
  | "snap"
  | "push"
  | "heat-seal"
  | (string & {});

/**
 * Which side of a tube its screw thread is on.
 *
 * Any other text is allowed too; these are the known values.
 */
export type TubeThreadType =
  | "internal"
  | "external"
  | "none"
  | (string & {});

/**
 * Construction style of a tube rack, as the manufacturer describes it.
 *
 * Any other text is allowed too; these are the known values.
 */
export type TubeRackStyle =
  | "HighBase"
  | "LowBase"
  | "1-Piece-Base"
  | "2-Piece-Base"
  | "Cryo"
  | "Standard"
  | (string & {});

/**
 * General shape of a pipette tip.
 *
 * Any other text is allowed too; these are the known values.
 */
export type TipType =
  | "standard"
  | "wide_bore"
  | "slim"
  | "rocket"
  | (string & {});

/**
 * How the tips in a box are packed.
 *
 * Any other text is allowed too; these are the known values.
 */
export type TipBoxContainerFormat =
  | "tip_box"
  | "stacked_tips"
  | (string & {});

/**
 * Shape of each repeating feature in the floor of one reservoir cavity.
 *
 * Any other text is allowed too; these are the known values.
 */
export type FloorFeatureShape =
  | "pyramid"
  | "row_trough"
  | "column_trough"
  | (string & {});

/**
 * Primary attachment design of the lid. A tube rack records locking for a specific lid separately in
 * has_lidlock.
 *
 * Any other text is allowed too; these are the known values.
 */
export type LidType =
  | "loose"
  | "snap_on"
  | "locking"
  | "hinged"
  | (string & {});

/**
 * Inside outline of a tube position at the top of the rack, viewed from above.
 *
 * Any other text is allowed too; these are the known values.
 */
export type HoleShape =
  | "circular"
  | "square"
  | "rectangular"
  | (string & {});

/**
 * What every labware definition has.
 */
export interface LabwareDefinition {
  /**
   * Unique identifier of the definition, usually the manufacturer and part number in lowercase, such as
   * corning_3342. Other records refer to the labware by this name.
   */
  name: string;
  /**
   * Free text about the labware: what it is for, which part numbers it covers, and where its numbers came
   * from.
   */
  description: string;
}

/**
 * A plate or reservoir: one or more wells in a single molded part, usually on the standard footprint.
 */
export interface PlateDefinition extends LabwareDefinition {
  /**
   * Company that makes the labware, not the distributor that sells it. Empty if unknown.
   */
  manufacturer: string;
  /**
   * The manufacturer's own name for the product, as printed on its catalog page or data sheet.
   */
  product_name: string;
  /**
   * The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
   * get their own definition.
   */
  part_number: string;
  /**
   * Short name for the kind of plate, normally the well count followed by the type: "96 Well Plate", "96 Deep
   * Well Plate", "Reservoir 12 Cavity".
   */
  labware_format: string;
  /**
   * Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm
   * on standard-footprint labware.
   *
   * Measured: Horizontally between the left and right outside edges of the base, at the resting plane. No
   * lid.
   *
   * Not the length of the narrower skirt above the flange.
   *
   * Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
   */
  length_mm: number | null;
  /**
   * Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on
   * standard-footprint labware.
   *
   * Measured: Horizontally between the back (row A side) and front outside edges of the base, at the resting
   * plane. No lid.
   *
   * Not the width of the narrower skirt above the flange.
   *
   * Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
   */
  width_mm: number | null;
  /**
   * Overall height of the plate without a lid. Includes well chimneys and a perimeter wall if the plate has
   * them.
   *
   * Measured: Vertically from the resting plane up to the highest point of the plate. No lid, seal or
   * contents.
   *
   * Not the pitch between successive plates in a stack.
   *
   * Standard: ANSI/SLAS 2-2004, section 4.1.1.2 (overall plate height).
   */
  height_mm: number | null;
  /**
   * Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on
   * its own, a rack without tubes and a tip box without tips.
   *
   * Measured: Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or
   * loaded assembly mass is available.
   */
  empty_mass_g: number | null;
  /**
   * Height of the flange, the wider rim around the base of the plate. ANSI/SLAS calls it the bottom outside
   * flange; it is often loosely called the skirt. 0 on a plate with no flange, which includes a semi-skirted
   * plate; record a semi-skirt in Semi-Skirt Drop.
   *
   * Measured: Vertically from the resting plane to the top edge of the flange where the outside wall steps
   * inward. Measure away from any raised center projection.
   *
   * Not the external clearance under the wells, and not the skirt, the wall that hangs from the top deck,
   * which Skirt Type and Semi-Skirt Drop describe.
   *
   * Standard: ANSI/SLAS 3-2004 (flange height).
   */
  flange_height_mm: number | null;
  /**
   * Span of the raised rectangular section centered on a long side of the flange. Use 0 when the flange has
   * no center projection.
   *
   * Measured: Along X between the left and right edges of the projection where it rises from the ordinary
   * flange. Measure one projection even when both long sides have one.
   *
   * Standard: ANSI/SLAS 3-2004, section 4.4.2.2 and Figure 1.
   */
  flange_center_projection_length_mm: number | null;
  /**
   * Height of the flange at the raised center of a long side. Use 0 when the flange has no center projection.
   *
   * Measured: Vertically from the resting plane to the top edge of the center projection. If the projection
   * is present, subtract Flange Height to get the rise above the surrounding flange.
   *
   * Not the additional rise above the surrounding flange.
   *
   * Standard: ANSI/SLAS 3-2004, section 4.4.2.3 and Figure 1.
   */
  flange_center_projection_height_mm: number | null;
  /**
   * Overall height of the plate with the lid named in reference_lid_name fully seated.
   *
   * Measured: Vertically from the resting plane up to the highest point of the lid, with the lid resting on
   * the plate.
   *
   * Not the height of the lid by itself or the pitch between successive lidded plates.
   */
  lidded_height_mm: number | null;
  /**
   * Gap under the wells: how far the outside of the well bottoms sits above the surface the plate rests on.
   * Also called external clearance to the plate bottom.
   *
   * Measured: Vertically from the resting plane up to the lowest outside surface of the well bottoms. Plate
   * empty, no lid.
   *
   * Not the height of the floor inside the well (well bottom elevation), which also includes Well Bottom
   * Thickness.
   *
   * Standard: ANSI/SLAS 2-2004, section 4.1.3 (external clearance to the plate bottom).
   */
  well_bottom_clearance_mm: number | null;
  /**
   * How far the skirt, the outer wall that hangs from the edge of the top deck, reaches down around the
   * wells. This decides how the plate sits in a nest and whether a robot can grip it. Mostly relevant to PCR
   * plates; other plates are normally skirted.
   */
  skirt_type: SkirtType;
  /**
   * How far a semi-skirt reaches down from the top deck. A semi-skirt hangs from the edge of the deck and
   * ends above the resting plane, leaving the lower part of the wells exposed. 0 on a skirted or unskirted
   * plate.
   *
   * Measured: Vertically from the top deck down to the lower edge of the skirt, on a long side of the plate.
   * Away from any notch or cutout in the skirt.
   *
   * Not Flange Height, which is measured up from the resting plane to the top of the rim at the base of a
   * plate.
   */
  semi_skirt_drop_mm: number | null;
  /**
   * Outside length of the flange at its top edge. Slightly less than Length because molded walls lean inward.
   *
   * Measured: Horizontally along X between the left and right outside faces of the flange, at the height of
   * the top of the flange.
   *
   * Not the length of the skirt just above the flange, which is Skirt Above Flange Length.
   */
  top_of_flange_length_mm: number | null;
  /**
   * Outside width of the flange at its top edge. Slightly less than Width because molded walls lean inward.
   *
   * Measured: Horizontally along Y between the back and front outside faces of the flange, at the height of
   * the top of the flange.
   *
   * Not the width of the skirt just above the flange, which is Skirt Above Flange Width.
   */
  top_of_flange_width_mm: number | null;
  /**
   * Outside length of the skirt, the plate's outer wall, where it rises from the flange after stepping
   * inward.
   *
   * Measured: Horizontally along X between the left and right outside faces of the skirt, just above the top
   * of the flange.
   *
   * Not the length of the flange itself, which is Top of Flange Length.
   */
  skirt_above_flange_length_mm: number | null;
  /**
   * Outside width of the skirt, the plate's outer wall, where it rises from the flange after stepping inward.
   *
   * Measured: Horizontally along Y between the back and front outside faces of the skirt, just above the top
   * of the flange.
   *
   * Not the width of the flange itself, which is Top of Flange Width.
   */
  skirt_above_flange_width_mm: number | null;
  /**
   * Outside length of the plate body at its top face. This is the part a lid, or the plate stacked above,
   * fits around.
   *
   * Measured: Horizontally along X between the left and right outside faces of the body, at its top edge. No
   * lid.
   */
  top_of_plate_length_mm: number | null;
  /**
   * Outside width of the plate body at its top face. This is the part a lid, or the plate stacked above, fits
   * around.
   *
   * Measured: Horizontally along Y between the back and front outside faces of the body, at its top edge. No
   * lid.
   */
  top_of_plate_width_mm: number | null;
  /**
   * Thickness of the top deck, the flat sheet between the wells that the wells hang from. Most visible on a
   * PCR plate, where the wells stand apart underneath as separate tubes.
   *
   * Measured: Vertically through the deck between two wells, from its top surface to its underside. Away from
   * any rib, chimney or perimeter wall.
   *
   * Not Well Bottom Thickness, which is measured through the floor of a well.
   */
  deck_thickness_mm: number | null;
  /**
   * Number of rows of wells. Rows are lettered from the back (A, B, C, ...) and run left to right.
   */
  rows: number | null;
  /**
   * Number of columns of wells. Columns are numbered from the left (1, 2, 3, ...) and run back to front.
   */
  columns: number | null;
  /**
   * How far the center of well A1 is from the left edge of the footprint. A1 is at the back left when viewed
   * from above.
   *
   * Measured: Horizontally along X from the left outside edge of the footprint to the center of well A1.
   *
   * Not measured from the edge of the narrower skirt above the flange, and not from the center of the
   * labware.
   *
   * Standard: ANSI/SLAS 4-2004 (well column position).
   */
  a1_center_x_mm: number | null;
  /**
   * How far the center of well A1 is from the back edge of the footprint, the edge nearest row A.
   *
   * Measured: Horizontally along Y from the back outside edge of the footprint to the center of well A1.
   *
   * Not measured from the front edge, as software with its origin at the front left would do.
   *
   * Standard: ANSI/SLAS 4-2004 (well row position).
   */
  a1_center_y_mm: number | null;
  /**
   * Spacing between adjacent rows of wells or cavities, such as A and B. Use Floor Row Pitch for the pattern
   * inside a cavity.
   *
   * Measured: Horizontally along Y between the centers of wells in the same column of successive rows. Zero
   * for a single row, even when the floor has a pattern.
   *
   * Not the gap between the walls of two wells, and not the spacing within a row, which is Column Pitch.
   *
   * Standard: ANSI/SLAS 4-2004 (well row position).
   */
  row_pitch_mm: number | null;
  /**
   * Spacing between adjacent columns of wells or cavities, such as 1 and 2. Use Floor Column Pitch for the
   * pattern inside a cavity.
   *
   * Measured: Horizontally along X between the centers of wells in the same row of successive columns. Zero
   * for a single column, even when the floor has a pattern.
   *
   * Not the gap between the walls of two wells, and not the spacing within a column, which is Row Pitch.
   *
   * Standard: ANSI/SLAS 4-2004 (well column position).
   */
  column_pitch_mm: number | null;
  /**
   * Total volume one well holds when filled to the brim. Also called total well volume or full capacity.
   *
   * Measured: Liquid level with the well opening, with a flat surface. If only a recommended maximum is
   * published, record it under Max Working Well Volume and leave this field unset.
   *
   * Not the working volume, which is the smaller amount recommended for use.
   */
  max_well_volume_ul: number | null;
  /**
   * The smallest volume the manufacturer recommends for use in one well or reservoir cavity.
   *
   * Measured: Use the published lower working limit per well. Leave unset if the manufacturer gives only the
   * maximum working volume or the full capacity.
   */
  min_working_well_volume_ul: number | null;
  /**
   * The largest volume the manufacturer recommends for use in one well or reservoir cavity.
   *
   * Measured: Use the published upper working limit per well. Leave unset if the manufacturer gives only the
   * minimum working volume or the full capacity.
   */
  max_working_well_volume_ul: number | null;
  /**
   * Outline of a well opening viewed from above, independent of the shape of the floor.
   */
  well_opening_shape: WellOpeningShape | null;
  /**
   * Inside size of the well opening along X. The diameter of a circular well; the corner-to-corner distance
   * of a diamond well.
   *
   * Measured: Horizontally along X between the inside walls of the well, at the well opening.
   *
   * Not the size at the bottom of the well, which is smaller when the walls taper.
   */
  well_length_mm: number | null;
  /**
   * Inside size of the well opening along Y. The same as Well Length on circular, square and diamond wells.
   *
   * Measured: Horizontally along Y between the inside walls of the well, at the well opening.
   *
   * Not the size at the bottom of the well, which is smaller when the walls taper.
   */
  well_width_mm: number | null;
  /**
   * Inside radius of a rounded corner on a square, rectangular or diamond-shaped opening. Zero for a sharp
   * corner.
   *
   * Measured: In the horizontal plane of the opening, from the center of the corner arc to the inside wall.
   * Leave unset for a circular opening.
   *
   * Not the radius where the wall meets the floor.
   */
  well_opening_corner_radius_mm: number | null;
  /**
   * Full inside depth of the well, down to its deepest point.
   *
   * Measured: Vertically from the well opening down to the lowest point inside the well. Where wells have
   * chimneys, the opening is the rim of the chimney.
   *
   * Not the height of the plate minus the gap underneath, which also includes Well Bottom Thickness.
   *
   * Standard: ANSI/SLAS 6-2012, section 3.9 (well depth).
   */
  well_depth_mm: number | null;
  /**
   * Inside profile of a single well or cavity. Use patterned for a reservoir floor with an array of features.
   * Specify the shape, counts and spacing within each cavity in the Reservoir Floor fields.
   */
  well_bottom_shape: WellBottomShape | null;
  /**
   * Inside size of the well along X at the level where the shaped bottom begins. On a flat well, the size of
   * the flat floor.
   *
   * Measured: Horizontally along X between the inside walls, at Well Bottom Transition Depth. Measured to the
   * sharp corner, ignoring any small fillet.
   *
   * Not the size of the opening, which is Well Length.
   *
   * Standard: ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).
   */
  well_bottom_edge_length_mm: number | null;
  /**
   * Inside size of the well along Y at the level where the shaped bottom begins. On a flat well, the size of
   * the flat floor.
   *
   * Measured: Horizontally along Y between the inside walls, at Well Bottom Transition Depth. Measured to the
   * sharp corner, ignoring any small fillet.
   *
   * Not the size of the opening, which is Well Width.
   *
   * Standard: ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).
   */
  well_bottom_edge_width_mm: number | null;
  /**
   * Depth at which the straight part of the well ends and the shaped bottom begins. For a flat well without a
   * fillet, use the full well depth.
   *
   * Measured: Vertically from the well opening down to the start of the bottom profile. On a C-bottom well,
   * use the point where the wall becomes tangent to the fillet.
   *
   * Not the height of the shaped bottom itself (that is Well Depth minus this value), and not the gap under
   * the plate.
   */
  well_bottom_transition_depth_mm: number | null;
  /**
   * Inside radius of the curved transition from the side wall to a flat floor, as on a C-bottom well.
   *
   * Measured: In a vertical section perpendicular to the wall, from the center of the fillet arc to its
   * inside surface. Zero for a sharp junction.
   *
   * Not the radius of a fully rounded U-bottom or the corner radius seen from above.
   */
  well_bottom_fillet_radius_mm: number | null;
  /**
   * Thickness of the material forming the bottom of the well. Given in micrometers, not millimeters: 0.19 mm
   * is 190.
   *
   * Measured: Vertically through the bottom, from the inside surface at the lowest point of the well to the
   * outside surface below it. The average over the plate where the source gives one.
   *
   * Not the clearance between the resting plane and the outside of the well bottom.
   *
   * Standard: ANSI/SLAS 6-2012, section 3.10 (bottom thickness).
   */
  well_bottom_thickness_um: number | null;
  /**
   * Thickness of the side wall of a well. Matters where each well has a wall of its own under the deck, as
   * the tubes of a PCR plate do.
   *
   * Measured: Horizontally through the side wall of one well, from its inside face to its outside face, just
   * below the top deck. Away from any rib joining it to its neighbors.
   *
   * Not Well Chimney Thickness, which is the collar above the deck, and not Well Bottom Thickness, which is
   * measured through the floor.
   */
  well_wall_thickness_mm: number | null;
  /**
   * Nominal height of the inside floor of a flat-bottom well above the resting plane.
   *
   * Measured: Vertically up from the resting plane to the inside floor at the well center. Use a published
   * nominal value for the plate.
   *
   * Not the clearance to the outside of the well bottom, which excludes the bottom material.
   *
   * Standard: ANSI/SLAS 6-2012, section 3.6 (well bottom elevation).
   */
  well_bottom_elevation_mm: number | null;
  /**
   * Maximum permitted difference in well bottom elevation across one flat-bottom plate.
   *
   * Measured: Subtract the lowest elevation at any well center from the highest one on the same plate, both
   * measured from the resting plane. Record the published upper limit.
   *
   * Not the variation within one well or the tolerance on nominal elevation.
   *
   * Standard: ANSI/SLAS 6-2012, section 3.7 (well bottom elevation variation).
   */
  well_bottom_elevation_variation_mm: number | null;
  /**
   * Shape of a repeating feature inside a reservoir cavity. Use Floor Rows and Floor Columns to specify the
   * layout within each cavity.
   */
  floor_feature_shape: FloorFeatureShape | null;
  /**
   * Number of rows of floor features in each cavity. Count features within a single cavity even when the
   * reservoir contains several cavities.
   */
  floor_rows: number | null;
  /**
   * Number of columns of floor features in each cavity. Count features within a single cavity even when the
   * reservoir contains several cavities.
   */
  floor_columns: number | null;
  /**
   * Distance along X from the left inside edge of the cavity opening to the center of the first floor
   * feature.
   *
   * Measured: In top view, measure along X from the left bound of the opening to the feature in the back row
   * and leftmost column of this cavity.
   *
   * Not a distance from the outside of the plate.
   */
  floor_first_center_x_mm: number | null;
  /**
   * Distance along Y from the back inside edge of the cavity opening to the center of the first floor
   * feature.
   *
   * Measured: In top view, measure along Y from the back bound of the opening to the feature in the back row
   * and leftmost column of this cavity.
   *
   * Not a distance from the outside of the plate.
   */
  floor_first_center_y_mm: number | null;
  /**
   * Spacing along Y between adjacent rows of floor features in a single reservoir cavity.
   *
   * Measured: Measure center to center along Y between features in the same column of the pattern. Zero for a
   * single row of features.
   *
   * Not the spacing between rows of separate cavities.
   */
  floor_row_pitch_mm: number | null;
  /**
   * Spacing along X between adjacent columns of floor features in a single reservoir cavity.
   *
   * Measured: Measure center to center along X between features in the same row of the pattern. Zero for a
   * single column of features.
   *
   * Not the spacing between columns of separate cavities.
   */
  floor_column_pitch_mm: number | null;
  /**
   * Material of the plate body, such as polystyrene or polypropylene. Use the well bottom fields for a bottom
   * made of something else.
   */
  plate_material: string;
  /**
   * Color of the plate body, such as clear, black, white or natural.
   */
  plate_color: string;
  /**
   * Material of the well bottoms, such as glass, film or the same plastic as the body.
   */
  well_bottom_material: string;
  /**
   * Color of the well bottoms. "clear" on a black or white plate means it can be read from below.
   */
  well_bottom_color: string;
  /**
   * Whether the manufacturer supplies a lid with this item. A compatible lid may be sold separately even when
   * this item ships without one.
   */
  lid_included: boolean | null;
  /**
   * Names of the lid definitions verified to fit this item. An empty list means compatibility is unknown.
   * List order has no significance.
   */
  compatible_lid_names: string[];
  /**
   * Name of the lid used for all measurements of the covered item. Include this name in compatible_lid_names.
   * Leave it empty if the lid is unknown. Never infer the reference from list order.
   */
  reference_lid_name: string;
  /**
   * Vertical pitch between identical plates stacked without lids. A stack of n plates has the height of one
   * plate plus (n - 1) times this pitch.
   *
   * Measured: Vertically from the resting plane of one plate to the resting plane of an identical plate
   * stacked directly on it. No lids.
   *
   * Not the overall height of one plate, and not the height of a whole stack.
   */
  stack_pitch_mm: number | null;
  /**
   * Vertical pitch between identical plates, each covered by the lid named in reference_lid_name. A stack of
   * n lidded plates has the height of one lidded plate plus (n - 1) times this pitch.
   *
   * Measured: Vertically from the resting plane of one lidded plate to the resting plane of an identical
   * lidded plate stacked directly on it.
   *
   * Not the overall height of one lidded plate, which is Lidded Height.
   */
  lidded_stack_pitch_mm: number | null;
  /**
   * Vertical distance needed to lift the lid named in reference_lid_name clear of the plate before moving
   * sideways. Leave unset for a lid that stays attached.
   *
   * Measured: Vertically from the lid's seated position to its position when sideways movement may begin.
   *
   * Not the thickness or height of the lid.
   */
  lid_lift_height_mm: number | null;
  /**
   * Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above
   * the surface the item rests on.
   *
   * Measured: Vertically from the resting plane up to the vertical center of the gripper pads, with the item
   * standing on that plane.
   *
   * Not measured to the bottom edge of the gripper pads, and not a sideways shift.
   */
  default_grip_offset_mm: number | null;
  /**
   * Height of the gripper pad centers above the plate's resting plane while gripping the seated lid named in
   * reference_lid_name.
   *
   * Measured: Vertically from the plate's resting plane up to the vertical center of the gripper pads, with
   * the lid seated on the plate.
   *
   * Not the grip height of the loose lid. That measurement is default_grip_offset_mm on the lid.
   */
  default_lid_grip_offset_mm: number | null;
  /**
   * Whether the back left corner of the body, the one next to well A1, is cut off at an angle.
   *
   * Standard: ANSI/SLAS 3-2004 (chamfers).
   */
  nw_corner_notch: boolean | null;
  /**
   * Whether the back right corner of the body, next to the last column of row A, is cut off at an angle.
   *
   * Standard: ANSI/SLAS 3-2004 (chamfers).
   */
  ne_corner_notch: boolean | null;
  /**
   * Whether the front left corner of the body, next to column 1 of the last row, is cut off at an angle.
   *
   * Standard: ANSI/SLAS 3-2004 (chamfers).
   */
  sw_corner_notch: boolean | null;
  /**
   * Whether the front right corner of the body, next to the last well, is cut off at an angle.
   *
   * Standard: ANSI/SLAS 3-2004 (chamfers).
   */
  se_corner_notch: boolean | null;
  /**
   * How far down the corner notches reach. A notch that stops at the flange has a depth of Height minus
   * Flange Height.
   *
   * Measured: Vertically from the highest point of the plate down to the lower end of the notch.
   *
   * Not how far the notch cuts in from the corner when seen from above.
   */
  notch_depth_mm: number | null;
  /**
   * Height of the raised collar around each well. The well opening is at the top of the collar. 0 on a plate
   * without them.
   *
   * Measured: Vertically from the top deck, the flat surface between the wells, up to the rim of the collar.
   *
   * Not the height of the perimeter wall around the whole plate.
   */
  well_chimney_height_mm: number | null;
  /**
   * Wall thickness of the raised collar around each well.
   *
   * Measured: Horizontally from the inside face of the collar to its outside face.
   */
  well_chimney_thickness_mm: number | null;
  /**
   * Height of the raised wall around the outer edge of the plate's top. The top deck sits this far below the
   * top of the wall. 0 on a plate without one.
   *
   * Measured: Vertically from the top deck, the flat surface between the wells, up to the top of the
   * perimeter wall.
   *
   * Not the collar around each well, which is Well Chimney Height.
   */
  perimeter_wall_height_mm: number | null;
  /**
   * Thickness of the raised wall around the outer edge of the plate's top.
   *
   * Measured: Horizontally from the inside face of the wall to its outside face.
   */
  perimeter_wall_thickness_mm: number | null;
  /**
   * Surface treatment or coating inside the wells, such as "tissue culture treated" or "low binding". "not
   * treated" means the source says so.
   */
  treatment: string | null;
  /**
   * Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later.
   */
  sterile: boolean | null;
  /**
   * Whether the manufacturer itself has confirmed the values in this definition. False means the values were
   * transcribed or measured by someone else; it does not mean they are wrong.
   *
   * Not a statement about the product's own quality certificates.
   */
  manufacturer_certified: boolean;
  /**
   * Revision assigned to this catalog definition independently of the schema package version. Preserve the
   * original revision text.
   */
  definition_revision: string | null;
  /**
   * Web address of the manufacturer's data sheet, drawing or product page that the values came from.
   */
  data_sheet_url: string | null;
  /**
   * Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any
   * leading zeros.
   */
  source_revision: string | null;
  /**
   * Web address of a 3D model of the labware, such as a STEP or GLB file.
   */
  model_url: string | null;
}

/**
 * A single tube, with or without a cap.
 */
export interface TubeDefinition extends LabwareDefinition {
  /**
   * Company that makes the labware, not the distributor that sells it. Empty if unknown.
   */
  manufacturer: string;
  /**
   * The manufacturer's own name for the product, as printed on its catalog page or data sheet.
   */
  product_name: string;
  /**
   * The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
   * get their own definition.
   */
  part_number: string;
  /**
   * Short name for the size class of the tube, such as "96 Format" for tubes that fit a 96-position rack or
   * "1.5 mL Microcentrifuge".
   */
  labware_format: string;
  /**
   * Height of the tube body without its cap, including any skirt it stands on.
   *
   * Measured: Along the tube's axis from its lowest outside point to its rim. Cap removed.
   *
   * Not the inside depth of the tube.
   */
  height_mm: number | null;
  /**
   * Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on
   * its own, a rack without tubes and a tip box without tips.
   *
   * Measured: Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or
   * loaded assembly mass is available.
   */
  empty_mass_g: number | null;
  /**
   * Height of the tube with its cap fully closed.
   *
   * Measured: Along the tube's axis from its lowest outside point to the highest point of the cap.
   */
  height_with_cap_mm: number | null;
  /**
   * Largest outside diameter of the tube body without its cap. On a tube with a collar around its mouth, the
   * body below the collar.
   *
   * Measured: Across the outside of the tube at its widest point, ignoring the cap, any hinge and any collar
   * around the mouth.
   *
   * Not the size of the rack hole it fits, and not the collar, which is Collar Outer Diameter.
   */
  outer_diameter_mm: number | null;
  /**
   * Largest outside diameter of the closed tube: the wider of the body and the cap. This is the clearance the
   * tube needs beside its neighbors.
   *
   * Measured: Across the outside at the widest point of the tube or its cap, with the cap closed and ignoring
   * any hinge.
   *
   * Not the diameter of the cap alone, which is Cap Outer Diameter.
   */
  outer_diameter_with_cap_mm: number | null;
  /**
   * Inside diameter of the tube at its opening. Also called the bore.
   *
   * Measured: Across the inside of the tube at the rim. Cap removed.
   */
  inner_diameter_mm: number | null;
  /**
   * Interior depth of the tube, including any tapered or rounded bottom.
   *
   * Measured: Along the tube axis from the rim down to the deepest point inside the empty tube with its cap
   * removed.
   *
   * Not the outside height, which includes the bottom material and any supporting skirt.
   */
  inner_depth_mm: number | null;
  /**
   * Depth at which the straight wall of the tube ends and the tapered or rounded bottom begins. Equal to
   * Inner Depth on a flat-bottom tube.
   *
   * Measured: Along the tube axis from the rim down to the level where the inside wall starts to narrow
   * toward the bottom. Cap removed.
   *
   * Not the height of the shaped bottom, which is Inner Depth minus this.
   */
  bottom_transition_depth_mm: number | null;
  /**
   * Inside diameter at the lower end of a conical bottom: the small flat or rounded tip that the taper runs
   * down to. 0 when the cone ends in a point.
   *
   * Measured: Across the inside of the tube at the level where the taper ends and the tip begins.
   *
   * Not the bore at the rim, which is Inner Diameter.
   */
  bottom_inner_diameter_mm: number | null;
  /**
   * Height of the skirt at the base of the tube, the ring that lets a round or conical tube stand by itself.
   * 0 on a tube without one.
   *
   * Measured: Along the tube's axis from the lowest edge of the skirt to its top, where it meets the tube
   * wall.
   */
  skirt_height_mm: number | null;
  /**
   * Shape of the inside bottom of the tube. A tube with a skirt can be conical inside and still stand flat.
   */
  bottom_shape: TubeBottomShape | null;
  /**
   * Height of the collar, the thicker band around the mouth of the tube that a rack or rotor can hold it by.
   * 0 on a tube without one.
   *
   * Measured: Along the tube's axis from the underside of the collar, where it meets the tube wall, to the
   * rim.
   */
  collar_height_mm: number | null;
  /**
   * Outside diameter of the collar around the mouth of the tube.
   *
   * Measured: Across the outside of the collar at its widest point, ignoring the cap and any hinge.
   *
   * Not Outer Diameter, which is the body below the collar.
   */
  collar_outer_diameter_mm: number | null;
  /**
   * Total volume the tube holds when filled to the brim.
   *
   * Measured: Liquid level with the rim, cap removed.
   *
   * Not the working volume, and not the size in the product name if that is a rounded figure.
   */
  max_volume_ul: number | null;
  /**
   * Largest volume recommended for use, leaving room for the cap, for mixing or for the liquid to expand when
   * frozen.
   *
   * Measured: As published by the manufacturer. Leave unset rather than copying Max Volume.
   *
   * Not the full capacity, which is Max Volume.
   */
  working_volume_ul: number | null;
  /**
   * Volume left in the tube that a pipette cannot recover.
   *
   * Measured: As published by the manufacturer. Depends on the tip and the pipetting method.
   */
  dead_volume_ul: number | null;
  /**
   * Which side of the tube the screw thread is on. The cap screws over an external thread and into an
   * internal one.
   */
  thread_type: TubeThreadType;
  /**
   * Whether the tube comes with a cap, attached or separate.
   */
  has_cap: boolean | null;
  /**
   * How the cap closes the tube.
   */
  cap_type: TubeCapType;
  /**
   * Whether the cap is joined to the tube by a hinge, so that it stays on the tube when open.
   */
  has_cap_hinge: boolean | null;
  /**
   * Projection of the fully closed cap above the tube rim. Add this distance to the uncapped height to obtain
   * the height with cap.
   *
   * Measured: Along the tube's axis from the rim of the tube to the highest point of the closed cap.
   *
   * Not the full height of the cap by itself, part of which sits over or inside the tube.
   */
  cap_projection_above_rim_mm: number | null;
  /**
   * Outside diameter of the cap by itself.
   *
   * Measured: Across the outside of the cap at its widest point, ignoring any hinge or tab.
   *
   * Not the widest point of the capped tube, which is Outer Diameter With Cap.
   */
  cap_outer_diameter_mm: number | null;
  /**
   * Largest width of the closed tube across its cap and hinge. This is the clearance a hinged tube needs in
   * the direction of its hinge.
   *
   * Measured: Across the closed tube through its axis and the middle of the hinge, from the outermost point
   * of the hinge to the outermost point on the opposite side, including any tab for opening the cap.
   *
   * Not Outer Diameter With Cap, which ignores the hinge.
   */
  width_with_hinge_mm: number | null;
  /**
   * Color of the cap as sold, such as blue or natural. "assorted" when one part number comes in several
   * colors.
   */
  cap_color: string;
  /**
   * Whether the tube carries a 2D code such as Data Matrix, usually on its base.
   */
  has_2d_barcode: boolean | null;
  /**
   * Whether the tube carries a linear barcode, usually on its side.
   */
  has_1d_barcode: boolean | null;
  /**
   * Whether the tube carries a printed number or text that a person can read.
   */
  has_human_readable_number: boolean | null;
  /**
   * Material of the tube body, such as polypropylene. Excludes the cap.
   */
  material: string;
  /**
   * Color of the tube body. Excludes the cap.
   */
  color: string;
  /**
   * Lowest temperature the tube is rated for.
   *
   * Measured: As published by the manufacturer, in degrees Celsius, with the cap closed.
   */
  minimum_temperature_c: number | null;
  /**
   * Highest temperature the tube is rated for.
   *
   * Measured: As published by the manufacturer, in degrees Celsius.
   */
  maximum_temperature_c: number | null;
  /**
   * Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later.
   */
  sterile: boolean | null;
  /**
   * Whether the manufacturer certifies the tube free of enzymes that break down DNA (DNase) and RNA (RNase).
   */
  dnase_rnase_free: boolean | null;
  /**
   * Whether the manufacturer certifies the tube free of substances that inhibit PCR.
   */
  pcr_inhibitor_free: boolean | null;
  /**
   * Revision assigned to this catalog definition independently of the schema package version. Preserve the
   * original revision text.
   */
  definition_revision: string | null;
  /**
   * Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any
   * leading zeros.
   */
  source_revision: string | null;
  /**
   * Whether the manufacturer itself has confirmed the values in this definition. False means the values were
   * transcribed or measured by someone else; it does not mean they are wrong.
   *
   * Not a statement about the product's own quality certificates.
   */
  manufacturer_certified: boolean;
  /**
   * Web address of the manufacturer's data sheet, drawing or product page that the values came from.
   */
  data_sheet_url: string | null;
  /**
   * Web address of a 3D model of the labware, such as a STEP or GLB file.
   */
  model_url: string | null;
}

/**
 * A rack that holds tubes in a grid. Describes the empty rack; the tubes have their own definitions.
 */
export interface TubeRackDefinition extends LabwareDefinition {
  /**
   * Company that makes the labware, not the distributor that sells it. Empty if unknown.
   */
  manufacturer: string;
  /**
   * The manufacturer's own name for the product, as printed on its catalog page or data sheet.
   */
  product_name: string;
  /**
   * The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
   * get their own definition.
   */
  part_number: string;
  /**
   * Short name for the kind of rack, normally the number of tube positions, such as "96 Format" or "24 Tube
   * Rack".
   */
  labware_format: string;
  /**
   * Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm
   * on standard-footprint labware.
   *
   * Measured: Horizontally between the left and right outside edges of the base, at the resting plane. No
   * lid.
   *
   * Not the length of the narrower body above the flange.
   *
   * Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
   */
  length_mm: number | null;
  /**
   * Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on
   * standard-footprint labware.
   *
   * Measured: Horizontally between the back (row A side) and front outside edges of the base, at the resting
   * plane. No lid.
   *
   * Not the width of the narrower body above the flange.
   *
   * Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
   */
  width_mm: number | null;
  /**
   * Height of the rack body by itself, without tubes or a lid.
   *
   * Measured: Vertically from the resting plane up to the highest point of the rack. No lid and no tubes.
   *
   * Not the height with tubes in place, which is Height plus Tube Protrusion.
   */
  height_mm: number | null;
  /**
   * Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on
   * its own, a rack without tubes and a tip box without tips.
   *
   * Measured: Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or
   * loaded assembly mass is available.
   */
  empty_mass_g: number | null;
  /**
   * Height of the flange, the wider rim around the base of the rack.
   *
   * Measured: Vertically from the resting plane up to the top edge of the flange, where the outside wall
   * steps inward.
   *
   * Standard: ANSI/SLAS 3-2004 (flange height).
   */
  flange_height_mm: number | null;
  /**
   * Height each extra rack adds to a stack of racks without lids. A stack of n racks is Height + (n - 1) x
   * Stack Pitch.
   *
   * Measured: Vertically from the resting plane of one rack to the resting plane of an identical rack stacked
   * directly on it. No lids or tubes.
   *
   * Not the overall height of one rack, and not the height of a whole stack.
   */
  stack_pitch_mm: number | null;
  /**
   * Overall height of the rack with the lid named in reference_lid_name fully seated.
   *
   * Measured: Vertically from the resting plane up to the highest point of the lid, with the lid closed on
   * the rack.
   *
   * Not the height of the lid by itself.
   */
  lidded_height_mm: number | null;
  /**
   * Number of rows of tube positions. Rows are lettered from the back (A, B, C, ...) and run left to right.
   */
  rows: number | null;
  /**
   * Number of columns of tube positions. Columns are numbered from the left (1, 2, 3, ...) and run back to
   * front.
   */
  columns: number | null;
  /**
   * How far the center of tube position A1 is from the left edge of the footprint. A1 is at the back left
   * when viewed from above.
   *
   * Measured: Horizontally along X from the left outside edge of the footprint to the center of tube position
   * A1.
   *
   * Not measured from the edge of the narrower body above the flange, and not from the center of the labware.
   *
   * Standard: ANSI/SLAS 4-2004 (well column position).
   */
  a1_center_x_mm: number | null;
  /**
   * How far the center of tube position A1 is from the back edge of the footprint, the edge nearest row A.
   *
   * Measured: Horizontally along Y from the back outside edge of the footprint to the center of tube position
   * A1.
   *
   * Not measured from the front edge, as software with its origin at the front left would do.
   *
   * Standard: ANSI/SLAS 4-2004 (well row position).
   */
  a1_center_y_mm: number | null;
  /**
   * Spacing between neighboring rows, such as A and B.
   *
   * Measured: Horizontally along Y from the center of a tube position in one row to the center of the tube
   * position in the same column of the next row. 0 when there is only one row.
   *
   * Not the gap between the walls of two tube positions, and not the spacing within a row, which is Column
   * Pitch.
   *
   * Standard: ANSI/SLAS 4-2004 (well row position).
   */
  row_pitch_mm: number | null;
  /**
   * Spacing between neighboring columns, such as 1 and 2.
   *
   * Measured: Horizontally along X from the center of a tube position in one column to the center of the tube
   * position in the same row of the next column. 0 when there is only one column.
   *
   * Not the gap between the walls of two tube positions, and not the spacing within a column, which is Row
   * Pitch.
   *
   * Standard: ANSI/SLAS 4-2004 (well column position).
   */
  column_pitch_mm: number | null;
  /**
   * Outline of a tube position at its opening, viewed from above.
   */
  hole_shape: HoleShape | null;
  /**
   * Inside span of a tube position along X. For circular and square holes, record only this span. Use the
   * diameter for a circle and the distance between opposite walls for a square.
   *
   * Measured: Horizontally along X between the left and right inside faces of the empty rack opening.
   */
  hole_opening_length_mm: number | null;
  /**
   * Inside span of a rectangular tube position along Y. For circular and square holes, leave this unset and
   * use Hole Opening Length for both axes.
   *
   * Measured: Horizontally along Y between the back and front inside faces of the empty rack opening.
   */
  hole_opening_width_mm: number | null;
  /**
   * How deep a tube can sit in the rack.
   *
   * Measured: Vertically from the opening of the hole down to the surface that supports the tube.
   *
   * Not the overall height of the rack.
   */
  hole_depth_mm: number | null;
  /**
   * How far a seated tube stands above the rack, for the tube named in reference_tube_name.
   *
   * Measured: Vertically from the top of the rack up to the highest point of the closed cap, with the tube
   * fully seated. No lid.
   *
   * Not the whole height of the tube, part of which sits inside the rack.
   */
  tube_protrusion_mm: number | null;
  /**
   * Height of the open rim for the specific tube identified by reference_tube_name. Leave unset if the tube
   * is ambiguous.
   *
   * Measured: Vertically from the rack resting plane up to the rim of the fully seated tube with the cap and
   * rack lid removed.
   */
  seated_rim_z_mm: number | null;
  /**
   * Height of the closed cap for the specific tube identified by reference_tube_name. Leave unset if the tube
   * or cap is ambiguous.
   *
   * Measured: Vertically from the rack resting plane up to the highest point of the fully seated tube with
   * its cap closed and the rack lid removed.
   *
   * Not Tube Protrusion, which starts at the top of the rack.
   */
  seated_cap_top_z_mm: number | null;
  /**
   * Catalog name of the tube used to measure the seated heights and protrusion. Use a name from
   * compatible_tube_names or leave this field empty if unknown.
   */
  reference_tube_name: string;
  /**
   * Names of the tube definitions verified to fit this rack. Use the name field of each definition. An empty
   * list means compatibility is unknown.
   */
  compatible_tube_names: string[];
  /**
   * Material of the rack body, such as polypropylene or polycarbonate.
   */
  rack_material: string;
  /**
   * Color of the rack body as sold, such as clear, black or white. Excludes the lid.
   */
  rack_color: string;
  /**
   * The manufacturer's name for how the rack is built, such as Azenta's HighBase and LowBase.
   */
  rack_style: TubeRackStyle;
  /**
   * Whether the tube positions are open underneath, so that codes on the tube bases can be read from below
   * without lifting the tubes.
   */
  has_open_bottom: boolean | null;
  /**
   * Whether the manufacturer supplies a lid with this item. A compatible lid may be sold separately even when
   * this item ships without one.
   */
  lid_included: boolean | null;
  /**
   * Names of the lid definitions verified to fit this item. An empty list means compatibility is unknown.
   * List order has no significance.
   */
  compatible_lid_names: string[];
  /**
   * Name of the lid used for all measurements of the covered item. Include this name in compatible_lid_names.
   * Leave it empty if the lid is unknown. Never infer the reference from list order.
   */
  reference_lid_name: string;
  /**
   * Whether a lock engages on this rack with the lid named in reference_lid_name. Record true for a confirmed
   * lock, false for a confirmed nonlocking fit and null if unknown. Use this field for the pair even if the
   * lid design is classified as locking.
   */
  has_lidlock: boolean | null;
  /**
   * Whether the rack keeps tubes from turning during screw cap removal or replacement, for example with a
   * TwistLock feature.
   */
  prevents_tube_rotation: boolean | null;
  /**
   * Whether the rack holds tubes in place so that they do not lift or fall out when the rack is moved or
   * turned over.
   */
  has_tubelock: boolean | null;
  /**
   * Whether the rack itself, not its tubes, carries a 2D code such as Data Matrix.
   */
  has_rack_2d_barcode: boolean | null;
  /**
   * Whether the rack itself, not its tubes, carries a linear barcode.
   */
  has_rack_1d_barcode: boolean | null;
  /**
   * Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above
   * the surface the item rests on.
   *
   * Measured: Vertically from the resting plane up to the vertical center of the gripper pads, with the item
   * standing on that plane.
   *
   * Not measured to the bottom edge of the gripper pads, and not a sideways shift.
   */
  default_grip_offset_mm: number | null;
  /**
   * Revision assigned to this catalog definition independently of the schema package version. Preserve the
   * original revision text.
   */
  definition_revision: string | null;
  /**
   * Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any
   * leading zeros.
   */
  source_revision: string | null;
  /**
   * Whether the manufacturer itself has confirmed the values in this definition. False means the values were
   * transcribed or measured by someone else; it does not mean they are wrong.
   *
   * Not a statement about the product's own quality certificates.
   */
  manufacturer_certified: boolean;
  /**
   * Web address of the manufacturer's data sheet, drawing or product page that the values came from.
   */
  data_sheet_url: string | null;
  /**
   * Web address of a 3D model of the labware, such as a STEP or GLB file.
   */
  model_url: string | null;
}

/**
 * A box or stack of pipette tips. Describes the box with its tips; the tip has its own definition.
 */
export interface PipetteTipBoxDefinition extends LabwareDefinition {
  /**
   * Company that makes the labware, not the distributor that sells it. Empty if unknown.
   */
  manufacturer: string;
  /**
   * The manufacturer's own name for the product, as printed on its catalog page or data sheet.
   */
  product_name: string;
  /**
   * The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
   * get their own definition.
   */
  part_number: string;
  /**
   * Short name for the kind of box, normally the number of tips, such as "96 Tip Box".
   */
  labware_format: string;
  /**
   * How the tips are packed: each in its own hole, or nested inside one another in several layers.
   */
  container_format: TipBoxContainerFormat | null;
  /**
   * Number of layers of tips supplied together. A single deck of tips counts as one layer regardless of its
   * row and column counts.
   */
  tip_layer_count: number | null;
  /**
   * Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm
   * on standard-footprint labware.
   *
   * Measured: Horizontally between the left and right outside edges of the base, at the resting plane. No
   * lid.
   *
   * Not the length of the narrower body above the flange.
   *
   * Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
   */
  length_mm: number | null;
  /**
   * Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on
   * standard-footprint labware.
   *
   * Measured: Horizontally between the back (row A side) and front outside edges of the base, at the resting
   * plane. No lid.
   *
   * Not the width of the narrower body above the flange.
   *
   * Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
   */
  width_mm: number | null;
  /**
   * Height up to the top of the perforated deck that supports the tips. In a multilayer stack use the
   * uppermost seated deck.
   *
   * Measured: Vertically from the resting plane up to the top of the deck. No lid.
   *
   * Not the overall height, which also includes the part of the tips above the deck.
   */
  tip_deck_height_mm: number | null;
  /**
   * Overall height of the open box loaded with the tips named in reference_tip_name. Tip Deck Height + Tip
   * Protrusion = Height.
   *
   * Measured: Vertically from the resting plane up to the top of the seated tips. No lid.
   *
   * Not the height of the box without tips, which is Tip Deck Height.
   */
  height_mm: number | null;
  /**
   * Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on
   * its own, a rack without tubes and a tip box without tips.
   *
   * Measured: Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or
   * loaded assembly mass is available.
   */
  empty_mass_g: number | null;
  /**
   * Overall height of the tip box with the lid named in reference_lid_name fully seated.
   *
   * Measured: Vertically from the resting plane up to the highest point of the closed lid.
   *
   * Not the height of the lid by itself.
   */
  lidded_height_mm: number | null;
  /**
   * Height of the flange, the wider rim around the base of the box.
   *
   * Measured: Vertically from the resting plane up to the top edge of the flange, where the outside wall
   * steps inward.
   *
   * Standard: ANSI/SLAS 3-2004 (flange height).
   */
  flange_height_mm: number | null;
  /**
   * Height each extra box adds to a stack of boxes without lids. Smaller than Height, because the tips reach
   * up into the box above. A stack of n boxes is Height + (n - 1) x Stack Pitch.
   *
   * Measured: Vertically from the resting plane of one box to the resting plane of an identical box stacked
   * directly on it. No lids.
   *
   * Not the overall height of one box, and not the height of a whole stack.
   */
  stack_pitch_mm: number | null;
  /**
   * Height between adjacent tip decks within one stack of tips. Leave unset for a single layer.
   *
   * Measured: Vertically from the top of one deck to the top of the next deck above it, with both layers
   * fully seated as supplied.
   *
   * Not the pitch between two complete boxes stacked on each other.
   */
  layer_pitch_mm: number | null;
  /**
   * Number of rows of tip positions. Rows are lettered from the back (A, B, C, ...) and run left to right.
   */
  rows: number | null;
  /**
   * Number of columns of tip positions. Columns are numbered from the left (1, 2, 3, ...) and run back to
   * front.
   */
  columns: number | null;
  /**
   * How far the center of tip position A1 is from the left edge of the footprint. A1 is at the back left when
   * viewed from above.
   *
   * Measured: Horizontally along X from the left outside edge of the footprint to the center of tip position
   * A1.
   *
   * Not measured from the edge of the narrower body above the flange, and not from the center of the labware.
   *
   * Standard: ANSI/SLAS 4-2004 (well column position).
   */
  a1_center_x_mm: number | null;
  /**
   * How far the center of tip position A1 is from the back edge of the footprint, the edge nearest row A.
   *
   * Measured: Horizontally along Y from the back outside edge of the footprint to the center of tip position
   * A1.
   *
   * Not measured from the front edge, as software with its origin at the front left would do.
   *
   * Standard: ANSI/SLAS 4-2004 (well row position).
   */
  a1_center_y_mm: number | null;
  /**
   * Spacing between neighboring rows, such as A and B.
   *
   * Measured: Horizontally along Y from the center of a tip position in one row to the center of the tip
   * position in the same column of the next row. 0 when there is only one row.
   *
   * Not the gap between the walls of two tip positions, and not the spacing within a row, which is Column
   * Pitch.
   *
   * Standard: ANSI/SLAS 4-2004 (well row position).
   */
  row_pitch_mm: number | null;
  /**
   * Spacing between neighboring columns, such as 1 and 2.
   *
   * Measured: Horizontally along X from the center of a tip position in one column to the center of the tip
   * position in the same row of the next column. 0 when there is only one column.
   *
   * Not the gap between the walls of two tip positions, and not the spacing within a column, which is Row
   * Pitch.
   *
   * Standard: ANSI/SLAS 4-2004 (well column position).
   */
  column_pitch_mm: number | null;
  /**
   * Diameter of the holes in the deck that the tips hang in.
   *
   * Measured: Horizontally across the inside of the hole at the top of the deck.
   *
   * Not the diameter of the tip.
   */
  hole_diameter_mm: number | null;
  /**
   * Room for a tip below the deck.
   *
   * Measured: Vertically from the top of the deck down to the first surface below the hole.
   *
   * Not the thickness of the deck, and not the length of the tip.
   */
  hole_depth_mm: number | null;
  /**
   * How far the seated tips named in reference_tip_name stand above the deck.
   *
   * Measured: Vertically from the top of the deck up to the wide end of a seated tip.
   *
   * Not how far the tips hang below the deck.
   */
  tip_protrusion_mm: number | null;
  /**
   * Catalog name of the tip used to measure the loaded box height and tip protrusion. Use a name from
   * compatible_tip_names or leave this field empty if unknown.
   */
  reference_tip_name: string;
  /**
   * Material of the box, such as polypropylene.
   */
  box_material: string;
  /**
   * Color of the box body as sold, such as clear or blue. Excludes the lid and the tips.
   */
  box_color: string;
  /**
   * Whether the manufacturer supplies a lid with this item. A compatible lid may be sold separately even when
   * this item ships without one.
   */
  lid_included: boolean | null;
  /**
   * Names of the lid definitions verified to fit this item. An empty list means compatibility is unknown.
   * List order has no significance.
   */
  compatible_lid_names: string[];
  /**
   * Name of the lid used for all measurements of the covered item. Include this name in compatible_lid_names.
   * Leave it empty if the lid is unknown. Never infer the reference from list order.
   */
  reference_lid_name: string;
  /**
   * Whether the tips in the box have filters.
   */
  is_filtered: boolean | null;
  /**
   * Whether the box of tips is sold sterile.
   */
  sterile: boolean | null;
  /**
   * Whether the box and its tips can be sterilized in an autoclave.
   */
  is_autoclavable: boolean | null;
  /**
   * Whether the box base has the standard ANSI/SLAS 1 footprint with nominal dimensions of 127.76 x 85.48 mm.
   * This field covers the footprint only.
   *
   * Standard: ANSI/SLAS 1-2004.
   */
  has_ansi_slas_footprint: boolean | null;
  /**
   * Names of the pipette tip definitions verified to fit this box. Use the name field of each definition. An
   * empty list means compatibility is unknown.
   */
  compatible_tip_names: string[];
  /**
   * Pipetting heads or channels the tips fit, such as 1000_uL_channel or 96_multiprobe_head. An empty list
   * means no information, not that nothing fits.
   */
  pipetting_channel_compat: string[];
  /**
   * Liquid handlers the tips are made for, such as microlab_star. An empty list means no information, not
   * that nothing fits.
   */
  platform_compat: string[];
  /**
   * Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above
   * the surface the item rests on.
   *
   * Measured: Vertically from the resting plane up to the vertical center of the gripper pads, with the item
   * standing on that plane.
   *
   * Not measured to the bottom edge of the gripper pads, and not a sideways shift.
   */
  default_grip_offset_mm: number | null;
  /**
   * Revision assigned to this catalog definition independently of the schema package version. Preserve the
   * original revision text.
   */
  definition_revision: string | null;
  /**
   * Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any
   * leading zeros.
   */
  source_revision: string | null;
  /**
   * Whether the manufacturer itself has confirmed the values in this definition. False means the values were
   * transcribed or measured by someone else; it does not mean they are wrong.
   *
   * Not a statement about the product's own quality certificates.
   */
  manufacturer_certified: boolean;
  /**
   * Web address of the manufacturer's data sheet, drawing or product page that the values came from.
   */
  data_sheet_url: string | null;
  /**
   * Web address of a 3D model of the labware, such as a STEP or GLB file.
   */
  model_url: string | null;
}

/**
 * A single disposable pipette tip.
 */
export interface PipetteTipDefinition extends LabwareDefinition {
  /**
   * Company that makes the labware, not the distributor that sells it. Empty if unknown.
   */
  manufacturer: string;
  /**
   * The manufacturer's own name for the product, as printed on its catalog page or data sheet.
   */
  product_name: string;
  /**
   * The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
   * get their own definition.
   */
  part_number: string;
  /**
   * Tip size stated by the manufacturer on the package or in the catalog. The actual capacity may be larger.
   *
   * Measured: Use the labeled size of one tip in microliters. Leave unset if only a capacity or working range
   * is given.
   */
  nominal_volume_ul: number | null;
  /**
   * Total volume the tip holds when filled completely. A filter tip is full when liquid reaches the filter.
   *
   * Measured: From the open end of the tip up to the filter, or up to the end of the pipette when there is no
   * filter.
   *
   * Not the size printed on the box if that is rounded: a "1000 uL" tip may hold 1070 uL.
   */
  volume_ul: number | null;
  /**
   * Largest volume recommended for use. Smaller than Volume where the manufacturer leaves an air gap below
   * the filter or pipette.
   *
   * Measured: As published by the manufacturer. Leave unset rather than copying Volume.
   *
   * Not the full capacity, which is Volume.
   */
  working_volume_ul: number | null;
  /**
   * Volume left in the tip after it has been emptied as far as it can be.
   *
   * Measured: As published by the manufacturer. Depends on the pipetting method.
   */
  dead_volume_ul: number | null;
  /**
   * Overall length of the tip by itself.
   *
   * Measured: Along the tip's axis from the wide end that fits on the pipette to the narrow open end. Not
   * mounted.
   *
   * Not the length that sticks out once the tip is on a pipette, which is shorter.
   */
  length_mm: number | null;
  /**
   * Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on
   * its own, a rack without tubes and a tip box without tips.
   *
   * Measured: Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or
   * loaded assembly mass is available.
   */
  empty_mass_g: number | null;
  /**
   * Distance the fully mounted tip projects below the reference plane of the head identified by Mounted
   * Length Head ID.
   *
   * Measured: Along the tip axis from the specified head datum down to the open end of a fully seated tip.
   * Leave unset if the head or datum is unknown.
   *
   * Not the overall length of the loose tip.
   */
  mounted_length_mm: number | null;
  /**
   * Identifier of the pipetting head whose mounting datum applies to Mounted Length. Other compatible heads
   * may have different mounting depths.
   */
  mounted_length_head_id: string | null;
  /**
   * Outside diameter of the tip at its wide end, where it fits on the pipette.
   *
   * Measured: Across the outside of the tip at its wide end.
   *
   * Not the outside diameter at the narrow end, which is Tip Outer Diameter.
   */
  shaft_outer_diameter_mm: number | null;
  /**
   * Inside diameter of the tip at its wide end, where the pipette goes in.
   *
   * Measured: Across the inside of the tip at its wide end.
   *
   * Not the size of the opening liquid passes through, which is Tip Inner Diameter.
   */
  shaft_inner_diameter_mm: number | null;
  /**
   * Outside diameter of the tip at its narrow end, the part that enters a well.
   *
   * Measured: Across the outside of the tip at its narrow open end.
   *
   * Not the outside diameter at the wide end, which is Shaft Outer Diameter.
   */
  tip_outer_diameter_mm: number | null;
  /**
   * Inside diameter of the opening that liquid passes through. Also called the orifice or bore.
   *
   * Measured: Across the inside of the tip at its narrow open end.
   *
   * Not the inside diameter at the wide end, which is Shaft Inner Diameter.
   */
  tip_inner_diameter_mm: number | null;
  /**
   * Whether the tip contains a filter that keeps liquid and aerosols out of the pipette. Also called a
   * barrier tip.
   */
  has_filter: boolean | null;
  /**
   * Material of the filter, such as polyethylene. Empty when there is no filter.
   */
  filter_material: string;
  /**
   * Whether the inside of the tip is made or treated so that less liquid sticks to it.
   */
  low_retention: boolean | null;
  /**
   * Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later.
   */
  sterile: boolean | null;
  /**
   * Whether the tip conducts electricity, which lets the pipette detect the liquid surface by capacitance.
   * Conductive tips are usually black.
   */
  is_conductive: boolean | null;
  /**
   * General shape of the tip.
   */
  tip_type: TipType | null;
  /**
   * Pipetting heads or channels the tip fits, such as 1000_uL_channel or 96_multiprobe_head. An empty list
   * means no information, not that nothing fits.
   */
  pipetting_channel_compat: string[];
  /**
   * Liquid handlers the tip is made for, such as microlab_star. An empty list means no information, not that
   * nothing fits.
   */
  platform_compat: string[];
  /**
   * Contaminants the manufacturer certifies the tip free of, such as dnase_free or pyrogen_free. An empty
   * list means none are stated.
   */
  purity_certifications: string[];
  /**
   * Material of the tip, such as polypropylene. Excludes the filter.
   */
  material: string;
  /**
   * Color of the tip body as sold, such as clear or black. Black usually means a conductive tip.
   */
  color: string;
  /**
   * Revision assigned to this catalog definition independently of the schema package version. Preserve the
   * original revision text.
   */
  definition_revision: string | null;
  /**
   * Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any
   * leading zeros.
   */
  source_revision: string | null;
  /**
   * Whether the manufacturer itself has confirmed the values in this definition. False means the values were
   * transcribed or measured by someone else; it does not mean they are wrong.
   *
   * Not a statement about the product's own quality certificates.
   */
  manufacturer_certified: boolean;
  /**
   * Web address of the manufacturer's data sheet, drawing or product page that the values came from.
   */
  data_sheet_url: string | null;
  /**
   * Web address of a 3D model of the labware, such as a STEP or GLB file.
   */
  model_url: string | null;
}

/**
 * A rigid cover for a plate, tube rack or tip box, including hinged covers. Sealing mats and films are
 * outside this type. Measure a detached lid open side down. For a permanently attached lid, leave
 * measurements that require a loose lid unset.
 */
export interface LidDefinition extends LabwareDefinition {
  /**
   * Company that makes the labware, not the distributor that sells it. Empty if unknown.
   */
  manufacturer: string;
  /**
   * The manufacturer's own name for the product, as printed on its catalog page or data sheet.
   */
  product_name: string;
  /**
   * The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
   * get their own definition.
   */
  part_number: string;
  /**
   * Short description of the intended format, such as 96 Well Plate Lid. Use compatible_lid_names on each
   * item to record known fits.
   */
  labware_format: string;
  /**
   * Primary attachment design of the lid. Use hinged if it pivots, even when it also locks. For a tube rack,
   * record whether the reference lid actually locks on that rack in has_lidlock.
   */
  lid_type: LidType | null;
  /**
   * Maximum outside span of the lid along X, parallel to the long side of the item it covers.
   *
   * Measured: Measure between the leftmost and rightmost surfaces, including any projecting tabs or hinge
   * parts.
   */
  length_mm: number | null;
  /**
   * Maximum outside span of the lid along Y, parallel to the short side of the item it covers.
   *
   * Measured: Measure between the backmost and frontmost surfaces, including any projecting tabs or hinge
   * parts.
   */
  width_mm: number | null;
  /**
   * Overall height of the lid resting on its own, including any raised stacking rim.
   *
   * Measured: Place the lid open side down and measure vertically from its resting plane to its highest
   * point.
   *
   * Not the height of the covered item or the height the lid adds when seated.
   */
  height_mm: number | null;
  /**
   * Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on
   * its own, a rack without tubes and a tip box without tips.
   *
   * Measured: Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or
   * loaded assembly mass is available.
   */
  empty_mass_g: number | null;
  /**
   * Clear span along X inside the lower opening that fits over the covered item.
   *
   * Measured: Measure between the inside faces of the left and right walls at the lower rim, midway between
   * the front and back.
   */
  inner_length_mm: number | null;
  /**
   * Clear span along Y inside the lower opening that fits over the covered item.
   *
   * Measured: Measure between the inside faces of the back and front walls at the lower rim, midway between
   * the left and right ends.
   */
  inner_width_mm: number | null;
  /**
   * Depth of the cavity inside the lid at the center of its opening. Internal features elsewhere can reduce
   * local clearance.
   *
   * Measured: Measure vertically from the plane of the lower opening to the inner face of the roof at the
   * center of the lid.
   */
  inner_depth_mm: number | null;
  /**
   * Height each additional identical lid adds to a stack of loose lids. Leave unset if the lids cannot be
   * stacked separately.
   *
   * Measured: Measure vertically from the resting plane of one lid to that of the next lid stacked directly
   * on it, both open side down.
   *
   * Not the pitch of a stack of covered plates.
   */
  stack_pitch_mm: number | null;
  /**
   * Height of the gripper pad centers when picking up the lid on its own. Leave unset if the lid cannot be
   * handled separately.
   *
   * Measured: Rest the detached lid open side down. Measure vertically from its resting plane to the center
   * of the gripper pads on the side walls.
   *
   * Not the grip height of a seated lid. That measurement is default_lid_grip_offset_mm on the plate.
   */
  default_grip_offset_mm: number | null;
  /**
   * Whether the lid's back left corner is chamfered. Viewed from above with the lid seated, this corner is
   * over A1.
   */
  nw_corner_notch: boolean | null;
  /**
   * Whether the lid's back right corner is chamfered. Viewed from above with the lid seated, this corner is
   * over the last column of row A.
   */
  ne_corner_notch: boolean | null;
  /**
   * Whether the lid's front left corner is chamfered. Viewed from above with the lid seated, this corner is
   * over column 1 of the last row.
   */
  sw_corner_notch: boolean | null;
  /**
   * Whether the lid's front right corner is chamfered. Viewed from above with the lid seated, this corner is
   * over the last column of the last row.
   */
  se_corner_notch: boolean | null;
  /**
   * How far down the lid's corner chamfers extend. A full-height chamfer reaches the resting plane and has
   * the same depth as the lid's height.
   *
   * Measured: Measure vertically from the highest point of the lid to the lower end of the chamfer. Use 0 for
   * a lid with no corner notches. Leave unset if depths differ or are unknown.
   *
   * Not the horizontal distance cut away from the corner.
   */
  notch_depth_mm: number | null;
  /**
   * Primary material of the lid body, such as polystyrene or polypropylene.
   */
  material: string;
  /**
   * Color of the lid body as sold, such as clear or black.
   */
  color: string;
  /**
   * Whether the lid is designed to allow gas exchange through vents or intentional gaps when seated.
   */
  vented: boolean | null;
  /**
   * Whether the underside has individual rings aligned with the wells to guide condensation.
   */
  has_condensation_rings: boolean | null;
  /**
   * Whether the manufacturer supplies the lid sterile.
   */
  sterile: boolean | null;
  /**
   * Whether the manufacturer specifies that the lid can be autoclaved.
   */
  is_autoclavable: boolean | null;
  /**
   * Revision assigned to this catalog definition independently of the schema package version. Preserve the
   * original revision text.
   */
  definition_revision: string | null;
  /**
   * Revision or issue date printed on the source drawing or data sheet. Keep the original text, including any
   * leading zeros.
   */
  source_revision: string | null;
  /**
   * Whether the manufacturer itself has confirmed the values in this definition. False means the values were
   * transcribed or measured by someone else; it does not mean they are wrong.
   *
   * Not a statement about the product's own quality certificates.
   */
  manufacturer_certified: boolean;
  /**
   * Web address of the manufacturer's data sheet, drawing or product page that the values came from.
   */
  data_sheet_url: string | null;
  /**
   * Web address of a 3D model of the labware, such as a STEP or GLB file.
   */
  model_url: string | null;
}

/**
 * The definition for each labware type's slug.
 */
export interface DefinitionByType {
  plate: PlateDefinition;
  tube: TubeDefinition;
  tube_rack: TubeRackDefinition;
  pipette_tip_box: PipetteTipBoxDefinition;
  pipette_tip: PipetteTipDefinition;
  lid: LidDefinition;
}

/**
 * The slug of a labware type.
 */
export type LabwareTypeSlug = keyof DefinitionByType;
