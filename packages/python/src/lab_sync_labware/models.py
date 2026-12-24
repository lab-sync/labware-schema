"""The five labware definitions as Pydantic models.

Generated from schema/ by `python -m generator build`. Do not edit.
"""

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field

from lab_sync_labware.values import Number
from lab_sync_labware.values import WholeNumber
from lab_sync_labware.values import YesNo


class LabwareDefinition(BaseModel):
    """What every labware definition has. A field the schema does not know is kept, not refused."""

    model_config = ConfigDict(extra="allow", use_attribute_docstrings=True, protected_namespaces=())

    name: str
    """Unique identifier of the definition, usually the manufacturer and part number in lowercase, such as
    corning_3342. Other records refer to the labware by this name.
    """

    description: str = ""
    """Free text about the labware: what it is for, which part numbers it covers, and where its numbers came
    from.
    """


class PlateDefinition(LabwareDefinition):
    """A plate or reservoir: one or more wells in a single molded part, usually on the standard footprint."""

    manufacturer: str = ""
    """Company that makes the labware, not the distributor that sells it. Empty if unknown."""

    product_name: str = ""
    """The manufacturer's own name for the product, as printed on its catalog page or data sheet."""

    part_number: str = ""
    """The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
    get their own definition.
    """

    labware_format: str = ""
    """Short name for the kind of plate, normally the well count followed by the type: "96 Well Plate", "96 Deep
    Well Plate", "Reservoir 12 Cavity".
    """

    length_mm: Number | None = None
    """Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm
    on standard-footprint labware.

    Measured: Horizontally between the left and right outside edges of the base, at the resting plane. No lid.

    Not the length of the narrower body above the skirt.

    Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
    """

    width_mm: Number | None = None
    """Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on
    standard-footprint labware.

    Measured: Horizontally between the back (row A side) and front outside edges of the base, at the resting
    plane. No lid.

    Not the width of the narrower body above the skirt.

    Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
    """

    height_mm: Number | None = None
    """Overall height of the plate without a lid. Includes well chimneys and a perimeter chimney if the plate has
    them.

    Measured: Vertically from the resting plane up to the highest point of the plate. No lid, seal or
    contents.

    Not the height one plate adds to a stack, which is Stack Height.

    Standard: ANSI/SLAS 2-2004, section 4.1.1.2 (overall plate height).
    """

    skirt_height_mm: Number | None = None
    """Height of the skirt, the wider rim around the base of the plate. ANSI/SLAS calls the skirt the bottom
    outside flange. 0 on a plate with no skirt.

    Measured: Vertically from the resting plane up to the top edge of the skirt, where the outside wall steps
    inward.

    Not the gap under the wells, which is Plate Bottom Height.

    Standard: ANSI/SLAS 3-2004 (flange height).
    """

    lidded_height_mm: Number | None = None
    """Overall height of the plate with its lid fully seated.

    Measured: Vertically from the resting plane up to the highest point of the lid, with the lid resting on
    the plate.

    Not the height of the lid by itself, and not Lidded Stack Height.
    """

    plate_bottom_height_mm: Number | None = None
    """Gap under the wells: how far the outside of the well bottoms sits above the surface the plate rests on.
    Also called external clearance to the plate bottom.

    Measured: Vertically from the resting plane up to the lowest outside surface of the well bottoms. Plate
    empty, no lid.

    Not the height of the floor inside the well (well bottom elevation), which also includes Well Bottom
    Thickness.

    Standard: ANSI/SLAS 2-2004, section 4.1.3 (external clearance to the plate bottom).
    """

    skirt_type: str = "skirted"
    """How much of a skirt surrounds the base of the plate. This decides how the plate sits in a nest and whether
    a robot can grip it. Mostly relevant to PCR plates; other plates are normally skirted.
    """

    top_of_skirt_length_mm: Number | None = None
    """Outside length of the skirt at its top edge. Slightly less than Length because molded walls lean inward.

    Measured: Horizontally along X between the left and right outside faces of the skirt, at the height of the
    top of the skirt.

    Not the length of the body just above the skirt, which is Above Skirt Length.
    """

    top_of_skirt_width_mm: Number | None = None
    """Outside width of the skirt at its top edge. Slightly less than Width because molded walls lean inward.

    Measured: Horizontally along Y between the back and front outside faces of the skirt, at the height of the
    top of the skirt.

    Not the width of the body just above the skirt, which is Above Skirt Width.
    """

    above_skirt_length_mm: Number | None = None
    """Outside length of the plate body where it rises from the skirt, after the wall has stepped inward.

    Measured: Horizontally along X between the left and right outside faces of the body, just above the top of
    the skirt.

    Not the length of the skirt itself, which is Top of Skirt Length.
    """

    above_skirt_width_mm: Number | None = None
    """Outside width of the plate body where it rises from the skirt, after the wall has stepped inward.

    Measured: Horizontally along Y between the back and front outside faces of the body, just above the top of
    the skirt.

    Not the width of the skirt itself, which is Top of Skirt Width.
    """

    top_of_plate_length_mm: Number | None = None
    """Outside length of the plate body at its top face. This is the part a lid, or the plate stacked above, fits
    around.

    Measured: Horizontally along X between the left and right outside faces of the body, at its top edge. No
    lid.
    """

    top_of_plate_width_mm: Number | None = None
    """Outside width of the plate body at its top face. This is the part a lid, or the plate stacked above, fits
    around.

    Measured: Horizontally along Y between the back and front outside faces of the body, at its top edge. No
    lid.
    """

    rows: WholeNumber | None = None
    """Number of rows of wells. Rows are lettered from the back (A, B, C, ...) and run left to right."""

    columns: WholeNumber | None = None
    """Number of columns of wells. Columns are numbered from the left (1, 2, 3, ...) and run back to front."""

    a1_center_x_mm: Number | None = None
    """How far the center of well A1 is from the left edge of the footprint. A1 is at the back left when viewed
    from above.

    Measured: Horizontally along X from the left outside edge of the footprint to the center of well A1.

    Not measured from the edge of the narrower body above the skirt, and not from the center of the labware.

    Standard: ANSI/SLAS 4-2004 (well column position).
    """

    a1_center_y_mm: Number | None = None
    """How far the center of well A1 is from the back edge of the footprint, the edge nearest row A.

    Measured: Horizontally along Y from the back outside edge of the footprint to the center of well A1.

    Not measured from the front edge, as software with its origin at the front left would do.

    Standard: ANSI/SLAS 4-2004 (well row position).
    """

    row_pitch_mm: Number | None = None
    """Spacing between neighboring rows of wells, such as A and B. On a reservoir with a single cavity, the
    spacing of the pyramids or troughs in its floor along Y instead.

    Measured: Horizontally along Y from the center of a well in one row to the center of the well in the same
    column of the next row. 0 when there is only one row and no floor pattern along Y.

    Not the gap between the walls of two wells, and not the spacing within a row, which is Column Pitch.

    Standard: ANSI/SLAS 4-2004 (well row position).
    """

    column_pitch_mm: Number | None = None
    """Spacing between neighboring columns of wells, such as 1 and 2. On a reservoir with a single cavity, the
    spacing of the pyramids or troughs in its floor along X instead.

    Measured: Horizontally along X from the center of a well in one column to the center of the well in the
    same row of the next column. 0 when there is only one column and no floor pattern along X.

    Not the gap between the walls of two wells, and not the spacing within a column, which is Row Pitch.

    Standard: ANSI/SLAS 4-2004 (well column position).
    """

    max_well_volume_ul: Number | None = None
    """Total volume one well holds when filled to the brim. Also called total well volume or full capacity.

    Measured: Liquid level with the well opening, with a flat surface. Where only a smaller recommended
    maximum is published, leave this unset and note the published figure in the description.

    Not the working volume, which is the smaller amount recommended for use.
    """

    well_shape: str | None = None
    """Shape of the well opening seen from above."""

    well_length_mm: Number | None = None
    """Inside size of the well opening along X. The diameter of a circular well; the corner-to-corner distance of
    a diamond well.

    Measured: Horizontally along X between the inside walls of the well, at the well opening.

    Not the size at the bottom of the well, which is smaller when the walls taper.
    """

    well_width_mm: Number | None = None
    """Inside size of the well opening along Y. The same as Well Length on circular, square and diamond wells.

    Measured: Horizontally along Y between the inside walls of the well, at the well opening.

    Not the size at the bottom of the well, which is smaller when the walls taper.
    """

    well_depth_mm: Number | None = None
    """Full inside depth of the well, down to its deepest point.

    Measured: Vertically from the well opening down to the lowest point inside the well. Where wells have
    chimneys, the opening is the rim of the chimney.

    Not the height of the plate minus the gap underneath, which also includes Well Bottom Thickness.

    Standard: ANSI/SLAS 6-2012, section 3.9 (well depth).
    """

    well_bottom_shape: str | None = None
    """Shape of the inside bottom of the well. Several names mean the same geometry; each value's definition says
    which.
    """

    well_bottom_edge_length_mm: Number | None = None
    """Inside size of the well along X at the level where the shaped bottom begins. On a flat well, the size of
    the flat floor.

    Measured: Horizontally along X between the inside walls, at Well Bottom Edge Depth. Measured to the sharp
    corner, ignoring any small fillet.

    Not the size of the opening, which is Well Length.

    Standard: ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).
    """

    well_bottom_edge_width_mm: Number | None = None
    """Inside size of the well along Y at the level where the shaped bottom begins. On a flat well, the size of
    the flat floor.

    Measured: Horizontally along Y between the inside walls, at Well Bottom Edge Depth. Measured to the sharp
    corner, ignoring any small fillet.

    Not the size of the opening, which is Well Width.

    Standard: ANSI/SLAS 6-2012, section 3.11 (well bottom width, flat wells).
    """

    well_bottom_edge_depth_mm: Number | None = None
    """Depth at which the straight part of the well ends and the cone, dome or pyramid begins. Equal to Well
    Depth on a flat well, and less on every other shape.

    Measured: Vertically from the well opening down to the level where the wall turns into the shaped bottom.

    Not the height of the shaped bottom itself (that is Well Depth minus this value), and not the gap under
    the plate.
    """

    well_bottom_thickness_um: Number | None = None
    """Thickness of the material forming the bottom of the well. Given in micrometers, not millimeters: 0.19 mm
    is 190.

    Measured: Vertically through the bottom, from the inside surface at the lowest point of the well to the
    outside surface below it. The average over the plate where the source gives one.

    Not Plate Bottom Height, which is the air gap below this material.

    Standard: ANSI/SLAS 6-2012, section 3.10 (bottom thickness).
    """

    plate_material: str = ""
    """Material of the plate body, such as polystyrene or polypropylene. Use the well bottom fields for a bottom
    made of something else.
    """

    plate_color: str = ""
    """Color of the plate body, such as clear, black, white or natural."""

    well_bottom_material: str = ""
    """Material of the well bottoms, such as glass, film or the same plastic as the body."""

    well_bottom_color: str = ""
    """Color of the well bottoms. "clear" on a black or white plate means it can be read from below."""

    stack_height_mm: Number | None = None
    """Height each extra plate adds to a stack of plates without lids. Smaller than Height when plates nest into
    each other. A stack of n plates is Height + (n - 1) x Stack Height.

    Measured: Vertically from the resting plane of one plate to the resting plane of an identical plate
    stacked directly on it. No lids.

    Not the overall height of one plate, and not the height of a whole stack.
    """

    lidded_stack_height_mm: Number | None = None
    """Height each extra plate adds to a stack in which every plate has its lid on. A stack of n lidded plates is
    Lidded Height + (n - 1) x Lidded Stack Height.

    Measured: Vertically from the resting plane of one lidded plate to the resting plane of an identical
    lidded plate stacked directly on it.

    Not the overall height of one lidded plate, which is Lidded Height.
    """

    lid_lift_height_mm: Number | None = None
    """How far a robot should raise the lid straight up when removing it, so that it clears the plate before
    moving sideways.

    Measured: Vertically from the lid's seated position to its position when sideways movement may begin.

    Not the thickness or height of the lid.
    """

    default_grip_offset_mm: Number | None = None
    """Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above
    the surface the item rests on.

    Measured: Vertically from the resting plane up to the vertical center of the gripper pads, with the item
    standing on that plane.

    Not measured to the bottom edge of the gripper pads, and not a sideways shift.
    """

    default_lid_grip_offset_mm: Number | None = None
    """Height at which a robot should grip the lid while it is on the plate: how far the vertical center of the
    gripper pads sits above the surface the plate rests on.

    Measured: Vertically from the plate's resting plane up to the vertical center of the gripper pads, with
    the lid seated on the plate.

    Not measured from the top of the plate or from the bottom of the lid.
    """

    nw_corner_notch: YesNo | None = None
    """Whether the back left corner of the body, the one next to well A1, is cut off at an angle.

    Standard: ANSI/SLAS 3-2004 (chamfers).
    """

    ne_corner_notch: YesNo | None = None
    """Whether the back right corner of the body, next to the last column of row A, is cut off at an angle.

    Standard: ANSI/SLAS 3-2004 (chamfers).
    """

    sw_corner_notch: YesNo | None = None
    """Whether the front left corner of the body, next to column 1 of the last row, is cut off at an angle.

    Standard: ANSI/SLAS 3-2004 (chamfers).
    """

    se_corner_notch: YesNo | None = None
    """Whether the front right corner of the body, next to the last well, is cut off at an angle.

    Standard: ANSI/SLAS 3-2004 (chamfers).
    """

    notch_depth_mm: Number | None = None
    """How far down the corner notches reach. A notch that stops at the skirt has a depth of Height minus Skirt
    Height.

    Measured: Vertically from the highest point of the plate down to the lower end of the notch.

    Not how far the notch cuts in from the corner when seen from above.
    """

    well_chimney_height_mm: Number | None = None
    """Height of the raised collar around each well. The well opening is at the top of the collar. 0 on a plate
    without them.

    Measured: Vertically from the top deck, the flat surface between the wells, up to the rim of the collar.

    Not the wall around the whole plate, which is Plate Chimney Height.
    """

    well_chimney_thickness_mm: Number | None = None
    """Wall thickness of the raised collar around each well.

    Measured: Horizontally from the inside face of the collar to its outside face.
    """

    plate_chimney_height_mm: Number | None = None
    """Height of the raised wall around the outer edge of the plate's top. The top deck sits this far below the
    top of the wall. 0 on a plate without one.

    Measured: Vertically from the top deck, the flat surface between the wells, up to the top of the perimeter
    wall.

    Not the collar around each well, which is Well Chimney Height.
    """

    plate_chimney_thickness_mm: Number | None = None
    """Thickness of the raised wall around the outer edge of the plate's top.

    Measured: Horizontally from the inside face of the wall to its outside face.
    """

    treatment: str | None = None
    """Surface treatment or coating inside the wells, such as "tissue culture treated" or "low binding". "not
    treated" means the source says so.
    """

    sterile: YesNo | None = None
    """Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later."""

    manufacturer_certified: YesNo = False
    """Whether the manufacturer itself has confirmed the values in this definition. False means the values were
    transcribed or measured by someone else; it does not mean they are wrong.

    Not a statement about the product's own quality certificates.
    """

    data_sheet_url: str | None = None
    """Web address of the manufacturer's data sheet, drawing or product page that the values came from."""

    model_url: str | None = None
    """Web address of a 3D model of the labware, such as a STEP or GLB file."""


