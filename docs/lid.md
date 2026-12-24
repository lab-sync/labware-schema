<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Lids

A rigid cover for a plate, tube rack or tip box, including hinged covers. Sealing mats and films are outside this type. Measure a detached lid open side down. For a permanently attached lid, leave measurements that require a loose lid unset.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. Loose lid from below, showing the clear opening and outside spans**

![Loose lid from below, showing the clear opening and outside spans](drawings/lid-opening.svg)

<a id="drawing-2"></a>

**Drawing 2. A loose lid and a stack of identical nesting lids, cut through the middle**

![A loose lid and a stack of identical nesting lids, cut through the middle](drawings/lid-stack.svg)

<a id="drawing-3"></a>

**Drawing 3. Lid corner notches in the orientation of the covered item**

![Lid corner notches in the orientation of the covered item](drawings/lid-notches.svg)

<a id="drawing-4"></a>

**Drawing 4. Grip height of a loose lid resting open side down**

![Grip height of a loose lid resting open side down](drawings/lid-grip.svg)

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

Short description of the intended format, such as 96 Well Plate Lid. Use compatible_lid_names on each item to record known fits.

### Lid Type

`lid_type` · text · `null` when not published.

Primary attachment design of the lid. Use hinged if it pivots, even when it also locks. For a tube rack, record whether the reference lid actually locks on that rack in has_lidlock.

**Known values** (others are allowed): [see definitions](vocabularies.md#lid_types)

`loose`, `snap_on`, `locking`, `hinged`

## Dimensions

### Length (mm)

`length_mm` · number in millimeters · `null` when not published.

Maximum outside span of the lid along X, parallel to the long side of the item it covers.

**Measured:** Measure between the leftmost and rightmost surfaces, including any projecting tabs or hinge parts.

**Drawings:** [1](#drawing-1)

### Width (mm)

`width_mm` · number in millimeters · `null` when not published.

Maximum outside span of the lid along Y, parallel to the short side of the item it covers.

**Measured:** Measure between the backmost and frontmost surfaces, including any projecting tabs or hinge parts.

**Drawings:** [1](#drawing-1)

### Height (mm)

`height_mm` · number in millimeters · `null` when not published.

Overall height of the lid resting on its own, including any raised stacking rim.

**Measured:** Place the lid open side down and measure vertically from its resting plane to its highest point.

**Careful:** Not the height of the covered item or the height the lid adds when seated.

**Drawings:** [2](#drawing-2)

### Empty Mass (g)

`empty_mass_g` · number in grams · `null` when not published.

Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on its own, a rack without tubes and a tip box without tips.

**Measured:** Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or loaded assembly mass is available.

### Inner Length (mm)

`inner_length_mm` · number in millimeters · `null` when not published.

Clear span along X inside the lower opening that fits over the covered item.

**Measured:** Measure between the inside faces of the left and right walls at the lower rim, midway between the front and back.

**Drawings:** [1](#drawing-1)

### Inner Width (mm)

`inner_width_mm` · number in millimeters · `null` when not published.

Clear span along Y inside the lower opening that fits over the covered item.

**Measured:** Measure between the inside faces of the back and front walls at the lower rim, midway between the left and right ends.

**Drawings:** [1](#drawing-1)

### Inner Depth (mm)

`inner_depth_mm` · number in millimeters · `null` when not published.

Depth of the cavity inside the lid at the center of its opening. Internal features elsewhere can reduce local clearance.

**Measured:** Measure vertically from the plane of the lower opening to the inner face of the roof at the center of the lid.

**Drawings:** [2](#drawing-2)

## Stacking

### Stack Pitch (mm)

`stack_pitch_mm` · number in millimeters · `null` when not published.

Height each additional identical lid adds to a stack of loose lids. Leave unset if the lids cannot be stacked separately.

**Measured:** Measure vertically from the resting plane of one lid to that of the next lid stacked directly on it, both open side down.

**Careful:** Not the pitch of a stack of covered plates.

**Drawings:** [2](#drawing-2)

## Handling

### Default Grip Offset (mm)

`default_grip_offset_mm` · number in millimeters · `null` when not published.

Height of the gripper pad centers when picking up the lid on its own. Leave unset if the lid cannot be handled separately.

**Measured:** Rest the detached lid open side down. Measure vertically from its resting plane to the center of the gripper pads on the side walls.

**Careful:** Not the grip height of a seated lid. That measurement is default_lid_grip_offset_mm on the plate.

**Drawings:** [4](#drawing-4)

## Corner Notches

### NW Corner Notch

`nw_corner_notch` · yes/no · `null` when not published.

Whether the lid's back left corner is chamfered. Viewed from above with the lid seated, this corner is over A1.

**Drawings:** [3](#drawing-3)

### NE Corner Notch

`ne_corner_notch` · yes/no · `null` when not published.

Whether the lid's back right corner is chamfered. Viewed from above with the lid seated, this corner is over the last column of row A.

**Drawings:** [3](#drawing-3)

### SW Corner Notch

`sw_corner_notch` · yes/no · `null` when not published.

Whether the lid's front left corner is chamfered. Viewed from above with the lid seated, this corner is over column 1 of the last row.

**Drawings:** [3](#drawing-3)

### SE Corner Notch

`se_corner_notch` · yes/no · `null` when not published.

Whether the lid's front right corner is chamfered. Viewed from above with the lid seated, this corner is over the last column of the last row.

**Drawings:** [3](#drawing-3)

### Notch Depth (mm)

`notch_depth_mm` · number in millimeters · `null` when not published.

How far down the lid's corner chamfers extend. A full-height chamfer reaches the resting plane and has the same depth as the lid's height.

**Measured:** Measure vertically from the highest point of the lid to the lower end of the chamfer. Use 0 for a lid with no corner notches. Leave unset if depths differ or are unknown.

**Careful:** Not the horizontal distance cut away from the corner.

**Drawings:** [3](#drawing-3)

## Materials

### Material

`material` · text · Empty text when left out.

Primary material of the lid body, such as polystyrene or polypropylene.

### Color

`color` · text · Empty text when left out.

Color of the lid body as sold, such as clear or black.

## Features

### Vented

`vented` · yes/no · `null` when not published.

Whether the lid is designed to allow gas exchange through vents or intentional gaps when seated.

### Condensation Rings

`has_condensation_rings` · yes/no · `null` when not published.

Whether the underside has individual rings aligned with the wells to guide condensation.

### Sterile

`sterile` · yes/no · `null` when not published.

Whether the manufacturer supplies the lid sterile.

### Autoclavable

`is_autoclavable` · yes/no · `null` when not published.

Whether the manufacturer specifies that the lid can be autoclaved.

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
