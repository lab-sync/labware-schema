# Changelog

## 0.2.0

- Add a standalone Lid type for plates, tube racks and tip boxes. Include drawings of the lid opening,
  cavity depth, stacking pitch and corner notches. Each compatible item references the lid by name.
- Rename 12 properties and their labels across plates, tubes, racks and tip boxes. The updated JSON keys and
  generated model properties apply directly to new definitions.
- Separate well openings, bottom profiles and reservoir floor patterns. C-bottom wells have a flat center with a fillet.
- Describe the centered projection on a plate's long skirt edge by its length and height above the resting plane.
- Record working volume limits, well bottom elevations, radii, tube depth, rack openings, seated heights,
  tip size, mounted length, layer count and compatible catalog references.
- Add empty mass in grams, definition revisions and source revisions to every type.
- Update the reference drawings, shared fixtures and all four language packages.

## 0.1.0

First version: plates, tubes, tube racks, pipette tips and tip boxes, for Python, TypeScript, C# and Rust.
