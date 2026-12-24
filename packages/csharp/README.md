# LabSync.Labware

Definitions of plates, tubes, racks and pipette tips, for .NET 8 and .NET Framework 4.8. Every field is described in the package itself, so your editor shows what it means and how it is measured.

```csharp
using System.Linq;
using System.Text.Json;
using LabSync.Labware;

var plate = JsonSerializer.Deserialize<PlateDefinition>("""{"name": "example", "height_mm": 14.35}""")!;
double? height = plate.HeightMm;    // 14.35
double? depth = plate.WellDepthMm;  // null: the manufacturer did not publish it

var field = LabwareTypes.Plate.Fields.First(f => f.Key == "height_mm");
string label = field.Label;      // "Height (mm)"
string how = field.Measurement;  // "Vertically from the resting plane up to ..."
```

Use System.Text.Json; Newtonsoft.Json does not see the property names. Also included: classes of known values such as
`WellOpeningShapes`, `ReferencePoints`, `LabwareConstants`, and `LabwareSchemas.Read("plate.schema.json")` for the
JSON Schema. Fields the package does not know are kept in `Extra`.
