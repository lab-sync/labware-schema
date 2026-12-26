<!-- Generated from schema/ by `python -m generator build`. Do not edit. -->

# Field reference

What every field means and how it is measured, with drawings.

| Page | Covers | Fields |
|---|---|---|
| [Plates](plate.md) | A plate or reservoir: one or more wells in a single molded part, usually on the standard footprint. | 82 |
| [Tubes](tube.md) | A single tube, with or without a cap. | 45 |
| [Tube Racks](tube_rack.md) | A rack that holds tubes in a grid. Describes the empty rack; the tubes have their own definitions. | 46 |
| [Tip Boxes](pipette_tip_box.md) | A box or stack of pipette tips. Describes the box with its tips; the tip has its own definition. | 45 |
| [Tips](pipette_tip.md) | A single disposable pipette tip. | 33 |
| [Lids](lid.md) | A rigid cover for a plate, tube rack or tip box, including hinged covers. Sealing mats and films are outside this type. Measure a detached lid open side down. For a permanently attached lid, leave measurements that require a loose lid unset. | 32 |

- [Known values](vocabularies.md): well opening shapes, skirt types, cap types and so on.
- [Reference points](reference-points.md): the planes and edges that measurements run between.

## Rules that apply everywhere

- **`null` means the manufacturer did not publish the value.** It is not zero, and not "no".
- **0 means there is none**, such as a flange height of 0 on a plate with no flange.
- **Measure each item on its own** unless the field specifies an assembly. Measure loose lids open side down.
- **Volumes are full to the brim** unless the field specifies a nominal, working or dead volume.
- **Heights start at the resting plane**, the surface the item stands on.
- **X runs along the columns' numbering (length), Y along the rows' lettering (width).**
