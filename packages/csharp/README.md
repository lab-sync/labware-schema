# LabSync.Labware

This package describes plates, lids, tubes, tube racks, pipette tips and tip boxes in .NET 8 and .NET Framework 4.8. Your editor shows each field’s meaning and how to measure it.

[labware-db.com](https://labware-db.com) and Lab Sync's software both use the
[labware schema](https://github.com/lab-sync/labware-schema) behind this package. It is intended as a general, open and
comprehensive labware schema, so that instruments and software across the life sciences can describe labware
consistently. We welcome community contributions: see the
[contribution guide](https://github.com/lab-sync/labware-schema/blob/main/CONTRIBUTING.md).

```csharp
using System.Linq;
using System.Text.Json;
using LabSync.Labware;

var plate = JsonSerializer.Deserialize<PlateDefinition>("""{"name": "example", "height_mm": 14.35}""")!;
double? height = plate.HeightMm;    // 14.35
double? depth = plate.WellDepthMm;  // null: the manufacturer did not publish it

var lid = new LidDefinition { Name = "example_lid", LidType = "loose", HeightMm = 8.0 };
plate.CompatibleLidNames.Add(lid.Name);
plate.ReferenceLidName = lid.Name;
plate.LiddedHeightMm = 16.5;
plate.ValidateReferences();

var field = LabwareTypes.Plate.Fields.First(f => f.Key == "height_mm");
string label = field.Label;      // "Height (mm)"
string how = field.Measurement;  // "Vertically from the resting plane up to ..."
```

System.Text.Json checks references when reading and writing. Call `ValidateReferences()` to check edits
before serialization. A nonempty lid, tube or tip reference must exactly match a name in its corresponding
compatibility list. Leave the reference empty if unknown.

The plate's `ReferenceLidName` identifies the lid used for assembled measurements, regardless of list order.
Measure `DefaultGripOffsetMm` on the loose lid from its own resting plane. Measure the plate's
`DefaultLidGripOffsetMm` from the plate's resting plane with that lid seated.

Use System.Text.Json; Newtonsoft.Json does not see the property names. Also included: classes of known values such as
`WellOpeningShapes`, `ReferencePoints`, `LabwareConstants`, and `LabwareSchemas.Read("plate.schema.json")` for the
JSON Schema. Fields the package does not know are kept in `Extra`.
