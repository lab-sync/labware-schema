using System.Globalization;
using System.Text.Json;
using System.Text.Json.Nodes;
using Microsoft.VisualStudio.TestTools.UnitTesting;

namespace LabSync.Labware.Tests;

/// <summary>Every record in <c>fixtures/</c> must behave the same here as in the other languages.</summary>
[TestClass]
public class LabwareTests
{
    private static readonly Dictionary<string, Type> Definitions = new()
    {
        ["plate"] = typeof(PlateDefinition),
        ["lid"] = typeof(LidDefinition),
        ["tube"] = typeof(TubeDefinition),
        ["tube_rack"] = typeof(TubeRackDefinition),
        ["pipette_tip"] = typeof(PipetteTipDefinition),
        ["pipette_tip_box"] = typeof(PipetteTipBoxDefinition),
    };

    private static JsonArray Read(string path) => JsonNode.Parse(File.ReadAllText(path))!.AsArray();

    private static JsonObject Complete(string slug, JsonObject record)
    {
        var result = new JsonObject { ["description"] = "" };
        foreach (var f in LabwareTypes.All.Single(t => t.Slug == slug).Fields)
        {
            result[f.Key] = JsonSerializer.SerializeToNode(f.DefaultValue);
        }
        foreach (var pair in record)
        {
            result[pair.Key] = pair.Value?.DeepClone();
        }
        return result;
    }

    private static void RoundTrip(JsonNode item)
    {
        var slug = (string)item["type"]!;
        var record = item["record"]!.AsObject();
        var definition = JsonSerializer.Deserialize(record, Definitions[slug]);
        var written = JsonSerializer.SerializeToNode(definition, Definitions[slug]);
        Assert.IsTrue(Same(Complete(slug, record), written), $"{record["name"]}\n{written}");
    }

    // JsonNode.DeepEquals compares the text of numbers, so 9 and 9.0 would differ.
    private static bool Same(JsonNode? a, JsonNode? b) => (a, b) switch
    {
        (null, null) => true,
        (JsonObject x, JsonObject y) => x.Count == y.Count && x.All(p => y.ContainsKey(p.Key) && Same(p.Value, y[p.Key])),
        (JsonArray x, JsonArray y) => x.Count == y.Count && x.Zip(y).All(p => Same(p.First, p.Second)),
        (JsonValue x, JsonValue y) when x.GetValueKind() == JsonValueKind.Number && y.GetValueKind() == JsonValueKind.Number
            => Number(x) == Number(y),
        _ => JsonNode.DeepEquals(a, b),
    };

    private static double Number(JsonValue value) => double.Parse(value.ToJsonString(), CultureInfo.InvariantCulture);

    [TestMethod]
    public void ValidRecordsRoundTrip()
    {
        foreach (var item in Read("fixtures/valid.json"))
        {
            RoundTrip(item!);
        }
    }

    [TestMethod]
    public void InvalidRecordsAreRefused()
    {
        foreach (var item in Read("fixtures/invalid.json"))
        {
            Assert.ThrowsException<JsonException>(
                () => JsonSerializer.Deserialize(item!["record"], Definitions[(string)item["type"]!]),
                (string)item!["reason"]!);
        }
    }

    /// <summary>More valid records, such as a whole catalog, in the format of <c>valid.json</c>.</summary>
    [TestMethod]
    public void ExtraRecordsRoundTrip()
    {
        if (Environment.GetEnvironmentVariable("LABWARE_RECORDS") is { Length: > 0 } path)
        {
            foreach (var item in Read(path))
            {
                RoundTrip(item!);
            }
        }
    }

    [TestMethod]
    public void StandaloneLid()
    {
        var lid = JsonSerializer.Deserialize<LidDefinition>(
            """{"name": "example_lid", "lid_type": "loose", "vented": false, "default_grip_offset_mm": 3.5}""")!;
        foreach (var alias in new[] { "plate_lid", "rack_lid", "tip_box_lid" })
        {
            Assert.AreSame(LabwareTypes.Lid, LabwareTypes.All.Single(t => t.Aliases.Contains(alias)));
        }
        Assert.AreEqual("loose", lid.LidType);
        Assert.IsTrue(lid.Vented is false);
        Assert.IsNull(lid.InnerDepthMm);
        Assert.AreEqual(3.5, lid.DefaultGripOffsetMm);
    }

    [TestMethod]
    public void TipBoxCatalogNames()
    {
        var box = JsonSerializer.Deserialize<PipetteTipBoxDefinition>("""
            {
              "name": "box", "reference_tip_name": "tip", "compatible_tip_names": ["tip"],
              "compatible_lid_names": ["low_lid", "high_lid"], "reference_lid_name": "high_lid"
            }
            """)!;
        Assert.AreEqual("tip", box.ReferenceTipName);
        Assert.AreEqual(box.ReferenceTipName, box.CompatibleTipNames.Single());
        Assert.AreEqual(box.CompatibleLidNames[1], box.ReferenceLidName);
    }

    [TestMethod]
    public void ReferenceValidationAfterEdit()
    {
        var rack = new TubeRackDefinition { Name = "rack", ReferenceTubeName = "tube" };
        rack.CompatibleTubeNames.Add("tube");
        rack.ValidateReferences();

        rack.CompatibleTubeNames[0] = "Tube";
        var error = Assert.ThrowsException<JsonException>(() => rack.ValidateReferences());
        StringAssert.Contains(error.Message, "reference_tube_name");
        StringAssert.Contains(error.Message, "compatible_tube_names");
        Assert.ThrowsException<JsonException>(() => JsonSerializer.Serialize(rack));

        rack.ReferenceTubeName = "";
        rack.ValidateReferences();
    }

    [TestMethod]
    public void EverySchemaFileCanBeRead()
    {
        foreach (var type in LabwareTypes.All)
        {
            var schema = JsonNode.Parse(LabwareSchemas.Read(type.Slug + ".schema.json"))!;
            CollectionAssert.AreEqual(
                new[] { "name", "description" }.Concat(type.Fields.Select(f => f.Key)).ToArray(),
                schema["properties"]!.AsObject().Select(p => p.Key).ToArray());
        }
        Assert.ThrowsException<FileNotFoundException>(() => LabwareSchemas.Read("nonsense.json"));
    }
}