class TubeDefinition(LabwareDefinition):
    """A single tube, with or without a cap."""

    manufacturer: str = ""
    """Company that makes the labware, not the distributor that sells it. Empty if unknown."""

    product_name: str = ""
    """The manufacturer's own name for the product, as printed on its catalog page or data sheet."""

    part_number: str = ""
    """The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
    get their own definition.
    """

    labware_format: str = ""
    """Short name for the size class of the tube, such as "96 Format" for tubes that fit a 96-position rack or
    "1.5 mL Microcentrifuge".
    """

    height_mm: Number | None = None
    """Height of the tube body without its cap, including any skirt it stands on.

    Measured: Along the tube's axis from its lowest outside point to its rim. Cap removed.

    Not the inside depth of the tube.
    """

    height_with_cap_mm: Number | None = None
    """Height of the tube with its cap fully closed.

    Measured: Along the tube's axis from its lowest outside point to the highest point of the cap.
    """

    outer_diameter_mm: Number | None = None
    """Largest outside diameter of the tube body without its cap.

    Measured: Across the outside of the tube at its widest point, ignoring the cap and any hinge.

    Not the size of the rack hole it fits.
    """

    outer_diameter_with_cap_mm: Number | None = None
    """Largest outside diameter of the closed tube: the wider of the body and the cap. This is the clearance the
    tube needs beside its neighbors.

    Measured: Across the outside at the widest point of the tube or its cap, with the cap closed and ignoring
    any hinge.

    Not the diameter of the cap alone, which is Cap Outer Diameter.
    """

    inner_diameter_mm: Number | None = None
    """Inside diameter of the tube at its opening. Also called the bore.

    Measured: Across the inside of the tube at the rim. Cap removed.
    """

    skirt_height_mm: Number | None = None
    """Height of the skirt at the base of the tube, the ring that lets a round or conical tube stand by itself. 0
    on a tube without one.

    Measured: Along the tube's axis from the lowest edge of the skirt to its top, where it meets the tube
    wall.
    """

    bottom_shape: str | None = None
    """Shape of the inside bottom of the tube. A tube with a skirt can be conical inside and still stand flat."""

    max_volume_ul: Number | None = None
    """Total volume the tube holds when filled to the brim.

    Measured: Liquid level with the rim, cap removed.

    Not the working volume, and not the size in the product name if that is a rounded figure.
    """

    working_volume_ul: Number | None = None
    """Largest volume recommended for use, leaving room for the cap, for mixing or for the liquid to expand when
    frozen.

    Measured: As published by the manufacturer. Leave unset rather than copying Max Volume.

    Not the full capacity, which is Max Volume.
    """

    dead_volume_ul: Number | None = None
    """Volume left in the tube that a pipette cannot recover.

    Measured: As published by the manufacturer. Depends on the tip and the pipetting method.
    """

    thread_type: str = ""
    """Which side of the tube the screw thread is on. The cap screws over an external thread and into an internal
    one.
    """

    has_cap: YesNo | None = None
    """Whether the tube comes with a cap, attached or separate."""

    cap_type: str = ""
    """How the cap closes the tube."""

    cap_height_mm: Number | None = None
    """How much height the closed cap adds to the tube. Height + Cap Height = Height With Cap.

    Measured: Along the tube's axis from the rim of the tube to the highest point of the closed cap.

    Not the full height of the cap by itself, part of which sits over or inside the tube.
    """

    cap_outer_diameter_mm: Number | None = None
    """Outside diameter of the cap by itself.

    Measured: Across the outside of the cap at its widest point, ignoring any hinge or tab.

    Not the widest point of the capped tube, which is Outer Diameter With Cap.
    """

    cap_color: str = ""
    """Color of the cap as sold, such as blue or natural. "assorted" when one part number comes in several
    colors.
    """

    has_2d_barcode: YesNo | None = None
    """Whether the tube carries a 2D code such as Data Matrix, usually on its base."""

    has_1d_barcode: YesNo | None = None
    """Whether the tube carries a linear barcode, usually on its side."""

    has_human_readable_number: YesNo | None = None
    """Whether the tube carries a printed number or text that a person can read."""

    material: str = ""
    """Material of the tube body, such as polypropylene. Excludes the cap."""

    color: str = ""
    """Color of the tube body. Excludes the cap."""

    minimum_temperature_c: Number | None = None
    """Lowest temperature the tube is rated for.

    Measured: As published by the manufacturer, in degrees Celsius, with the cap closed.
    """

    maximum_temperature_c: Number | None = None
    """Highest temperature the tube is rated for.

    Measured: As published by the manufacturer, in degrees Celsius.
    """

    sterile: YesNo | None = None
    """Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later."""

    dnase_rnase_free: YesNo | None = None
    """Whether the manufacturer certifies the tube free of enzymes that break down DNA (DNase) and RNA (RNase)."""

    pcr_inhibitor_free: YesNo | None = None
    """Whether the manufacturer certifies the tube free of substances that inhibit PCR."""

    manufacturer_certified: YesNo = False
    """Whether the manufacturer itself has confirmed the values in this definition. False means the values were
    transcribed or measured by someone else; it does not mean they are wrong.

    Not a statement about the product's own quality certificates.
    """

    data_sheet_url: str | None = None
    """Web address of the manufacturer's data sheet, drawing or product page that the values came from."""

    model_url: str | None = None
    """Web address of a 3D model of the labware, such as a STEP or GLB file."""


