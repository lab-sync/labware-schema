<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Reference points

The planes, edges and centers that measurements run between. Viewed from above, A1 is at the back left: X runs right as column numbers increase, Y runs from the back (row A) to the front, and Z runs up.

| Name | Meaning | Used by |
|---|---|---|
| `resting_plane` | The flat surface the item stands on. ANSI/SLAS calls it Datum A. The item's overall heights start here. | Box Height, Default Grip Offset, Default Lid Grip Offset, Height, Lidded Height, Lidded Stack Height, Plate Bottom Height, Skirt Height, Stack Height |
| `item_top` | Highest point of the item without its lid. On a plate this includes chimneys; on a tip box it is the top of the seated tips; on a rack it excludes tubes. | Height, Notch Depth, Tip Protrusion, Tube Protrusion |
| `lid_top` | Highest point of the lid when it is fully seated. | Lidded Height |
| `lid_seated` | Position of the lid when it rests on the plate. | Lid Lift Height |
| `lid_raised` | Position of the lid when a robot may start moving it sideways. | Lid Lift Height |
| `skirt_top` | Top edge of the skirt, where the outside wall steps inward to the body. | Skirt Height |
| `top_deck` | Flat top surface of the plate between the wells. The highest surface unless the plate has chimneys. | Plate Chimney Height, Well Chimney Height |
| `grip_pad_center` | Vertical center of the gripper pads while gripping the item. | Default Grip Offset |
| `lid_grip_pad_center` | Vertical center of the gripper pads while gripping the lid on the plate. | Default Lid Grip Offset |
| `next_item_resting_plane` | Resting plane of an identical item stacked directly on this one, without lids. | Stack Height |
| `next_lidded_item_resting_plane` | Resting plane of an identical item stacked directly on this one, with lids on both. | Lidded Stack Height |
| `a1_center` | Center of position A1, at the back left when viewed from above. | A1 Center X, A1 Center Y |
| `row_a_center` | Line through the centers of the positions in row A, or any row. | Row Pitch |
| `row_b_center` | Line through the centers of the positions in the next row. | Row Pitch |
| `column_1_center` | Line through the centers of the positions in column 1, or any column. | Column Pitch |
| `column_2_center` | Line through the centers of the positions in the next column. | Column Pitch |
| `well_opening` | Level of the top of the well. The top deck, or the rim of the well's chimney if it has one. | Well Bottom Edge Depth, Well Chimney Height, Well Depth |
| `bottom_edge` | Level at which the straight wall of the well ends and the shaped bottom begins. | Well Bottom Edge Depth |
| `well_inside_bottom` | Lowest point inside the well. | Well Bottom Thickness, Well Depth |
| `well_bottom_outside` | Lowest outside surface of the well bottoms, facing the resting plane. | Plate Bottom Height, Well Bottom Thickness |
| `notch_bottom` | Lower end of a corner notch. | Notch Depth |
| `well_chimney_inside` | Inside face of the collar around a well. | Well Chimney Thickness |
| `well_chimney_outside` | Outside face of the collar around a well. | Well Chimney Thickness |
| `plate_chimney_top` | Top of the raised wall around the edge of the plate. | Plate Chimney Height |
| `plate_chimney_inside` | Inside face of the raised wall around the edge of the plate. | Plate Chimney Thickness |
| `plate_chimney_outside` | Outside face of the raised wall around the edge of the plate. | Plate Chimney Thickness |
| `tube_bottom_outside` | Lowest outside point of the tube, including its skirt. | Height, Height With Cap, Skirt Height |
| `tube_rim` | Top edge of the tube body, without the cap. | Cap Height, Height |
| `tube_skirt_top` | Top of the tube's skirt, where it meets the tube wall. | Skirt Height |
| `cap_top` | Highest point of the closed cap. | Cap Height, Height With Cap |
| `hole_opening` | Level of the top of a tube position. | Hole Depth |
| `hole_bottom` | Surface that ends the hole: the support under a tube, or the first surface below a tip. | Hole Depth |
| `seated_tube_top` | Highest point of a capped tube that is fully seated in the rack. | Tube Protrusion |
| `tip_deck` | Top of the perforated surface the tips hang in. | Box Height, Hole Depth, Tip Protrusion |
| `tip_wide_end` | End of the tip that fits on the pipette. | Length |
| `tip_narrow_end` | Open end of the tip that liquid passes through. | Length |
| `footprint_left` | Outside edge of the base footprint on the left (column 1 side). | A1 Center X, Length |
| `footprint_right` | Outside edge of the base footprint on the right (last column side). | Length |
| `footprint_back` | Outside edge of the base footprint on the back (row A side). | A1 Center Y, Width |
| `footprint_front` | Outside edge of the base footprint on the front (last row side). | Width |
| `skirt_top_left` | Outside face of the skirt at its top edge, on the left (column 1 side). | Top of Skirt Length |
| `skirt_top_right` | Outside face of the skirt at its top edge, on the right (last column side). | Top of Skirt Length |
| `skirt_top_back` | Outside face of the skirt at its top edge, on the back (row A side). | Top of Skirt Width |
| `skirt_top_front` | Outside face of the skirt at its top edge, on the front (last row side). | Top of Skirt Width |
| `body_base_left` | Outside face of the body just above the skirt, on the left (column 1 side). | Above Skirt Length |
| `body_base_right` | Outside face of the body just above the skirt, on the right (last column side). | Above Skirt Length |
| `body_base_back` | Outside face of the body just above the skirt, on the back (row A side). | Above Skirt Width |
| `body_base_front` | Outside face of the body just above the skirt, on the front (last row side). | Above Skirt Width |
| `body_top_left` | Outside face of the body at its top edge, on the left (column 1 side). | Top of Plate Length |
| `body_top_right` | Outside face of the body at its top edge, on the right (last column side). | Top of Plate Length |
| `body_top_back` | Outside face of the body at its top edge, on the back (row A side). | Top of Plate Width |
| `body_top_front` | Outside face of the body at its top edge, on the front (last row side). | Top of Plate Width |
| `well_opening_left` | Inside wall of the well at its opening, on the left (column 1 side). | Well Length |
| `well_opening_right` | Inside wall of the well at its opening, on the right (last column side). | Well Length |
| `well_opening_back` | Inside wall of the well at its opening, on the back (row A side). | Well Width |
| `well_opening_front` | Inside wall of the well at its opening, on the front (last row side). | Well Width |
| `bottom_edge_left` | Inside wall of the well where the shaped bottom begins, on the left (column 1 side). | Well Bottom Edge Length |
| `bottom_edge_right` | Inside wall of the well where the shaped bottom begins, on the right (last column side). | Well Bottom Edge Length |
| `bottom_edge_back` | Inside wall of the well where the shaped bottom begins, on the back (row A side). | Well Bottom Edge Width |
| `bottom_edge_front` | Inside wall of the well where the shaped bottom begins, on the front (last row side). | Well Bottom Edge Width |
| `hole_left` | Inside wall of the hole at its opening, on the left (column 1 side). | Hole Diameter |
| `hole_right` | Inside wall of the hole at its opening, on the right (last column side). | Hole Diameter |
| `tube_outside_left` | Outside of the tube body at its widest, on one side. | Outer Diameter |
| `tube_outside_right` | Outside of the tube body at its widest, on the opposite side. | Outer Diameter |
| `capped_tube_outside_left` | Widest point of the closed tube, body or cap, on one side. | Outer Diameter With Cap |
| `capped_tube_outside_right` | Widest point of the closed tube, body or cap, on the opposite side. | Outer Diameter With Cap |
| `tube_inside_left` | Inside wall of the tube at its rim, on one side. | Inner Diameter |
| `tube_inside_right` | Inside wall of the tube at its rim, on the opposite side. | Inner Diameter |
| `cap_outside_left` | Outside of the cap at its widest, on one side. | Cap Outer Diameter |
| `cap_outside_right` | Outside of the cap at its widest, on the opposite side. | Cap Outer Diameter |
| `wide_end_outside_left` | Outside of the tip at its wide end, on one side. | Shaft Outer Diameter |
| `wide_end_outside_right` | Outside of the tip at its wide end, on the opposite side. | Shaft Outer Diameter |
| `wide_end_inside_left` | Inside of the tip at its wide end, on one side. | Shaft Inner Diameter |
| `wide_end_inside_right` | Inside of the tip at its wide end, on the opposite side. | Shaft Inner Diameter |
| `narrow_end_outside_left` | Outside of the tip at its narrow end, on one side. | Tip Outer Diameter |
| `narrow_end_outside_right` | Outside of the tip at its narrow end, on the opposite side. | Tip Outer Diameter |
| `narrow_end_inside_left` | Inside of the tip at its narrow end, on one side. | Tip Inner Diameter |
| `narrow_end_inside_right` | Inside of the tip at its narrow end, on the opposite side. | Tip Inner Diameter |
