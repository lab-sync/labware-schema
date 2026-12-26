<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Reference points

The planes, edges and centers that measurements run between. Viewed from above, A1 is at the back left: X runs right as column numbers increase, Y runs from the back (row A) to the front, and Z runs up.

| Name | Meaning | Used by |
|---|---|---|
| `resting_plane` | The flat surface the item stands on. ANSI/SLAS calls it Datum A. The item's overall heights start here. | Default Grip Offset, Default Lid Grip Offset, Flange Center Projection Height, Flange Height, Height, Lidded Height, Lidded Stack Pitch, Seated Cap Top Z, Seated Rim Z, Stack Pitch, Tip Deck Height, Well Bottom Clearance, Well Bottom Elevation |
| `item_top` | Highest point of the item itself. Include well chimneys and the perimeter wall on plates, and seated tips in a tip box. Exclude tubes from racks and separate covers from the items they cover. For a lid measured alone, include its stacking rim. | Height, Notch Depth, Tip Protrusion, Tube Protrusion |
| `lid_top` | Highest point of the lid when it is fully seated. | Lidded Height |
| `lid_outer_left` | Leftmost outside surface of the lid, toward column 1. | Length |
| `lid_outer_right` | Rightmost outside surface of the lid, toward the last column. | Length |
| `lid_outer_back` | Rear outside surface of the lid at its maximum extent, toward row A. | Width |
| `lid_outer_front` | Front outside surface of the lid at its maximum extent, toward the last row. | Width |
| `lid_inner_left` | Inside face at the midpoint of the left edge of the lid opening. | Inner Length |
| `lid_inner_right` | Inside face at the midpoint of the right edge of the lid opening. | Inner Length |
| `lid_inner_back` | Inside face at the midpoint of the back edge of the lid opening. | Inner Width |
| `lid_inner_front` | Inside face at the midpoint of the front edge of the lid opening. | Inner Width |
| `lid_opening` | Plane across the lower rim of the lid, with its opening facing down. | Inner Depth |
| `lid_inner_roof` | Underside of the lid roof at the center of its opening. | Inner Depth |
| `lid_seated` | Position of the lid when it rests on the plate. | Lid Lift Height |
| `lid_raised` | Position of the lid when a robot may start moving it sideways. | Lid Lift Height |
| `flange_top` | Top edge of the flange where the outside wall steps inward to the body, away from any center projection. | Flange Height |
| `flange_center_projection_left` | Edge of the raised section on a long side of the flange nearest column 1, at the ordinary flange height. | Flange Center Projection Length |
| `flange_center_projection_right` | Edge of the raised section on a long side of the flange nearest the last column, at the ordinary flange height. | Flange Center Projection Length |
| `flange_center_projection_top` | Top edge of the raised section centered on a long side of the flange. | Flange Center Projection Height |
| `semi_skirt_bottom` | Lower edge of a semi-skirt, the skirt that hangs from the edge of the top deck and ends above the resting plane. | Semi-Skirt Drop |
| `top_deck` | Flat top surface of the plate between the wells. Well chimneys and the perimeter wall can rise above it. | Deck Thickness, Perimeter Wall Height, Semi-Skirt Drop, Well Chimney Height |
| `top_deck_underside` | Lower surface of the top deck between the wells, facing the resting plane. | Deck Thickness |
| `grip_pad_center` | Vertical center of the gripper pads while gripping the item. | Default Grip Offset |
| `lid_grip_pad_center` | Vertical center of the gripper pads while gripping the lid on the plate. | Default Lid Grip Offset |
| `next_item_resting_plane` | Resting plane of the next identical item in the stack. Stack the items on their own, including when stacking loose lids. | Stack Pitch |
| `next_lidded_item_resting_plane` | Resting plane of an identical item stacked directly on this one, with lids on both. | Lidded Stack Pitch |
| `a1_center` | Center of position A1, at the back left when viewed from above. | A1 Center X, A1 Center Y |
| `well_row_center` | Line through the centers of one row of separate wells or cavities. | Row Pitch |
| `next_well_row_center` | Line through the centers of the next row of wells or cavities along Y. | Row Pitch |
| `well_column_center` | Line through the centers of one column of separate wells or cavities. | Column Pitch |
| `next_well_column_center` | Line through the centers of the next column of wells or cavities along X. | Column Pitch |
| `row_a_center` | Line through the centers of the positions in row A, or any row. | Row Pitch |
| `row_b_center` | Line through the centers of the positions in the next row. | Row Pitch |
| `column_1_center` | Line through the centers of the positions in column 1, or any column. | Column Pitch |
| `column_2_center` | Line through the centers of the positions in the next column. | Column Pitch |
| `well_opening` | Level of the top of the well. The top deck, or the rim of the well's chimney if it has one. | Well Bottom Transition Depth, Well Chimney Height, Well Depth |
| `bottom_edge` | Level at which the straight wall of the well ends and the shaped bottom begins. | Well Bottom Transition Depth |
| `well_inside_bottom` | Lowest point inside the well. | Well Bottom Elevation, Well Bottom Thickness, Well Depth |
| `well_bottom_outside` | Lowest outside surface of the well bottoms, facing the resting plane. | Well Bottom Clearance, Well Bottom Thickness |
| `well_wall_inside` | Inside face of the side wall of a well, just below the top deck. | Well Wall Thickness |
| `well_wall_outside` | Outside face of the side wall of a well, just below the top deck. | Well Wall Thickness |
| `notch_bottom` | Lower end of a corner notch. | Notch Depth |
| `well_chimney_inside` | Inside face of the collar around a well. | Well Chimney Thickness |
| `well_chimney_outside` | Outside face of the collar around a well. | Well Chimney Thickness |
| `perimeter_wall_top` | Top of the raised wall around the edge of the plate. | Perimeter Wall Height |
| `perimeter_wall_inside` | Inside face of the raised wall around the edge of the plate. | Perimeter Wall Thickness |
| `perimeter_wall_outside` | Outside face of the raised wall around the edge of the plate. | Perimeter Wall Thickness |
| `tube_bottom_outside` | Lowest outside point of the tube, including its skirt. | Height, Height With Cap, Skirt Height |
| `tube_rim` | Top edge of the tube body, without the cap. | Bottom Transition Depth, Cap Projection Above Rim, Collar Height, Height, Inner Depth |
| `tube_skirt_top` | Top of the tube's skirt, where it meets the tube wall. | Skirt Height |
| `tube_collar_bottom` | Underside of the collar around the tube's mouth, where it meets the tube wall. | Collar Height |
| `tube_bottom_edge` | Level inside the tube where the straight wall ends and the shaped bottom begins. | Bottom Transition Depth |
| `cap_top` | Highest point of the closed cap. | Cap Projection Above Rim, Height With Cap |
| `hole_opening` | Level of the top of a tube position. | Hole Depth |
| `hole_bottom` | Surface that ends the hole: the support under a tube, or the first surface below a tip. | Hole Depth |
| `seated_tube_top` | Highest point of a capped tube that is fully seated in the rack. | Seated Cap Top Z, Tube Protrusion |
| `tip_deck` | Top of the perforated surface the tips hang in. | Hole Depth, Layer Pitch, Tip Deck Height, Tip Protrusion |
| `tip_wide_end` | End of the tip that fits on the pipette. | Length |
| `tip_narrow_end` | Open end of the tip that liquid passes through. | Length, Mounted Length |
| `footprint_left` | Outside edge of the base footprint on the left (column 1 side). | A1 Center X, Length |
| `footprint_right` | Outside edge of the base footprint on the right (last column side). | Length |
| `footprint_back` | Outside edge of the base footprint on the back (row A side). | A1 Center Y, Width |
| `footprint_front` | Outside edge of the base footprint on the front (last row side). | Width |
| `flange_top_left` | Outside face of the flange at its top edge, on the left (column 1 side). | Top of Flange Length |
| `flange_top_right` | Outside face of the flange at its top edge, on the right (last column side). | Top of Flange Length |
| `flange_top_back` | Outside face of the flange at its top edge, on the back (row A side). | Top of Flange Width |
| `flange_top_front` | Outside face of the flange at its top edge, on the front (last row side). | Top of Flange Width |
| `skirt_above_flange_left` | Outside face of the skirt just above the flange, on the left (column 1 side). | Skirt Above Flange Length |
| `skirt_above_flange_right` | Outside face of the skirt just above the flange, on the right (last column side). | Skirt Above Flange Length |
| `skirt_above_flange_back` | Outside face of the skirt just above the flange, on the back (row A side). | Skirt Above Flange Width |
| `skirt_above_flange_front` | Outside face of the skirt just above the flange, on the front (last row side). | Skirt Above Flange Width |
| `body_top_left` | Outside face of the body at its top edge, on the left (column 1 side). | Top of Plate Length |
| `body_top_right` | Outside face of the body at its top edge, on the right (last column side). | Top of Plate Length |
| `body_top_back` | Outside face of the body at its top edge, on the back (row A side). | Top of Plate Width |
| `body_top_front` | Outside face of the body at its top edge, on the front (last row side). | Top of Plate Width |
| `well_opening_left` | Inside wall of the well at its opening, on the left (column 1 side). | Floor First Center X, Well Length |
| `well_opening_right` | Inside wall of the well at its opening, on the right (last column side). | Well Length |
| `well_opening_back` | Inside wall of the well at its opening, on the back (row A side). | Floor First Center Y, Well Width |
| `well_opening_front` | Inside wall of the well at its opening, on the front (last row side). | Well Width |
| `bottom_edge_left` | Inside wall of the well where the shaped bottom begins, on the left (column 1 side). | Well Bottom Edge Length |
| `bottom_edge_right` | Inside wall of the well where the shaped bottom begins, on the right (last column side). | Well Bottom Edge Length |
| `bottom_edge_back` | Inside wall of the well where the shaped bottom begins, on the back (row A side). | Well Bottom Edge Width |
| `bottom_edge_front` | Inside wall of the well where the shaped bottom begins, on the front (last row side). | Well Bottom Edge Width |
| `hole_left` | Inside wall of the hole at its opening, on the left (column 1 side). | Hole Diameter, Hole Opening Length |
| `hole_right` | Inside wall of the hole at its opening, on the right (last column side). | Hole Diameter, Hole Opening Length |
| `tube_outside_left` | Outside of the tube body at its widest, on one side. | Outer Diameter |
| `tube_outside_right` | Outside of the tube body at its widest, on the opposite side. | Outer Diameter |
| `capped_tube_outside_left` | Widest point of the closed tube, body or cap, on one side. | Outer Diameter With Cap |
| `capped_tube_outside_right` | Widest point of the closed tube, body or cap, on the opposite side. | Outer Diameter With Cap |
| `tube_inside_left` | Inside wall of the tube at its rim, on one side. | Inner Diameter |
| `tube_inside_right` | Inside wall of the tube at its rim, on the opposite side. | Inner Diameter |
| `cap_outside_left` | Outside of the cap at its widest, on one side. | Cap Outer Diameter |
| `cap_outside_right` | Outside of the cap at its widest, on the opposite side. | Cap Outer Diameter |
| `tube_collar_outside_left` | Outside of the collar around the tube's mouth at its widest, on one side. | Collar Outer Diameter |
| `tube_collar_outside_right` | Outside of the collar around the tube's mouth at its widest, on the opposite side. | Collar Outer Diameter |
| `tube_tip_inside_left` | Inside of the tube where its conical bottom ends and the tip begins, on one side. | Bottom Inner Diameter |
| `tube_tip_inside_right` | Inside of the tube where its conical bottom ends and the tip begins, on the opposite side. | Bottom Inner Diameter |
| `hinged_tube_outside_left` | Outermost point of the closed tube on the side away from its hinge, including any tab for opening the cap. | Width With Hinge |
| `hinged_tube_outside_right` | Outermost point of the hinge of the closed tube. | Width With Hinge |
| `wide_end_outside_left` | Outside of the tip at its wide end, on one side. | Shaft Outer Diameter |
| `wide_end_outside_right` | Outside of the tip at its wide end, on the opposite side. | Shaft Outer Diameter |
| `wide_end_inside_left` | Inside of the tip at its wide end, on one side. | Shaft Inner Diameter |
| `wide_end_inside_right` | Inside of the tip at its wide end, on the opposite side. | Shaft Inner Diameter |
| `narrow_end_outside_left` | Outside of the tip at its narrow end, on one side. | Tip Outer Diameter |
| `narrow_end_outside_right` | Outside of the tip at its narrow end, on the opposite side. | Tip Outer Diameter |
| `narrow_end_inside_left` | Inside of the tip at its narrow end, on one side. | Tip Inner Diameter |
| `narrow_end_inside_right` | Inside of the tip at its narrow end, on the opposite side. | Tip Inner Diameter |
| `lowest_well_floor` | Lowest of the interior elevations measured at the well centers across one flat-bottom plate. | Well Bottom Elevation Variation |
| `highest_well_floor` | Highest of the interior elevations measured at the well centers on the same plate. | Well Bottom Elevation Variation |
| `well_bottom_fillet_center` | Center of the arc joining the inner sidewall and flat well floor in a vertical section. | Well Bottom Fillet Radius |
| `well_bottom_fillet_arc` | Point on the curved inside surface between the floor and sidewall in that section. | Well Bottom Fillet Radius |
| `well_opening_corner_center` | Center of the arc rounding a corner in the plane of the well opening. | Well Opening Corner Radius |
| `well_opening_corner_arc` | Point on the inside arc of a rounded corner at the well opening. | Well Opening Corner Radius |
| `floor_first_center` | Center of the back-left floor feature within one cavity, projected onto the opening plane. | Floor Column Pitch, Floor First Center X, Floor First Center Y, Floor Row Pitch |
| `floor_next_row_center` | Center of the next floor feature along Y in the same column of the same cavity. | Floor Row Pitch |
| `floor_next_column_center` | Center of the next floor feature along X in the same row of the same cavity. | Floor Column Pitch |
| `tube_inside_bottom` | Lowest point of the interior surface of the tube, above the outside of its base. | Inner Depth |
| `hole_back` | Inside wall of the hole at its opening on the back (row A) side. | Hole Opening Width |
| `hole_front` | Inside wall of the hole at its opening on the front (last row) side. | Hole Opening Width |
| `seated_tube_rim` | Top edge of the open reference tube, fully seated in the rack. | Seated Rim Z |
| `next_tip_deck` | Upper surface of the next tip support deck above the current deck in a nested stack. | Layer Pitch |
| `pipette_head_datum` | Mounting reference plane specified for the identified pipetting head, with the tip fully seated. | Mounted Length |
