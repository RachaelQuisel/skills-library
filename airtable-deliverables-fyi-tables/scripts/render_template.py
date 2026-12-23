#!/usr/bin/env python3
"""Fill in the Deliverables and FYI table template for one client.

Prints JSON with, for each table, the create_table payload (name, description, fields)
and the create_field payloads to send after the table exists (Deliverables: Created).
With --markdown, prints a field list to build the tables by hand in the Airtable interface.

  python3 render_template.py --client "Example Client" --topics "Order Tracker, Vendor Letters"
  python3 render_template.py --client "Example Client" --topics "..." --markdown
  python3 render_template.py --client "Example Property" --topics "..." --provider "Rachael"
"""
import argparse
import copy
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "references" / "table-templates.json"


def _fill(value, client, provider="XRAY"):
    if isinstance(value, str):
        return value.replace("{{CLIENT}}", client).replace("{{PROVIDER}}", provider)
    if isinstance(value, list):
        return [_fill(v, client, provider) for v in value]
    if isinstance(value, dict):
        return {k: _fill(v, client, provider) for k, v in value.items()}
    return value


def _topic_choices(topics):
    seen, choices = set(), []
    for t in topics:
        t = t.strip()
        if not t or t.lower() == "other" or t.lower() in seen:
            continue
        seen.add(t.lower())
        choices.append({"name": t})
    choices.append({"name": "Other"})
    return choices


def render(client, topics, provider="XRAY", template_path=TEMPLATE):
    client = (client or "").strip()
    provider = (provider or "").strip() or "XRAY"
    if not client:
        raise ValueError("client name is empty")
    if not [t for t in topics if t.strip() and t.strip().lower() != "other"]:
        raise ValueError("give at least one FYI topic besides Other")
    tpl = json.loads(Path(template_path).read_text())
    out = {}
    for table in tpl["tables"]:
        fields, also_called = [], {}
        for f in table["fields"]:
            f = copy.deepcopy(f)
            if "also_called" in f:
                also_called[f["name"]] = f.pop("also_called")
            if f.get("options", {}).get("choices") == "{{TOPICS}}":
                f["options"]["choices"] = _topic_choices(topics)
            fields.append(_fill(f, client, provider))
        out[table["key"]] = {
            "create_table": {"name": table["name"], "description": _fill(table["description"], client, provider), "fields": fields},
            "create_field": [_fill(copy.deepcopy(f), client, provider) for f in table["fields_added_after_create"]],
            "also_called": also_called,
        }
    leftover = json.dumps(out)
    if "{{" in leftover:
        raise ValueError("a placeholder was not filled in: " + leftover[leftover.index("{{"):][:40])
    return out


def _describe(f):
    opts = f.get("options", {})
    if "choices" in opts:
        return "options: " + ", ".join(c["name"] for c in opts["choices"])
    if "dateFormat" in opts:
        return "date format: " + opts["dateFormat"]["name"]
    return ""


def render_markdown(rendered):
    lines = []
    for key, t in rendered.items():
        ct = t["create_table"]
        lines += [f"## {ct['name']}", "", ct["description"], "", "| # | Field | Type | Options | Field description |", "|---|---|---|---|---|"]
        for i, f in enumerate(ct["fields"] + t["create_field"], 1):
            note = " (primary)" if i == 1 else (" (add after the table exists)" if f in t["create_field"] else "")
            lines.append(f"| {i} | {f['name']} | {f['type']}{note} | {_describe(f)} | {f['description']} |")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--client", required=True, help="Client name as their team says it")
    p.add_argument("--topics", required=True, help="Comma-separated FYI Topic options; Other is added last")
    p.add_argument("--provider", default="XRAY", help="Who delivered the work (default XRAY)")
    p.add_argument("--markdown", action="store_true", help="Print a field list instead of JSON payloads")
    a = p.parse_args(argv)
    try:
        rendered = render(a.client, a.topics.split(","), a.provider)
    except ValueError as e:
        print("error:", e, file=sys.stderr)
        return 2
    print(render_markdown(rendered) if a.markdown else json.dumps(rendered, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
