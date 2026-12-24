#!/usr/bin/env python3
"""Compare a live Deliverables or FYI table against the template.

Reports fields that are missing, found under another name (the template's
also_called list, such as Document Name for Name), have the wrong type, are missing select options, or have
the wrong date format. Extra fields are listed but do not fail the check: a client may add
their own. Exit code 0 when the table matches, 1 when it does not.

Live input, either:
  --live fields.json          a JSON list of fields with name, type and options (or config),
                              such as the airtable-pat describe_table output's "fields"
  --names a.json --schema b.json --table-id tblXXX
                              the Airtable connector's list_tables_for_base output (names)
                              plus its get_table_schema output (options), merged by field ID

  python3 check_schema.py --table deliverables --client "Example Client" --topics "A, B" --live fields.json
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_template as rt  # noqa: E402


def merge_connector_output(names, schema, table_id):
    table = next(t for t in names["tables"] if t["id"] == table_id)
    config = {}
    for t in schema["tables"]:
        if t.get("tableId") == table_id:
            config = {f["id"]: f.get("config") for f in t["fields"]}
    merged = []
    for f in table["fields"]:
        m = {"id": f["id"], "name": f["name"], "type": f["type"]}
        if config.get(f["id"]):
            m["options"] = config[f["id"]]
        merged.append(m)
    return merged


def _opts(f):
    return f.get("options") or f.get("config") or {}


def compare(rendered_table, live_fields):
    want = rendered_table["create_table"]["fields"] + rendered_table["create_field"]
    live = {f["name"].strip().lower(): f for f in live_fields}
    aliases = rendered_table.get("also_called", {})
    report = {"missing_fields": [], "renamed_fields": [], "type_mismatches": [], "choice_mismatches": [], "date_format_mismatches": [], "extra_fields": []}
    matched = set()
    for w in want:
        f = live.get(w["name"].lower())
        if not f:
            f = next((live[a.lower()] for a in aliases.get(w["name"], []) if a.lower() in live), None)
            if f:
                report["renamed_fields"].append({"field": w["name"], "live": f["name"]})
        if not f:
            report["missing_fields"].append(w["name"])
            continue
        matched.add(f["name"].strip().lower())
        if f["type"] != w["type"]:
            report["type_mismatches"].append({"field": w["name"], "want": w["type"], "live": f["type"]})
            continue
        wo, lo = _opts(w), _opts(f)
        if "choices" in wo:
            have = {c["name"].strip().lower() for c in lo.get("choices", [])}
            missing = [c["name"] for c in wo["choices"] if c["name"].lower() not in have]
            if missing:
                report["choice_mismatches"].append({"field": w["name"], "missing": missing})
        if "dateFormat" in wo:
            live_fmt = (lo.get("dateFormat") or {}).get("name")
            if live_fmt != wo["dateFormat"]["name"]:
                report["date_format_mismatches"].append({"field": w["name"], "want": wo["dateFormat"]["name"], "live": live_fmt})
    report["extra_fields"] = [f["name"] for f in live_fields if f["name"].strip().lower() not in matched]
    report["ok"] = not (report["missing_fields"] or report["type_mismatches"] or report["choice_mismatches"] or report["date_format_mismatches"])
    return report


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--table", required=True, choices=["deliverables", "fyi"])
    p.add_argument("--client", required=True)
    p.add_argument("--topics", required=True)
    p.add_argument("--provider", default="XRAY")
    p.add_argument("--live")
    p.add_argument("--names")
    p.add_argument("--schema")
    p.add_argument("--table-id")
    a = p.parse_args(argv)
    if a.live:
        live = json.loads(Path(a.live).read_text())
        live = live.get("fields", live) if isinstance(live, dict) else live
    elif a.names and a.schema and a.table_id:
        live = merge_connector_output(json.loads(Path(a.names).read_text()), json.loads(Path(a.schema).read_text()), a.table_id)
    else:
        p.error("give --live, or --names with --schema and --table-id")
    report = compare(rt.render(a.client, a.topics.split(","), a.provider)[a.table], live)
    print(json.dumps(report, indent=1))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
