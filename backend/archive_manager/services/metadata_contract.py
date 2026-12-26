"""Canonical metadata field definitions shared by ComicInfo handling and editors.

The ComicInfo XSD remains authoritative for XML structure. This registry defines
ComicForge field identities, XML mappings, validation semantics, and editor
presentation metadata.
"""
from __future__ import annotations

from typing import Any


FORMAT_OPTIONS = (
    "Annual", "Anthology", "Crossover", "Director's Cut", "Graphic Novel",
    "Hard Cover", "Manga", "One-Shot", "Prestige", "Series",
    "Trade Paperback", "Webcomic",
)
PAGE_TYPES = (
    "FrontCover", "InnerCover", "Roundup", "Story", "Advertisement",
    "Editorial", "Letters", "Preview", "BackCover", "Other", "Deleted",
)

METADATA_GROUPS = (
    {"id": "issue", "label": "Issue", "bulk_label": "Issue"},
    {"id": "credits", "label": "Credits", "bulk_label": "Credits"},
    {"id": "story-content", "label": "Story & Content", "bulk_label": "Story & Content"},
    {"id": "notes-sources", "label": "Notes & Sources", "bulk_label": "Notes & Sources"},
    {"id": "technical-pages", "label": "Technical & Pages", "bulk_label": "Technical"},
)

