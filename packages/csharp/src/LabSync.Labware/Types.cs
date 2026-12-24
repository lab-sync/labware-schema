using System.Collections.Generic;
using System.IO;

namespace LabSync.Labware;

/// <summary>One field of a labware type.</summary>
public sealed class LabwareField
{
    internal LabwareField(
        string key, string label, string group, string kind, string unit, bool nullable, object? defaultValue,
        string suggested, bool inferable, string vocabulary, string description, string measurement,
        string measuredFrom, string measuredTo, string notToConfuse, string standard)
    {
        Key = key;
        Label = label;
        Group = group;
        Kind = kind;
        Unit = unit;
        Nullable = nullable;
        DefaultValue = defaultValue;
        Suggested = suggested;
        Inferable = inferable;
        Vocabulary = vocabulary;
        Description = description;
        Measurement = measurement;
        MeasuredFrom = measuredFrom;
        MeasuredTo = measuredTo;
        NotToConfuse = notToConfuse;
        Standard = standard;
    }

    /// <summary>Name in a record, such as <c>height_mm</c>.</summary>
    public string Key { get; }

    /// <summary>Name shown to people, such as "Height (mm)". Never changes: some apps store values under it.</summary>
    public string Label { get; }

    /// <summary>Heading the field is shown under.</summary>
    public string Group { get; }

    /// <summary>string, integer, number, boolean, list (of strings) or url.</summary>
    public string Kind { get; }

    /// <summary>mm, um, uL, C or empty.</summary>
    public string Unit { get; }

    /// <summary>Whether null is allowed. It means the manufacturer did not publish the value.</summary>
    public bool Nullable { get; }

    /// <summary>Value when a record leaves the field out: null, a string, a bool or an empty string array.</summary>
    public object? DefaultValue { get; }

    /// <summary>Typical value a form may offer. Never applied to stored data.</summary>
    public string Suggested { get; }

    /// <summary>Whether a drawing may stand in its own value for a missing one, and must then say so.</summary>
    public bool Inferable { get; }

    /// <summary>Name of the vocabulary of known values, or empty.</summary>
    public string Vocabulary { get; }

    /// <summary>What the field is.</summary>
    public string Description { get; }

    /// <summary>How it is measured, or empty.</summary>
    public string Measurement { get; }

    /// <summary>Where the measurement starts, a name in <see cref="ReferencePoints"/>.</summary>
    public string MeasuredFrom { get; }

    /// <summary>Where the measurement ends.</summary>
    public string MeasuredTo { get; }

    /// <summary>What the field is not, when another is easily mistaken for it.</summary>
    public string NotToConfuse { get; }

    /// <summary>The ANSI/SLAS section that defines the same thing, or empty.</summary>
    public string Standard { get; }
}

/// <summary>One labware type. Name and Description, which every record has, are not in its field list.</summary>
public sealed class LabwareType
{
    internal LabwareType(
        string slug, string title, string titlePlural, string description, string[] aliases, string[] detectFields,
        string[] defaultColumns, LabwareField[] fields)
    {
        Slug = slug;
        Title = title;
        TitlePlural = titlePlural;
        Description = description;
        Aliases = aliases;
        DetectFields = detectFields;
        DefaultColumns = defaultColumns;
        Fields = fields;
    }

    /// <summary>Identifier, such as <c>tube_rack</c>.</summary>
    public string Slug { get; }

    /// <summary>Name for one item.</summary>
    public string Title { get; }

    /// <summary>Name for several items.</summary>
    public string TitlePlural { get; }

    /// <summary>What the type covers.</summary>
    public string Description { get; }

    /// <summary>Other names the type goes by.</summary>
    public IReadOnlyList<string> Aliases { get; }

    /// <summary>Fields whose presence identifies the type in a raw record.</summary>
    public IReadOnlyList<string> DetectFields { get; }

    /// <summary>Fields a table shows unless told otherwise.</summary>
    public IReadOnlyList<string> DefaultColumns { get; }

    /// <summary>The fields, in display order.</summary>
    public IReadOnlyList<LabwareField> Fields { get; }
}

/// <summary>One known value of a categorical field.</summary>
public sealed class VocabularyValue
{
    internal VocabularyValue(string value, string description, string family, int featureCount, string featureLayout)
    {
        Value = value;
        Description = description;
        Family = family;
        FeatureCount = featureCount;
        FeatureLayout = featureLayout;
    }

    /// <summary>The value as stored.</summary>
    public string Value { get; }

    /// <summary>What it means.</summary>
    public string Description { get; }

    /// <summary>For bottom shapes, the geometry shared by several names, such as "conical".</summary>
    public string Family { get; }

    /// <summary>For a patterned reservoir floor, the total number of pyramids or troughs; otherwise 0.</summary>
    public int FeatureCount { get; }

    /// <summary>"grid", "row" or "column" for a patterned floor; otherwise empty.</summary>
    public string FeatureLayout { get; }
}

/// <summary>The layout of a common well count.</summary>
public sealed class WellGrid
{
    internal WellGrid(int wells, int rows, int columns, double? pitchMm, bool standard, string? labwareFormat)
    {
        Wells = wells;
        Rows = rows;
        Columns = columns;
        PitchMm = pitchMm;
        Standard = standard;
        LabwareFormat = labwareFormat;
    }

    /// <summary>Number of wells.</summary>
    public int Wells { get; }

    /// <summary>Number of rows.</summary>
    public int Rows { get; }

    /// <summary>Number of columns.</summary>
    public int Columns { get; }

    /// <summary>Center-to-center spacing, or null for a single well.</summary>
    public double? PitchMm { get; }

    /// <summary>Whether ANSI/SLAS sets the pitch, rather than custom.</summary>
    public bool Standard { get; }

    /// <summary>Usual value of the Format field, or null.</summary>
    public string? LabwareFormat { get; }
}

/// <summary>The schema files this package was generated from.</summary>
public static class LabwareSchemas
{
    /// <summary>Text of a schema file, such as <c>plate.schema.json</c>.</summary>
    /// <exception cref="FileNotFoundException">There is no such file.</exception>
    public static string Read(string name)
    {
        using var stream = typeof(LabwareSchemas).Assembly.GetManifestResourceStream("schema/" + name)
            ?? throw new FileNotFoundException("No such labware schema file.", name);
        using var reader = new StreamReader(stream);
        return reader.ReadToEnd();
    }
}
