# LabSync.Labware

This package describes plates, lids, tubes, tube racks, pipette tips and tip boxes in .NET 8 and .NET Framework 4.8. Your editor shows each field’s meaning and how to measure it.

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

var field = LabwareTypes.Plate.Fields.First(f => f.Key == "height_mm");
string label = field.Label;      // "Height (mm)"
string how = field.Measurement;  // "Vertically from the resting plane up to ..."
```

The plate's `ReferenceLidName` identifies the lid used for assembled measurements, regardless of list order.
Measure `DefaultGripOffsetMm` on the loose lid from its own resting plane. Measure the plate's
`DefaultLidGripOffsetMm` from the plate's resting plane with that lid seated.

Use System.Text.Json; Newtonsoft.Json does not see the property names. Also included: classes of known values such as
`WellOpeningShapes`, `ReferencePoints`, `LabwareConstants`, and `LabwareSchemas.Read("plate.schema.json")` for the
JSON Schema. Fields the package does not know are kept in `Extra`.
