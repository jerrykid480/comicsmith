from fastapi.testclient import TestClient

from archive_manager.main import app
from archive_manager.services.comicinfo_xml import FIELD_TAGS, READ_ONLY_EXTENSION_TAGS
from archive_manager.services.metadata_contract import METADATA_FIELD_DEFINITIONS, get_metadata_field_contract

client = TestClient(app)


def test_metadata_contract_covers_every_comicinfo_field_mapping() -> None:
    contract = get_metadata_field_contract()
    declared_tags = {
        item["field"]: item["xml_tag"]
        for item in contract["fields"]
        if item.get("xml_tag") and item.get("field") != "pages"
        and item.get("storage", "comicinfo") == "comicinfo"
    }
    assert declared_tags == FIELD_TAGS
    extension_tags = {
        item["field"]: item["xml_tag"]
        for item in contract["fields"]
        if item.get("storage") == "read_only_extension"
    }
    assert extension_tags == READ_ONLY_EXTENSION_TAGS


def test_editor_groups_cover_each_editable_scalar_field_once() -> None:
    contract = get_metadata_field_contract()
    grouped = [
        field["field"]
        for group in contract["groups"]
        for field in group["fields"]
    ]
    expected = {
        item["field"]
        for item in METADATA_FIELD_DEFINITIONS
        if item.get("editable") and item.get("group")
    }
    assert len(grouped) == len(set(grouped))
    assert set(grouped) == expected
    assert len(grouped) == 38


def test_contract_marks_computed_and_read_only_fields_explicitly() -> None:
    fields = {item["field"]: item for item in get_metadata_field_contract()["fields"]}
    assert fields["page_count"]["editable"] is False
    assert fields["page_count"]["source"] == "computed"
    assert fields["pages"]["editable"] is True
    assert fields["pages"]["control"] == "page_list"
    assert fields["gtin"]["editable"] is False
    assert fields["story_arc_number"]["editable"] is False


def test_metadata_field_contract_endpoint_returns_editor_definitions() -> None:
    response = client.get("/api/comics/metadata-fields")

    assert response.status_code == 200
    payload = response.json()
    assert [group["label"] for group in payload["groups"]] == [
        "Issue", "Credits", "Story & Content", "Notes & Sources", "Technical & Pages",
    ]
    assert payload["groups"][-1]["bulk_label"] == "Technical"
    assert "Annual" in payload["format_options"]
    assert "FrontCover" in payload["page_types"]
