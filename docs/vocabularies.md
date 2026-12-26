<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Known values

These are the values the categorical fields normally hold. A record with another value is still valid.

## skirt_types

How far the skirt, the outer wall that hangs from the edge of a plate's top deck, reaches down. Used by [Plate: Skirt Type](plate.md).

| Value | Meaning |
|---|---|
| `skirted` | A full-height skirt on all four sides. The standard shape for robotic handling. |
| `semi-skirted` | A skirt that hangs from the top deck and ends above the resting plane, on all or some sides, so that the plate fits certain thermal cyclers. |
| `unskirted` | No skirt. The plate rests on its wells or in a holder. |

## well_opening_shapes

Shape of a well opening seen from above. Used by [Plate: Well Opening Shape](plate.md).

| Value | Meaning |
|---|---|
| `circular` | Round. Well Length and Well Width are both the diameter. |
| `square` | Four equal sides parallel to the plate's edges, usually with rounded corners. |
| `rectangular` | Four sides parallel to the plate's edges, longer in one direction. Typical of reservoirs. |
| `diamond` | A square turned 45 degrees. Well Length and Well Width are both measured corner to corner. |

## well_bottom_shapes

Shape of the inside bottom of a well. The family groups names that mean the same geometry. Used by [Plate: Well Bottom Shape](plate.md).

| Value | Family | Meaning |
|---|---|---|
| `flat` | flat | Level floor across the whole well. |
| `conical` | conical | Round opening narrowing in a straight line to a point. |
| `pcr` | conical | The steep cone of a PCR well, closed by a small dome at its tip. Same geometry family as conical. |
| `v` | conical | V-bottom. Another name for conical. |
| `pyramid` | pyramid | Flat sides narrowing to a point, one pyramid per well. |
| `patterned` | patterned | A reservoir floor with a repeated shape. Specify its geometry and layout per cavity in the Reservoir Floor fields. |
| `spheroid` | spheroid | Rounded, dome-shaped floor. |
| `round` | spheroid | Round bottom. Another name for spheroid. |
| `u` | spheroid | U-bottom. Another name for spheroid. |
| `c` | filleted_flat | C-bottom. The floor has a flat center and rounded transitions to the walls. Well Bottom Fillet Radius describes the transition in vertical section. |

## tube_bottom_shapes

Shape of the inside bottom of a tube. Used by [Tube: Bottom Shape](tube.md).

| Value | Family | Meaning |
|---|---|---|
| `flat` | flat | Level floor. |
| `round` | spheroid | Rounded, dome-shaped floor. |
| `conical` | conical | Narrows in a straight line to a point or to a small flat or rounded tip. |
| `v` | conical | V-bottom. Another name for conical. |
| `u` | spheroid | U-bottom. Another name for round. |

## tube_cap_types

How a tube's cap closes. Used by [Tube: Cap Type](tube.md).

| Value | Meaning |
|---|---|
| `screw` | Screws onto or into the tube. |
| `screw-auto-friendly` | Screw cap shaped so that an automated decapper can grip and turn it. |
| `septum-tpe` | Has a soft thermoplastic elastomer (TPE) center that a needle or tip can pierce. |
| `snap` | Snaps over the rim. Often attached to the tube by a hinge. |
| `push` | Pushes into the opening and is held by friction. |
| `heat-seal` | Closed with a film or foil bonded by heat. There is no separate cap. |

## tube_thread_types

Which side of a tube its screw thread is on. Used by [Tube: Thread Type](tube.md).

| Value | Meaning |
|---|---|
| `internal` | On the inside of the tube. The cap screws into it. |
| `external` | On the outside of the tube. The cap screws over it. |
| `none` | The tube has no thread. Different from unset, which means unknown. |

## tube_rack_styles

Construction style of a tube rack, as the manufacturer describes it. Used by [Tube Rack: Rack Style](tube_rack.md).

| Value | Meaning |
|---|---|
| `HighBase` | Azenta (formerly FluidX) name for a rack with a taller body. It encloses more of the tube, which supports it better during automated capping and decapping but makes it harder to lift out by hand. The lid is a separate choice. |
| `LowBase` | Azenta (formerly FluidX) name for a rack with a shorter body. It leaves more of the tube exposed, which makes it easier to lift out by hand but supports it less. The lid is a separate choice. |
| `1-Piece-Base` | Base molded as a single part. |
| `2-Piece-Base` | Base assembled from two parts. |
| `Cryo` | Rack made for frozen storage. |
| `Standard` | Ordinary rack with no special construction. |

## tip_types

General shape of a pipette tip. Used by [Tip: Tip Type](pipette_tip.md).

| Value | Meaning |
|---|---|
| `standard` | Ordinary tapered tip. |
| `wide_bore` | Larger opening than a standard tip of the same volume, for thick liquids or fragile samples such as cells. |
| `slim` | Narrower outside than a standard tip of the same volume, to reach into narrow tubes and wells. |
| `rocket` | Hamilton's product name for a tip made for its 384 MultiProbe Head. |

## tip_box_container_formats

How the tips in a box are packed. Used by [Tip Box: Container Format](pipette_tip_box.md).

| Value | Meaning |
|---|---|
| `tip_box` | One layer of tips, each standing in its own hole in a deck. |
| `stacked_tips` | Several layers of tips packed in a stack, with no lid of their own. |

## floor_feature_shapes

Shape of each repeating feature in the floor of one reservoir cavity. Used by [Plate: Floor Feature Shape](plate.md).

| Value | Meaning |
|---|---|
| `pyramid` | A depression with sloping faces meeting at a point. |
| `row_trough` | A trough extending along X, parallel to a row of wells. Count parallel troughs along Y. |
| `column_trough` | A trough extending along Y, parallel to a column of wells. Count parallel troughs along X. |

## lid_types

Primary attachment design of the lid. A tube rack records locking for a specific lid separately in has_lidlock. Used by [Lid: Lid Type](lid.md).

| Value | Meaning |
|---|---|
| `loose` | Rests on the item and lifts straight off. |
| `snap_on` | Flexible edges or tabs snap over a mating feature. |
| `locking` | Removable lid designed to engage a latch or lock on a mating item. Fit alone does not confirm that the lock engages. |
| `hinged` | Pivots about a hinge and stays attached when open, with or without a latch. |

## hole_shapes

Inside outline of a tube position at the top of the rack, viewed from above. Used by [Tube Rack: Hole Shape](tube_rack.md).

| Value | Meaning |
|---|---|
| `circular` | Round opening. Record the diameter once as Hole Opening Length. |
| `square` | Four equal sides. Record the distance between opposite walls once as Hole Opening Length. |
| `rectangular` | Four sides with unequal spans. Record Hole Opening Length along X and Hole Opening Width along Y. |
