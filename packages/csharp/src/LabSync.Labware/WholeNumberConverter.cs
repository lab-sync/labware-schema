using System;
using System.Text.Json;
using System.Text.Json.Serialization;

namespace LabSync.Labware;

/// <summary>Reads a count written as 8.0 as well as 8. JSON has one kind of number, so both are valid.</summary>
internal sealed class WholeNumberConverter : JsonConverter<int?>
{
    public override int? Read(ref Utf8JsonReader reader, Type typeToConvert, JsonSerializerOptions options)
    {
        if (reader.TokenType == JsonTokenType.Null)
        {
            return null;
        }
        if (reader.TokenType == JsonTokenType.Number)
        {
            if (reader.TryGetInt32(out var whole))
            {
                return whole;
            }
            if (reader.TryGetDouble(out var number) && number == Math.Floor(number)
                && number >= int.MinValue && number <= int.MaxValue)
            {
                return (int)number;
            }
        }
        throw new JsonException("Expected a whole number.");
    }

    public override void Write(Utf8JsonWriter writer, int? value, JsonSerializerOptions options)
    {
        if (value is { } number)
        {
            writer.WriteNumberValue(number);
        }
        else
        {
            writer.WriteNullValue();
        }
    }
}