class TubeRackDefinition(LabwareDefinition):
    """A rack that holds tubes in a grid. Describes the empty rack; the tubes have their own definitions."""

    manufacturer: str = ""
    """Company that makes the labware, not the distributor that sells it. Empty if unknown."""

    product_name: str = ""
    """The manufacturer's own name for the product, as printed on its catalog page or data sheet."""

    part_number: str = ""
    """The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
    get their own definition.
    """

    labware_format: str = ""
    """Short name for the kind of rack, normally the number of tube positions, such as "96 Format" or "24 Tube
    Rack".
    """

    length_mm: Number | None = None
    """Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm
    on standard-footprint labware.

    Measured: Horizontally between the left and right outside edges of the base, at the resting plane. No lid.

    Not the length of the narrower body above the skirt.

    Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
    """

    width_mm: Number | None = None
    """Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on
    standard-footprint labware.

    Measured: Horizontally between the back (row A side) and front outside edges of the base, at the resting
    plane. No lid.

    Not the width of the narrower body above the skirt.

    Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
    """

    height_mm: Number | None = None
    """Height of the rack body by itself, without tubes or a lid.

    Measured: Vertically from the resting plane up to the highest point of the rack. No lid and no tubes.

    Not the height with tubes in place, which is Height plus Tube Protrusion.
    """

    skirt_height_mm: Number | None = None
    """Height of the skirt, the wider rim around the base of the rack.

    Measured: Vertically from the resting plane up to the top edge of the skirt, where the outside wall steps
    inward.

    Standard: ANSI/SLAS 3-2004 (flange height).
    """

    stack_height_mm: Number | None = None
    """Height each extra rack adds to a stack of racks without lids. A stack of n racks is Height + (n - 1) x
    Stack Height.

    Measured: Vertically from the resting plane of one rack to the resting plane of an identical rack stacked
    directly on it. No lids or tubes.

    Not the overall height of one rack, and not the height of a whole stack.
    """

    lidded_height_mm: Number | None = None
    """Overall height of the rack with its lid fully seated.

    Measured: Vertically from the resting plane up to the highest point of the lid, with the lid closed on the
    rack.

    Not the height of the lid by itself.
    """

    rows: WholeNumber | None = None
    """Number of rows of tube positions. Rows are lettered from the back (A, B, C, ...) and run left to right."""

    columns: WholeNumber | None = None
    """Number of columns of tube positions. Columns are numbered from the left (1, 2, 3, ...) and run back to
    front.
    """

    a1_center_x_mm: Number | None = None
    """How far the center of tube position A1 is from the left edge of the footprint. A1 is at the back left when
    viewed from above.

    Measured: Horizontally along X from the left outside edge of the footprint to the center of tube position
    A1.

    Not measured from the edge of the narrower body above the skirt, and not from the center of the labware.

    Standard: ANSI/SLAS 4-2004 (well column position).
    """

    a1_center_y_mm: Number | None = None
    """How far the center of tube position A1 is from the back edge of the footprint, the edge nearest row A.

    Measured: Horizontally along Y from the back outside edge of the footprint to the center of tube position
    A1.

    Not measured from the front edge, as software with its origin at the front left would do.

    Standard: ANSI/SLAS 4-2004 (well row position).
    """

    row_pitch_mm: Number | None = None
    """Spacing between neighboring rows, such as A and B.

    Measured: Horizontally along Y from the center of a tube position in one row to the center of the tube
    position in the same column of the next row. 0 when there is only one row.

    Not the gap between the walls of two tube positions, and not the spacing within a row, which is Column
    Pitch.

    Standard: ANSI/SLAS 4-2004 (well row position).
    """

    column_pitch_mm: Number | None = None
    """Spacing between neighboring columns, such as 1 and 2.

    Measured: Horizontally along X from the center of a tube position in one column to the center of the tube
    position in the same row of the next column. 0 when there is only one column.

    Not the gap between the walls of two tube positions, and not the spacing within a column, which is Row
    Pitch.

    Standard: ANSI/SLAS 4-2004 (well column position).
    """

    hole_diameter_mm: Number | None = None
    """Inside size of the hole each tube sits in. For a square hole, the distance between opposite walls.

    Measured: Horizontally across the inside of the hole at its opening.

    Not the diameter of the tube, which is a little smaller.
    """

    hole_depth_mm: Number | None = None
    """How deep a tube can sit in the rack.

    Measured: Vertically from the opening of the hole down to the surface that supports the tube.

    Not the overall height of the rack.
    """

    tube_protrusion_mm: Number | None = None
    """How far a seated tube stands above the rack, for the tube named in Compatible Tube.

    Measured: Vertically from the top of the rack up to the highest point of the closed cap, with the tube
    fully seated. No lid.

    Not the whole height of the tube, part of which sits inside the rack.
    """

    compatible_tube_name: str = ""
    """A tube the rack is made for, by the tube's name in the catalog or the manufacturer's description of it."""

    rack_material: str = ""
    """Material of the rack body, such as polypropylene or polycarbonate."""

    rack_color: str = ""
    """Color of the rack body as sold, such as clear, black or white. Excludes the lid."""

    rack_style: str = ""
    """The manufacturer's name for how the rack is built, such as Azenta's HighBase and LowBase."""

    has_open_bottom: YesNo | None = None
    """Whether the tube positions are open underneath, so that codes on the tube bases can be read from below
    without lifting the tubes.
    """

    has_lid: YesNo | None = None
    """Whether the rack comes with a lid."""

    has_twistlock: YesNo | None = None
    """Whether the rack stops tubes from turning, so that screw caps can be removed and replaced without holding
    the tubes.
    """

    has_tubelock: YesNo | None = None
    """Whether the rack holds tubes in place so that they do not lift or fall out when the rack is moved or
    turned over.
    """

    has_lidlock: YesNo | None = None
    """Whether the lid locks onto the rack instead of only resting on it."""

    has_rack_2d_barcode: YesNo | None = None
    """Whether the rack itself, not its tubes, carries a 2D code such as Data Matrix."""

    has_rack_1d_barcode: YesNo | None = None
    """Whether the rack itself, not its tubes, carries a linear barcode."""

    default_grip_offset_mm: Number | None = None
    """Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above
    the surface the item rests on.

    Measured: Vertically from the resting plane up to the vertical center of the gripper pads, with the item
    standing on that plane.

    Not measured to the bottom edge of the gripper pads, and not a sideways shift.
    """

    manufacturer_certified: YesNo = False
    """Whether the manufacturer itself has confirmed the values in this definition. False means the values were
    transcribed or measured by someone else; it does not mean they are wrong.

    Not a statement about the product's own quality certificates.
    """

    data_sheet_url: str | None = None
    """Web address of the manufacturer's data sheet, drawing or product page that the values came from."""

    model_url: str | None = None
    """Web address of a 3D model of the labware, such as a STEP or GLB file."""