# Kept in ComicInfo v2.0 serialization order. Editor order is represented
# separately so the UI can retain its established tabs and field sequence.
METADATA_FIELD_DEFINITIONS: tuple[dict[str, Any], ...] = (
    {"field": "title", "xml_tag": "Title", "data_type": "string", "editable": True, "group": "Issue", "label": "Issue title", "group_order": 0, "field_order": 2, "control": "text"},
    {"field": "series", "xml_tag": "Series", "data_type": "string", "editable": True, "group": "Issue", "label": "Series", "group_order": 0, "field_order": 0, "control": "text"},
    {"field": "issue_number", "xml_tag": "Number", "data_type": "string", "editable": True, "group": "Issue", "label": "Issue number", "group_order": 0, "field_order": 1, "control": "text"},
    {"field": "count", "xml_tag": "Count", "data_type": "integer", "editable": True, "group": "Issue", "label": "Series issue count", "group_order": 0, "field_order": 4, "control": "text"},
    {"field": "volume", "xml_tag": "Volume", "data_type": "integer", "editable": True, "group": "Issue", "label": "Volume", "group_order": 0, "field_order": 3, "control": "text"},
    {"field": "alternate_series", "xml_tag": "AlternateSeries", "data_type": "string", "editable": True, "group": "Issue", "label": "Alternate series", "group_order": 0, "field_order": 13, "control": "text"},
    {"field": "alternate_number", "xml_tag": "AlternateNumber", "data_type": "string", "editable": True, "group": "Issue", "label": "Alternate number", "group_order": 0, "field_order": 14, "control": "text"},
    {"field": "alternate_count", "xml_tag": "AlternateCount", "data_type": "integer", "editable": True, "group": "Issue", "label": "Alternate count", "group_order": 0, "field_order": 15, "control": "text"},
    {"field": "summary", "xml_tag": "Summary", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Summary", "group_order": 2, "field_order": 0, "control": "rich_text", "multiline": True},
    {"field": "notes", "xml_tag": "Notes", "data_type": "string", "editable": True, "group": "Notes & Sources", "label": "Notes", "group_order": 3, "field_order": 0, "control": "textarea", "multiline": True},
    {"field": "year", "xml_tag": "Year", "data_type": "integer", "editable": True, "group": "Issue", "label": "Year", "group_order": 0, "field_order": 7, "control": "text"},
    {"field": "month", "xml_tag": "Month", "data_type": "integer", "editable": True, "group": "Issue", "label": "Month", "group_order": 0, "field_order": 8, "control": "text", "constraints": {"minimum": 1, "maximum": 12}},
    {"field": "day", "xml_tag": "Day", "data_type": "integer", "editable": True, "group": "Issue", "label": "Day", "group_order": 0, "field_order": 9, "control": "text", "constraints": {"minimum": 1, "maximum": 31}},
    {"field": "writer", "xml_tag": "Writer", "data_type": "string", "editable": True, "group": "Credits", "label": "Writer", "group_order": 1, "field_order": 0, "control": "text"},
    {"field": "penciller", "xml_tag": "Penciller", "data_type": "string", "editable": True, "group": "Credits", "label": "Penciller", "group_order": 1, "field_order": 1, "control": "text"},
    {"field": "inker", "xml_tag": "Inker", "data_type": "string", "editable": True, "group": "Credits", "label": "Inker", "group_order": 1, "field_order": 2, "control": "text"},
    {"field": "colorist", "xml_tag": "Colorist", "data_type": "string", "editable": True, "group": "Credits", "label": "Colorist", "group_order": 1, "field_order": 3, "control": "text"},
    {"field": "letterer", "xml_tag": "Letterer", "data_type": "string", "editable": True, "group": "Credits", "label": "Letterer", "group_order": 1, "field_order": 4, "control": "text"},
    {"field": "cover_artist", "xml_tag": "CoverArtist", "data_type": "string", "editable": True, "group": "Credits", "label": "Cover artist", "group_order": 1, "field_order": 5, "control": "text"},
    {"field": "editor", "xml_tag": "Editor", "data_type": "string", "editable": True, "group": "Credits", "label": "Editor", "group_order": 1, "field_order": 6, "control": "text"},
    {"field": "publisher", "xml_tag": "Publisher", "data_type": "string", "editable": True, "group": "Issue", "label": "Publisher", "group_order": 0, "field_order": 5, "control": "text"},
    {"field": "imprint", "xml_tag": "Imprint", "data_type": "string", "editable": True, "group": "Issue", "label": "Imprint", "group_order": 0, "field_order": 6, "control": "text"},
    {"field": "genre", "xml_tag": "Genre", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Genre", "group_order": 2, "field_order": 1, "control": "text"},
    {"field": "web", "xml_tag": "Web", "data_type": "string", "editable": True, "group": "Notes & Sources", "label": "Web URL", "group_order": 3, "field_order": 1, "control": "text"},
    {"field": "page_count", "xml_tag": "PageCount", "data_type": "integer", "editable": False, "source": "computed", "constraints": {"minimum": 0}},
    {"field": "language", "xml_tag": "LanguageISO", "data_type": "string", "editable": True, "group": "Issue", "label": "Language (ISO)", "group_order": 0, "field_order": 11, "control": "text"},
    {"field": "format", "xml_tag": "Format", "data_type": "string", "editable": True, "group": "Issue", "label": "Format", "group_order": 0, "field_order": 10, "control": "select", "options": FORMAT_OPTIONS},
    {"field": "black_and_white", "xml_tag": "BlackAndWhite", "data_type": "enum", "editable": True, "group": "Technical & Pages", "label": "Black and white", "group_order": 4, "field_order": 0, "control": "select", "options": ("Unknown", "No", "Yes")},
    {"field": "manga", "xml_tag": "Manga", "data_type": "enum", "editable": True, "group": "Technical & Pages", "label": "Manga", "group_order": 4, "field_order": 1, "control": "select", "options": ("Unknown", "No", "Yes", "YesAndRightToLeft")},
    {"field": "characters", "xml_tag": "Characters", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Characters", "group_order": 2, "field_order": 2, "control": "text"},
    {"field": "teams", "xml_tag": "Teams", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Teams", "group_order": 2, "field_order": 3, "control": "text"},
    {"field": "locations", "xml_tag": "Locations", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Locations", "group_order": 2, "field_order": 4, "control": "text"},
    {"field": "scan_information", "xml_tag": "ScanInformation", "data_type": "string", "editable": True, "group": "Technical & Pages", "label": "Scan information", "group_order": 4, "field_order": 2, "control": "textarea", "multiline": True},
    {"field": "story_arc", "xml_tag": "StoryArc", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Story arc", "group_order": 2, "field_order": 5, "control": "text"},
    {"field": "series_group", "xml_tag": "SeriesGroup", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Series group", "group_order": 2, "field_order": 6, "control": "text"},
    {"field": "age_rating", "xml_tag": "AgeRating", "data_type": "enum", "editable": True, "group": "Issue", "label": "Age rating", "group_order": 0, "field_order": 12, "control": "text", "options": ("Unknown", "Adults Only 18+", "Early Childhood", "Everyone", "Everyone 10+", "G", "Kids to Adults", "M", "MA15+", "Mature 17+", "PG", "R18+", "Rating Pending", "Teen", "X18+")},
    {"field": "community_rating", "xml_tag": "CommunityRating", "data_type": "decimal", "editable": True, "group": "Notes & Sources", "label": "Community rating (0 to 5)", "group_order": 3, "field_order": 2, "control": "text", "constraints": {"minimum": 0, "maximum": 5, "max_decimal_places": 2}},
    {"field": "main_character_or_team", "xml_tag": "MainCharacterOrTeam", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Main character or team", "group_order": 2, "field_order": 7, "control": "text"},
    {"field": "review", "xml_tag": "Review", "data_type": "string", "editable": True, "group": "Story & Content", "label": "Review", "group_order": 2, "field_order": 8, "control": "textarea", "multiline": True},
    {"field": "pages", "xml_tag": "Pages", "data_type": "page_list", "editable": True, "source": "page_editor", "control": "page_list", "label": "Page metadata"},
    {"field": "gtin", "xml_tag": "GTIN", "data_type": "string", "editable": False, "storage": "read_only_extension", "source": "read_only_extension"},
    {"field": "story_arc_number", "xml_tag": "StoryArcNumber", "data_type": "string", "editable": False, "storage": "read_only_extension", "source": "read_only_extension"},
)

METADATA_FIELDS_BY_ID = {item["field"]: item for item in METADATA_FIELD_DEFINITIONS}
COMICINFO_FIELD_TAGS = {
    item["field"]: item["xml_tag"]
    for item in METADATA_FIELD_DEFINITIONS
    if item.get("xml_tag") and item.get("field") != "pages"
    and item.get("storage", "comicinfo") == "comicinfo"
}
READ_ONLY_EXTENSION_TAGS = {
    item["field"]: item["xml_tag"]
    for item in METADATA_FIELD_DEFINITIONS
    if item.get("storage") == "read_only_extension"
}
INTEGER_FIELDS = {
    item["field"] for item in METADATA_FIELD_DEFINITIONS
    if item["data_type"] == "integer"
}
YES_NO = set(METADATA_FIELDS_BY_ID["black_and_white"]["options"])
MANGA = set(METADATA_FIELDS_BY_ID["manga"]["options"])
AGE_RATINGS = set(METADATA_FIELDS_BY_ID["age_rating"]["options"])


def _public_field(item: dict[str, Any]) -> dict[str, Any]:
    return {
        key: list(value) if isinstance(value, tuple) else value
        for key, value in item.items()
        if key not in {"group_order", "field_order"}
    }


def get_metadata_field_contract() -> dict[str, Any]:
    """Return a JSON-safe metadata contract for the single and bulk editors."""
    groups = []
    for group in METADATA_GROUPS:
        fields = [
            _public_field(item)
            for item in METADATA_FIELD_DEFINITIONS
            if item.get("group") == group["label"] and item.get("editable")
        ]
        fields.sort(key=lambda item: next(
            definition["field_order"]
            for definition in METADATA_FIELD_DEFINITIONS
            if definition["field"] == item["field"]
        ))
        groups.append({**group, "fields": fields})
    return {
        "groups": groups,
        "fields": [_public_field(item) for item in METADATA_FIELD_DEFINITIONS],
        "format_options": list(FORMAT_OPTIONS),
        "page_types": list(PAGE_TYPES),
    }
