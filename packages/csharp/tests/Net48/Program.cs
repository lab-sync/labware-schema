using System;
using System.Text.Json;
using LabSync.Labware;

internal static class Program
{
    private static void Main()
    {
        var plate = JsonSerializer.Deserialize<PlateDefinition>("{\"name\": \"x\", \"height_mm\": 14.35}");
        Console.WriteLine($"{LabwareTypes.Plate.Title}: {plate.HeightMm} mm, {WellOpeningShapes.Circular}");
    }
}