class PipetteTipBoxDefinition(LabwareDefinition):
    """A box or stack of pipette tips. Describes the box with its tips; the tip has its own definition."""

    manufacturer: str = ""
    """Company that makes the labware, not the distributor that sells it. Empty if unknown."""

    product_name: str = ""
    """The manufacturer's own name for the product, as printed on its catalog page or data sheet."""

    part_number: str = ""
    """The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
    get their own definition.
    """

    labware_format: str = ""
    """Short name for the kind of box, normally the number of tips, such as "96 Tip Box"."""

    container_format: str | None = None
    """How the tips are packed: each in its own hole, or nested inside one another in several layers."""

    length_mm: Number | None = None
    """Outside length of the base footprint, along the direction in which column numbers increase (X). 127.76 mm
    on standard-footprint labware.

    Measured: Horizontally between the left and right outside edges of the base, at the resting plane. No lid.

    Not the length of the narrower body above the skirt.

    Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint length).
    """

    width_mm: Number | None = None
    """Outside width of the base footprint, along the direction in which row letters advance (Y). 85.48 mm on
    standard-footprint labware.

    Measured: Horizontally between the back (row A side) and front outside edges of the base, at the resting
    plane. No lid.

    Not the width of the narrower body above the skirt.

    Standard: ANSI/SLAS 1-2004, section 4.1.1 (footprint width).
    """

    box_height_mm: Number | None = None
    """Height of the box up to the deck, the perforated surface the tips hang in.

    Measured: Vertically from the resting plane up to the top of the deck. No lid.

    Not the overall height, which also includes the part of the tips above the deck.
    """

    height_mm: Number | None = None
    """Overall height of the box without its lid and with a full set of tips. Box Height + Tip Protrusion =
    Height.

    Measured: Vertically from the resting plane up to the top of the seated tips. No lid.

    Not the height of the box without tips, which is Box Height.
    """

    lidded_height_mm: Number | None = None
    """Overall height of the box with its lid closed.

    Measured: Vertically from the resting plane up to the highest point of the closed lid.

    Not the height of the lid by itself.
    """

    skirt_height_mm: Number | None = None
    """Height of the skirt, the wider rim around the base of the box.

    Measured: Vertically from the resting plane up to the top edge of the skirt, where the outside wall steps
    inward.

    Standard: ANSI/SLAS 3-2004 (flange height).
    """

    stack_height_mm: Number | None = None
    """Height each extra box adds to a stack of boxes without lids. Smaller than Height, because the tips reach
    up into the box above. A stack of n boxes is Height + (n - 1) x Stack Height.

    Measured: Vertically from the resting plane of one box to the resting plane of an identical box stacked
    directly on it. No lids.

    Not the overall height of one box, and not the height of a whole stack.
    """

    rows: WholeNumber | None = None
    """Number of rows of tip positions. Rows are lettered from the back (A, B, C, ...) and run left to right."""

    columns: WholeNumber | None = None
    """Number of columns of tip positions. Columns are numbered from the left (1, 2, 3, ...) and run back to
    front.
    """

    a1_center_x_mm: Number | None = None
    """How far the center of tip position A1 is from the left edge of the footprint. A1 is at the back left when
    viewed from above.

    Measured: Horizontally along X from the left outside edge of the footprint to the center of tip position
    A1.

    Not measured from the edge of the narrower body above the skirt, and not from the center of the labware.

    Standard: ANSI/SLAS 4-2004 (well column position).
    """

    a1_center_y_mm: Number | None = None
    """How far the center of tip position A1 is from the back edge of the footprint, the edge nearest row A.

    Measured: Horizontally along Y from the back outside edge of the footprint to the center of tip position
    A1.

    Not measured from the front edge, as software with its origin at the front left would do.

    Standard: ANSI/SLAS 4-2004 (well row position).
    """

    row_pitch_mm: Number | None = None
    """Spacing between neighboring rows, such as A and B.

    Measured: Horizontally along Y from the center of a tip position in one row to the center of the tip
    position in the same column of the next row. 0 when there is only one row.

    Not the gap between the walls of two tip positions, and not the spacing within a row, which is Column
    Pitch.

    Standard: ANSI/SLAS 4-2004 (well row position).
    """

    column_pitch_mm: Number | None = None
    """Spacing between neighboring columns, such as 1 and 2.

    Measured: Horizontally along X from the center of a tip position in one column to the center of the tip
    position in the same row of the next column. 0 when there is only one column.

    Not the gap between the walls of two tip positions, and not the spacing within a column, which is Row
    Pitch.

    Standard: ANSI/SLAS 4-2004 (well column position).
    """

    hole_diameter_mm: Number | None = None
    """Diameter of the holes in the deck that the tips hang in.

    Measured: Horizontally across the inside of the hole at the top of the deck.

    Not the diameter of the tip.
    """

    hole_depth_mm: Number | None = None
    """Room for a tip below the deck.

    Measured: Vertically from the top of the deck down to the first surface below the hole.

    Not the thickness of the deck, and not the length of the tip.
    """

    tip_protrusion_mm: Number | None = None
    """How far seated tips stand up above the deck.

    Measured: Vertically from the top of the deck up to the wide end of a seated tip.

    Not how far the tips hang below the deck.
    """

    compatible_tip_name: str = ""
    """The tip the box holds, by the tip's name in the catalog or its part number."""

    box_material: str = ""
    """Material of the box, such as polypropylene."""

    box_color: str = ""
    """Color of the box body as sold, such as clear or blue. Excludes the lid and the tips."""

    has_lid: YesNo | None = None
    """Whether the box comes with a lid."""

    is_filtered: YesNo | None = None
    """Whether the tips in the box have filters."""

    is_pre_sterile: YesNo | None = None
    """Whether the box of tips is sold sterile."""

    is_autoclavable: YesNo | None = None
    """Whether the box and its tips can be sterilized in an autoclave."""

    is_ansi_slas: YesNo | None = None
    """Whether the base of the box has the standard 127.76 x 85.48 mm footprint, so it fits a standard nest.

    Standard: ANSI/SLAS 1-2004.
    """

    pipetting_channel_compat: list[str] = Field(default_factory=list)
    """Pipetting heads or channels the tips fit, such as 1000_uL_channel or 96_multiprobe_head. An empty list
    means no information, not that nothing fits.
    """

    platform_compat: list[str] = Field(default_factory=list)
    """Liquid handlers the tips are made for, such as microlab_star. An empty list means no information, not that
    nothing fits.
    """

    default_grip_offset_mm: Number | None = None
    """Height at which a robot should grip the item: how far the vertical center of the gripper pads sits above
    the surface the item rests on.

    Measured: Vertically from the resting plane up to the vertical center of the gripper pads, with the item
    standing on that plane.

    Not measured to the bottom edge of the gripper pads, and not a sideways shift.
    """

    manufacturer_certified: YesNo = False
    """Whether the manufacturer itself has confirmed the values in this definition. False means the values were
    transcribed or measured by someone else; it does not mean they are wrong.

    Not a statement about the product's own quality certificates.
    """

    data_sheet_url: str | None = None
    """Web address of the manufacturer's data sheet, drawing or product page that the values came from."""

    model_url: str | None = None
    """Web address of a 3D model of the labware, such as a STEP or GLB file."""


