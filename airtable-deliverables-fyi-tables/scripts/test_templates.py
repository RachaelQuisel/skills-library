"""Tests for render_template.py and check_schema.py. Run: python3 -m pytest -q scripts/"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

import render_template as rt  # noqa: E402
import check_schema as cs  # noqa: E402

TOPICS = ["Order Tracker", "Vendor Letters"]


def test_render_fills_client_name_everywhere():
    out = rt.render("Acme Co", TOPICS)
    text = json.dumps(out)
    assert "{{" not in text
    assert "Acme Co" in out["deliverables"]["create_table"]["description"]


def test_render_provider_defaults_to_xray_and_can_change():
    xray = json.dumps(rt.render("Acme Co", TOPICS))
    assert "XRAY" in xray
    mine = json.dumps(rt.render("Example Property", TOPICS, provider="Rachael"))
    assert "XRAY" not in mine and "Rachael" in mine


def test_render_topics_get_other_last_without_duplicates():
    out = rt.render("Acme Co", TOPICS + ["Other", "other "])
    topic = next(f for f in out["fyi"]["create_table"]["fields"] if f["name"] == "Topic")
    assert [c["name"] for c in topic["options"]["choices"]] == TOPICS + ["Other"]


def test_render_keeps_created_out_of_create_table():
    out = rt.render("Acme Co", TOPICS)
    names = [f["name"] for f in out["deliverables"]["create_table"]["fields"]]
    assert "Created" not in names
    assert [f["name"] for f in out["deliverables"]["create_field"]] == ["Created"]
    assert len(names) == 15
    assert len(out["fyi"]["create_table"]["fields"]) == 10


def test_render_rejects_empty_client_or_topics():
    with pytest.raises(ValueError):
        rt.render("  ", TOPICS)
    with pytest.raises(ValueError):
        rt.render("Acme Co", [])


def test_render_markdown_lists_every_field():
    md = rt.render_markdown(rt.render("Acme Co", TOPICS))
    for name in ["Copy Held", "Date Delivered", "Version / Updated", "Attachments", "Created"]:
        assert name in md


def live_from_template(key, client="Acme Co"):
    """Build a 'live' field list shaped like the Airtable metadata API from the rendered template."""
    t = rt.render(client, TOPICS)[key]
    fields = [dict(f) for f in t["create_table"]["fields"] + t["create_field"]]
    for f in fields:
        f["id"] = "fld" + f["name"].replace(" ", "")[:14].ljust(14, "x")
    return fields


def test_check_passes_on_matching_schema():
    report = cs.compare(rt.render("Acme Co", TOPICS)["deliverables"], live_from_template("deliverables"))
    assert report["ok"], report


def test_check_reports_missing_wrong_type_and_missing_choice():
    live = live_from_template("deliverables")
    live = [f for f in live if f["name"] != "Link"]
    for f in live:
        if f["name"] == "Notes":
            f["type"] = "singleLineText"
        if f["name"] == "Status":
            f["options"] = {"choices": [{"name": "Draft"}, {"name": "Shared"}]}
    report = cs.compare(rt.render("Acme Co", TOPICS)["deliverables"], live)
    assert not report["ok"]
    assert "Link" in report["missing_fields"]
    assert any(m["field"] == "Notes" for m in report["type_mismatches"])
    assert any(m["field"] == "Status" and "In review" in m["missing"] for m in report["choice_mismatches"])


def test_render_keeps_other_names_out_of_payloads():
    out = rt.render("Acme Co", TOPICS)["deliverables"]
    assert all("also_called" not in f for f in out["create_table"]["fields"])
    assert "Document Name" in out["also_called"]["Name"]


def test_check_matches_fields_under_other_names_and_checks_their_options():
    live = live_from_template("deliverables")
    for f in live:
        if f["name"] == "Name":
            f["name"] = "Document Name"
        if f["name"] == "Type":
            f["name"] = "Document Type"
            f["options"] = {"choices": [{"name": "PRD"}, {"name": "Other"}]}
    report = cs.compare(rt.render("Acme Co", TOPICS)["deliverables"], live)
    assert "Name" not in report["missing_fields"]
    assert {"field": "Name", "live": "Document Name"} in report["renamed_fields"]
    assert "Document Name" not in report["extra_fields"]
    assert any(m["field"] == "Type" and "Dashboard" in m["missing"] for m in report["choice_mismatches"])


def test_check_lists_extra_fields_without_failing():
    live = live_from_template("fyi") + [{"id": "fldExtra", "name": "Owner", "type": "singleLineText"}]
    report = cs.compare(rt.render("Acme Co", TOPICS)["fyi"], live)
    assert report["ok"]
    assert report["extra_fields"] == ["Owner"]


def test_check_merges_connector_names_and_schema_config():
    names = {"tables": [{"id": "tblA", "name": "FYI", "fields": [{"id": "fld1", "name": "Audience", "type": "singleSelect"}]}]}
    schema = {"tables": [{"tableId": "tblA", "fields": [{"id": "fld1", "type": "singleSelect", "config": {"choices": [{"id": "sel1", "name": "Staff"}]}}]}]}
    merged = cs.merge_connector_output(names, schema, "tblA")
    assert merged == [{"id": "fld1", "name": "Audience", "type": "singleSelect", "options": {"choices": [{"id": "sel1", "name": "Staff"}]}}]


def test_render_cli_writes_json():
    r = subprocess.run([sys.executable, str(HERE / "render_template.py"), "--client", "Acme Co", "--topics", "A, B"],
                       capture_output=True, text=True, check=True)
    out = json.loads(r.stdout)
    assert set(out) == {"deliverables", "fyi"}
