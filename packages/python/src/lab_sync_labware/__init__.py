"""Definitions of plates, lids, tubes, tube racks, pipette tips and tip boxes from one shared schema."""

import json
from importlib.resources import files
from typing import Any

from lab_sync_labware.data import *  # noqa: F403 - the generated tables, all public
from lab_sync_labware.data import LABWARE_TYPES
from lab_sync_labware.data import SCHEMA_VERSION as __version__  # noqa: F401
from lab_sync_labware.drawing import DRAWING_VIEWS as DRAWING_VIEWS
from lab_sync_labware.drawing import THEMES as THEMES
from lab_sync_labware.drawing import assumed_fields as assumed_fields
from lab_sync_labware.drawing import draw_labware as draw_labware
from lab_sync_labware.models import *  # noqa: F403 - the generated models
from lab_sync_labware.types import LabwareField as LabwareField
from lab_sync_labware.types import LabwareType as LabwareType
from lab_sync_labware.types import VocabularyValue as VocabularyValue
from lab_sync_labware.types import WellGrid as WellGrid


def labware_type(slug: str) -> LabwareType | None:
    """The labware type called ``slug``, by its own name or an alias, or ``None``."""
    wanted = slug.strip().lower()
    return next((t for t in LABWARE_TYPES if wanted == t.slug or wanted in t.aliases), None)


def load_schema(name: str) -> dict[str, Any]:
    """One of the source schema files, such as ``plate.schema.json``."""
    return json.loads((files("lab_sync_labware") / "schema" / name).read_text(encoding="utf-8"))
