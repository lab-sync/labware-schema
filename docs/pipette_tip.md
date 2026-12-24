<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Tips

A single disposable pipette tip.

The drawings are schematic, not to scale. [Reference points](reference-points.md) defines every edge and plane.

## Drawings

<a id="drawing-1"></a>

**Drawing 1. A tip, cut through the middle**

![A tip, cut through the middle](drawings/pipette_tip-section.svg)

<a id="drawing-2"></a>

**Drawing 2. Tip mounted on its reference head**

![Tip mounted on its reference head](drawings/pipette_tip-mounted.svg)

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

## Volume

### Nominal Volume (uL)

`nominal_volume_ul` · number in microliters · `null` when not published.

Tip size stated by the manufacturer on the package or in the catalog. The actual capacity may be larger.

**Measured:** Use the labeled size of one tip in microliters. Leave unset if only a capacity or working range is given.

### Volume (uL)

`volume_ul` · number in microliters · `null` when not published.

Total volume the tip holds when filled completely. A filter tip is full when liquid reaches the filter.

**Measured:** From the open end of the tip up to the filter, or up to the end of the pipette when there is no filter.

**Careful:** Not the size printed on the box if that is rounded: a "1000 uL" tip may hold 1070 uL.

### Working Volume (uL)

`working_volume_ul` · number in microliters · `null` when not published.

Largest volume recommended for use. Smaller than Volume where the manufacturer leaves an air gap below the filter or pipette.

**Measured:** As published by the manufacturer. Leave unset rather than copying Volume.

**Careful:** Not the full capacity, which is Volume.

### Dead Volume (uL)

`dead_volume_ul` · number in microliters · `null` when not published.

Volume left in the tip after it has been emptied as far as it can be.

**Measured:** As published by the manufacturer. Depends on the pipetting method.

## Geometry

### Length (mm)

`length_mm` · number in millimeters · `null` when not published.

Overall length of the tip by itself.

**Measured:** Along the tip's axis from the wide end that fits on the pipette to the narrow open end. Not mounted.

**Careful:** Not the length that sticks out once the tip is on a pipette, which is shorter.

**Drawings:** [1](#drawing-1)

### Mounted Length (mm)

`mounted_length_mm` · number in millimeters · `null` when not published.

Distance the fully mounted tip projects below the reference plane of the head identified by Mounted Length Head ID.

**Measured:** Along the tip axis from the specified head datum down to the open end of a fully seated tip. Leave unset if the head or datum is unknown.

**Careful:** Not the overall length of the loose tip.

**Drawings:** [2](#drawing-2)

### Mounted Length Head ID

`mounted_length_head_id` · text · `null` when not published.

Identifier of the pipetting head whose mounting datum applies to Mounted Length. Other compatible heads may have different mounting depths.

### Shaft Outer Diameter (mm)

`shaft_outer_diameter_mm` · number in millimeters · `null` when not published.

Outside diameter of the tip at its wide end, where it fits on the pipette.

**Measured:** Across the outside of the tip at its wide end.

**Careful:** Not the outside diameter at the narrow end, which is Tip Outer Diameter.

**Drawings:** [1](#drawing-1)

### Shaft Inner Diameter (mm)

`shaft_inner_diameter_mm` · number in millimeters · `null` when not published.

Inside diameter of the tip at its wide end, where the pipette goes in.

**Measured:** Across the inside of the tip at its wide end.

**Careful:** Not the size of the opening liquid passes through, which is Tip Inner Diameter.

**Drawings:** [1](#drawing-1)

### Tip Outer Diameter (mm)

`tip_outer_diameter_mm` · number in millimeters · `null` when not published.

Outside diameter of the tip at its narrow end, the part that enters a well.

**Measured:** Across the outside of the tip at its narrow open end.

**Careful:** Not the outside diameter at the wide end, which is Shaft Outer Diameter.

**Drawings:** [1](#drawing-1)

### Tip Inner Diameter (mm)

`tip_inner_diameter_mm` · number in millimeters · `null` when not published.

Inside diameter of the opening that liquid passes through. Also called the orifice or bore.

**Measured:** Across the inside of the tip at its narrow open end.

**Careful:** Not the inside diameter at the wide end, which is Shaft Inner Diameter.

**Drawings:** [1](#drawing-1)

## Features

### Has Filter

`has_filter` · yes/no · `null` when not published.

Whether the tip contains a filter that keeps liquid and aerosols out of the pipette. Also called a barrier tip.

**Drawings:** [1](#drawing-1)

### Filter Material

`filter_material` · text · Empty text when left out.

Material of the filter, such as polyethylene. Empty when there is no filter.

### Low Retention

`low_retention` · yes/no · `null` when not published.

Whether the inside of the tip is made or treated so that less liquid sticks to it.

### Sterile

`sterile` · yes/no · `null` when not published.

Whether the item is sold sterile. False means it is sold non-sterile, even if it can be sterilized later.

### Conductive

`is_conductive` · yes/no · `null` when not published.

Whether the tip conducts electricity, which lets the pipette detect the liquid surface by capacitance. Conductive tips are usually black.

### Tip Type

`tip_type` · text · `null` when not published.

General shape of the tip.

**Known values** (others are allowed): [see definitions](vocabularies.md#tip_types)

`standard`, `wide_bore`, `slim`, `rocket`

## Compatibility

### Pipetting Channel Compatibility

`pipetting_channel_compat` · list of text · Empty list when left out.

Pipetting heads or channels the tip fits, such as 1000_uL_channel or 96_multiprobe_head. An empty list means no information, not that nothing fits.

### Platform Compatibility

`platform_compat` · list of text · Empty list when left out.

Liquid handlers the tip is made for, such as microlab_star. An empty list means no information, not that nothing fits.

### Purity Certifications

`purity_certifications` · list of text · Empty list when left out.

Contaminants the manufacturer certifies the tip free of, such as dnase_free or pyrogen_free. An empty list means none are stated.

## Materials

### Material

`material` · text · Empty text when left out.

Material of the tip, such as polypropylene. Excludes the filter.

### Color

`color` · text · Empty text when left out.

Color of the tip body as sold, such as clear or black. Black usually means a conductive tip.

## Dimensions

### Empty Mass (g)

`empty_mass_g` · number in grams · `null` when not published.

Mass of one empty item in grams. Exclude packaging, contents, caps and separate covers. Weigh a lid on its own, a rack without tubes and a tip box without tips.

**Measured:** Use the published mass of the bare item. Leave unset if only a shipping weight, pack weight or loaded assembly mass is available.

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
