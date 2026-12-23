"""The shapes of the data tables."""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True, kw_only=True)
class LabwareField:
    """One field of a labware type.

    Attributes:
        key: Name in a record, such as ``height_mm``.
        label: Name shown to people, such as ``Height (mm)``. Never changes: some apps store values under it.
        group: Heading the field is shown under.
        kind: ``string``, ``integer``, ``number``, ``boolean``, ``list`` (of strings) or ``url``.
        unit: ``mm``, ``um``, ``uL``, ``C`` or empty.
        nullable: Whether ``None`` is allowed. It means the manufacturer did not publish the value.
        default: Value when a record leaves the field out. An empty tuple for a list.
        suggested: Typical value a form may offer. Never applied to stored data.
        inferable: Whether a drawing may stand in its own value for a missing one, and must then say so.
        vocabulary: Name in ``VOCABULARIES`` of the known values, or empty.
        description: What the field is.
        measurement: How it is measured, or empty.
        measured_from: Where the measurement starts, a name in ``REFERENCE_POINTS``.
        measured_to: Where the measurement ends.
        not_to_confuse: What the field is not, when another is easily mistaken for it.
        standard: The ANSI/SLAS section that defines the same thing, or empty.
    """

    key: str
    label: str
    group: str
    kind: str
    description: str
    default: str | bool | tuple[()] | None = None
    unit: str = ""
    nullable: bool = False
    suggested: str = ""
    inferable: bool = False
    vocabulary: str = ""
    measurement: str = ""
    measured_from: str = ""
    measured_to: str = ""
    not_to_confuse: str = ""
    standard: str = ""


@dataclass(frozen=True, slots=True, kw_only=True)
class LabwareType:
    """One labware type and its fields. ``name`` and ``description``, which every record has, are not listed."""

    slug: str
    title: str
    title_plural: str
    description: str
    aliases: tuple[str, ...]
    detect_fields: tuple[str, ...]
    default_columns: tuple[str, ...]
    fields: tuple[LabwareField, ...]

    def field(self, key: str) -> LabwareField | None:
        """The field named ``key``, or ``None``."""
        return next((f for f in self.fields if f.key == key), None)

    def missing_inferable(self, record: Mapping[str, Any]) -> list[str]:
        """Keys of the inferable fields that ``record`` has no value for."""
        return [f.key for f in self.fields if f.inferable and record.get(f.key) is None]


@dataclass(frozen=True, slots=True, kw_only=True)
class VocabularyValue:
    """One known value of a categorical field.

    Attributes:
        value: The value as stored.
        description: What it means.
        family: For bottom shapes, the geometry shared by several names, such as ``conical``.
        feature_count: For a patterned reservoir floor, the total number of pyramids or troughs.
        feature_layout: ``grid``, ``row`` or ``column`` for a patterned floor.
    """

    value: str
    description: str
    family: str = ""
    feature_count: int = 0
    feature_layout: str = ""


@dataclass(frozen=True, slots=True, kw_only=True)
class WellGrid:
    """The layout of a common well count. ``standard`` is true where ANSI/SLAS sets the pitch."""

    wells: int
    rows: int
    columns: int
    pitch_mm: float | None
    standard: bool
    labware_format: str | None
