<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Tubes

A single tube, with or without a cap.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. A tube without and with its cap, cut through the middle**

![A tube without and with its cap, cut through the middle](drawings/tube-section.svg)

<a id="drawing-2"></a>

**Drawing 2. A tube with a collar and a hinged cap, cut through the middle**

![A tube with a collar and a hinged cap, cut through the middle](drawings/tube-collar.svg)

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

Short name for the size class of the tube, such as "96 Format" for tubes that fit a 96-position rack or "1.5 mL Microcentrifuge".

## Dimensions

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Height of the tube body without its cap, including any skirt it stands on.

**Measured:** Along the tube's axis from its lowest outside point to its rim. Cap removed.

**Careful:** Not the inside depth of the tube.

**Drawings:** [1](#drawing-1)

### Empty Mass (g)

`empty_mass_g` · number in grams · `null` when not published.

Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on its own, a rack without tubes and a tip box without tips.

**Measured:** Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or loaded assembly mass is available.

### Height With Cap (mm)

`height_with_cap_mm` · number in millimeters · `null` when not published.

Height of the tube with its cap fully closed.

**Measured:** Along the tube's axis from its lowest outside point to the highest point of the cap.

**Drawings:** [1](#drawing-1)

### Outer Diameter (mm)

`outer_diameter_mm` · number in millimeters · `null` when not published.

Largest outside diameter of the tube body without its cap. On a tube with a collar around its mouth, the body below the collar.

**Measured:** Across the outside of the tube at its widest point, ignoring the cap, any hinge and any collar around the mouth.

**Careful:** Not the size of the rack hole it fits, and not the collar, which is Collar Outer Diameter.

**Drawings:** [1](#drawing-1)

### Outer Diameter With Cap (mm)

`outer_diameter_with_cap_mm` · number in millimeters · `null` when not published.

Largest outside diameter of the closed tube: the wider of the body and the cap. This is the clearance the tube needs beside its neighbors.

**Measured:** Across the outside at the widest point of the tube or its cap, with the cap closed and ignoring any hinge.

**Careful:** Not the diameter of the cap alone, which is Cap Outer Diameter.

**Drawings:** [1](#drawing-1)

### Inner Diameter (mm)

`inner_diameter_mm` · number in millimeters · `null` when not published.

Inside diameter of the tube at its opening. Also called the bore.

**Measured:** Across the inside of the tube at the rim. Cap removed.

**Drawings:** [1](#drawing-1)

### Inner Depth (mm)

`inner_depth_mm` · number in millimeters · `null` when not published.

Interior depth of the tube, including any tapered or rounded bottom.

**Measured:** Along the tube axis from the rim down to the deepest point inside the empty tube with its cap removed.

**Careful:** Not the outside height, which includes the bottom material and any supporting skirt.

**Drawings:** [1](#drawing-1)

### Bottom Transition Depth (mm)

`bottom_transition_depth_mm` · number in millimeters · `null` when not published.

Depth at which the straight wall of the tube ends and the tapered or rounded bottom begins. Equal to Inner Depth on a flat-bottom tube.

**Measured:** Along the tube axis from the rim down to the level where the inside wall starts to narrow toward the bottom. Cap removed.

**Careful:** Not the height of the shaped bottom, which is Inner Depth minus this.

**Drawings:** [2](#drawing-2)

### Bottom Inner Diameter (mm)

`bottom_inner_diameter_mm` · number in millimeters · `null` when not published.

Inside diameter at the lower end of a conical bottom: the small flat or rounded tip that the taper runs down to. 0 when the cone ends in a point.

**Measured:** Across the inside of the tube at the level where the taper ends and the tip begins.

**Careful:** Not the bore at the rim, which is Inner Diameter.

**Drawings:** [2](#drawing-2)

### Skirt Height (mm)

`skirt_height_mm` · number in millimeters · `null` when not published.

Height of the skirt at the base of the tube, the ring that lets a round or conical tube stand by itself. 0 on a tube without one.

**Measured:** Along the tube's axis from the lowest edge of the skirt to its top, where it meets the tube wall.

**Drawings:** [1](#drawing-1)

### Bottom Shape

`bottom_shape` · text · `null` when not published.

Shape of the inside bottom of the tube. A tube with a skirt can be conical inside and still stand flat.

**Known values** (others are allowed): [see definitions](vocabularies.md#tube_bottom_shapes)

`flat`, `round`, `conical`, `v`, `u`

### Collar Height (mm)

`collar_height_mm` · number in millimeters · `null` when not published.

Height of the collar, the thicker band around the mouth of the tube that a rack or rotor can hold it by. 0 on a tube without one.

**Measured:** Along the tube's axis from the underside of the collar, where it meets the tube wall, to the rim.

**Drawings:** [2](#drawing-2)

### Collar Outer Diameter (mm)

`collar_outer_diameter_mm` · number in millimeters · `null` when not published.

Outside diameter of the collar around the mouth of the tube.

**Measured:** Across the outside of the collar at its widest point, ignoring the cap and any hinge.

**Careful:** Not Outer Diameter, which is the body below the collar.

**Drawings:** [2](#drawing-2)

## Volume

### Max Volume (uL)

`max_volume_ul` · number in microliters · `null` when not published.

Total volume the tube holds when filled to the brim.

**Measured:** Liquid level with the rim, cap removed.

**Careful:** Not the working volume, and not the size in the product name if that is a rounded figure.

### Working Volume (uL)

`working_volume_ul` · number in microliters · `null` when not published.

Largest volume recommended for use, leaving room for the cap, for mixing or for the liquid to expand when frozen.

**Measured:** As published by the manufacturer. Leave unset rather than copying Max Volume.

**Careful:** Not the full capacity, which is Max Volume.

### Dead Volume (uL)

`dead_volume_ul` · number in microliters · `null` when not published.

Volume left in the tube that a pipette cannot recover.

**Measured:** As published by the manufacturer. Depends on the tip and the pipetting method.

## Cap & Thread

### Thread Type

`thread_type` · text · Empty text when left out.

Which side of the tube the screw thread is on. The cap screws over an external thread and into an internal one.

**Known values** (others are allowed): [see definitions](vocabularies.md#tube_thread_types)

`internal`, `external`, `none`

### Has Cap

`has_cap` · yes/no · `null` when not published.

Whether the tube comes with a cap, attached or separate.

### Cap Type

`cap_type` · text · Empty text when left out.

How the cap closes the tube.

**Known values** (others are allowed): [see definitions](vocabularies.md#tube_cap_types)

`screw`, `screw-auto-friendly`, `septum-tpe`, `snap`, `push`, `heat-seal`

### Cap Hinge

`has_cap_hinge` · yes/no · `null` when not published.

Whether the cap is joined to the tube by a hinge, so that it stays on the tube when open.

**Drawings:** [2](#drawing-2)

### Cap Projection Above Rim (mm)

`cap_projection_above_rim_mm` · number in millimeters · `null` when not published.

Projection of the fully closed cap above the tube rim. Add this distance to the uncapped height to obtain the height with cap.

**Measured:** Along the tube's axis from the rim of the tube to the highest point of the closed cap.

**Careful:** Not the full height of the cap by itself, part of which sits over or inside the tube.

**Drawings:** [1](#drawing-1)

### Cap Outer Diameter (mm)

`cap_outer_diameter_mm` · number in millimeters · `null` when not published.

Outside diameter of the cap by itself.

**Measured:** Across the outside of the cap at its widest point, ignoring any hinge or tab.

**Careful:** Not the widest point of the capped tube, which is Outer Diameter With Cap.

**Drawings:** [1](#drawing-1)

### Width With Hinge (mm)

`width_with_hinge_mm` · number in millimeters · `null` when not published.

Largest width of the closed tube across its cap and hinge. This is the clearance a hinged tube needs in the direction of its hinge.

**Measured:** Across the closed tube through its axis and the middle of the hinge, from the outermost point of the hinge to the outermost point on the opposite side, including any tab for opening the cap.

**Careful:** Not Outer Diameter With Cap, which ignores the hinge.

**Drawings:** [2](#drawing-2)

### Cap Color

`cap_color` · text · Empty text when left out.

Color of the cap as sold, such as blue or natural. "assorted" when one part number comes in several colors.

## Coding

### 2D Barcode

`has_2d_barcode` · yes/no · `null` when not published.

Whether the tube carries a 2D code such as Data Matrix, usually on its base.

### 1D Barcode

`has_1d_barcode` · yes/no · `null` when not published.

Whether the tube carries a linear barcode, usually on its side.

### Human-Readable Number

`has_human_readable_number` · yes/no · `null` when not published.

Whether the tube carries a printed number or text that a person can read.

## Materials

### Material

`material` · text · Empty text when left out.

Material of the tube body, such as polypropylene. Excludes the cap.

### Color

`color` · text · Empty text when left out.

Color of the tube body. Excludes the cap.

## Storage

### Min Temperature (C)

`minimum_temperature_c` · number in degrees Celsius · `null` when not published.

Lowest temperature the tube is rated for.

**Measured:** As published by the manufacturer, in degrees Celsius, with the cap closed.

### Max Temperature (C)

`maximum_temperature_c` · number in degrees Celsius · `null` when not published.

Highest temperature the tube is rated for.

**Measured:** As published by the manufacturer, in degrees Celsius.

### Sterile

`sterile` · yes/no · `null` when not published.

Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later.

### DNase/RNase Free

`dnase_rnase_free` · yes/no · `null` when not published.

Whether the manufacturer certifies the tube free of enzymes that break down DNA (DNase) and RNA (RNase).

### PCR Inhibitor Free

`pcr_inhibitor_free` · yes/no · `null` when not published.

Whether the manufacturer certifies the tube free of substances that inhibit PCR.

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