class PipetteTipDefinition(LabwareDefinition):
    """A single disposable pipette tip."""

    manufacturer: str = ""
    """Company that makes the labware, not the distributor that sells it. Empty if unknown."""

    product_name: str = ""
    """The manufacturer's own name for the product, as printed on its catalog page or data sheet."""

    part_number: str = ""
    """The manufacturer's catalog or order number (SKU) for exactly this item. Variants with different geometry
    get their own definition.
    """

    volume_ul: Number | None = None
    """Total volume the tip holds when filled completely. A filter tip is full when liquid reaches the filter.

    Measured: From the open end of the tip up to the filter, or up to the end of the pipette when there is no
    filter.

    Not the size printed on the box if that is rounded: a "1000 uL" tip may hold 1070 uL.
    """

    working_volume_ul: Number | None = None
    """Largest volume recommended for use. Smaller than Volume where the manufacturer leaves an air gap below the
    filter or pipette.

    Measured: As published by the manufacturer. Leave unset rather than copying Volume.

    Not the full capacity, which is Volume.
    """

    dead_volume_ul: Number | None = None
    """Volume left in the tip after it has been emptied as far as it can be.

    Measured: As published by the manufacturer. Depends on the pipetting method.
    """

    length_mm: Number | None = None
    """Overall length of the tip by itself.

    Measured: Along the tip's axis from the wide end that fits on the pipette to the narrow open end. Not
    mounted.

    Not the length that sticks out once the tip is on a pipette, which is shorter.
    """

    shaft_outer_diameter_mm: Number | None = None
    """Outside diameter of the tip at its wide end, where it fits on the pipette.

    Measured: Across the outside of the tip at its wide end.

    Not the outside diameter at the narrow end, which is Tip Outer Diameter.
    """

    shaft_inner_diameter_mm: Number | None = None
    """Inside diameter of the tip at its wide end, where the pipette goes in.

    Measured: Across the inside of the tip at its wide end.

    Not the size of the opening liquid passes through, which is Tip Inner Diameter.
    """

    tip_outer_diameter_mm: Number | None = None
    """Outside diameter of the tip at its narrow end, the part that enters a well.

    Measured: Across the outside of the tip at its narrow open end.

    Not the outside diameter at the wide end, which is Shaft Outer Diameter.
    """

    tip_inner_diameter_mm: Number | None = None
    """Inside diameter of the opening that liquid passes through. Also called the orifice or bore.

    Measured: Across the inside of the tip at its narrow open end.

    Not the inside diameter at the wide end, which is Shaft Inner Diameter.
    """

    has_filter: YesNo | None = None
    """Whether the tip contains a filter that keeps liquid and aerosols out of the pipette. Also called a barrier
    tip.
    """

    filter_material: str = ""
    """Material of the filter, such as polyethylene. Empty when there is no filter."""

    low_retention: YesNo | None = None
    """Whether the inside of the tip is made or treated so that less liquid sticks to it."""

    sterile: YesNo | None = None
    """Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later."""

    is_conductive: YesNo | None = None
    """Whether the tip conducts electricity, which lets the pipette detect the liquid surface by capacitance.
    Conductive tips are usually black.
    """

    tip_type: str | None = None
    """General shape of the tip."""

    pipetting_channel_compat: list[str] = Field(default_factory=list)
    """Pipetting heads or channels the tip fits, such as 1000_uL_channel or 96_multiprobe_head. An empty list
    means no information, not that nothing fits.
    """

    platform_compat: list[str] = Field(default_factory=list)
    """Liquid handlers the tip is made for, such as microlab_star. An empty list means no information, not that
    nothing fits.
    """

    purity_certifications: list[str] = Field(default_factory=list)
    """Contaminants the manufacturer certifies the tip free of, such as dnase_free or pyrogen_free. An empty list
    means none are stated.
    """

    material: str = ""
    """Material of the tip, such as polypropylene. Excludes the filter."""

    color: str = ""
    """Color of the tip body as sold, such as clear or black. Black usually means a conductive tip."""

    manufacturer_certified: YesNo = False
    """Whether the manufacturer itself has confirmed the values in this definition. False means the values were
    transcribed or measured by someone else; it does not mean they are wrong.

    Not a statement about the product's own quality certificates.
    """

    data_sheet_url: str | None = None
    """Web address of the manufacturer's data sheet, drawing or product page that the values came from."""

    model_url: str | None = None
    """Web address of a 3D model of the labware, such as a STEP or GLB file."""


DEFINITION_BY_TYPE: dict[str, type[LabwareDefinition]] = {"plate": PlateDefinition, "tube": TubeDefinition, "tube_rack": TubeRackDefinition, "pipette_tip_box": PipetteTipBoxDefinition, "pipette_tip": PipetteTipDefinition}
"""The model for each labware type's slug."""
