#!/usr/bin/env python3
"""
dedupe_against_table.py

Page every record in an Airtable table, compare a planned-records JSON file
against the existing values on a dedupe field, and write the unique subset to
a sibling .unique.json file.

Inputs:
  --base          Airtable base id (appXXX).
  --table         Airtable table id (tblXXX).
  --dedupe-field  Field id to dedupe on (fldXXX).
  --planned       Path to JSON array of planned record objects.

Env:
  AIRTABLE_TOKEN  Airtable personal access token with data.records:read on the base.

Output:
  <planned>.unique.json   Planned records with no match in the target table.
  Stdout summary line:    existing=N planned=M duplicates=D unique=U
"""
import argparse
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request


def fetch_all(base: str, table: str, dedupe_field: str, token: str) -> set[str]:
    """Return the set of existing values on dedupe_field across every row."""
    values: set[str] = set()
    offset = None
    while True:
        params = {
            "pageSize": "100",
            "returnFieldsByFieldId": "true",
            "fields[]": dedupe_field,
        }
        if offset:
            params["offset"] = offset
        url = (
            f"https://api.airtable.com/v0/{base}/{table}"
            f"?{urllib.parse.urlencode(params, doseq=True)}"
        )
        req = urllib.request.Request(
            url, headers={"Authorization": f"Bearer {token}"}
        )
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
        for rec in data.get("records", []):
            v = rec.get("fields", {}).get(dedupe_field)
            if v is not None:
                values.add(str(v).strip().lower())
        offset = data.get("offset")
        if not offset:
            break
    return values


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--table", required=True)
    ap.add_argument("--dedupe-field", required=True)
    ap.add_argument("--planned", required=True)
    args = ap.parse_args()

    token = os.environ.get("AIRTABLE_TOKEN")
    if not token:
        print("ERROR: set AIRTABLE_TOKEN in the environment.", file=sys.stderr)
        return 2

    planned_path = pathlib.Path(args.planned)
    planned = json.loads(planned_path.read_text())
    if not isinstance(planned, list):
        print("ERROR: --planned must be a JSON array.", file=sys.stderr)
        return 2

    existing = fetch_all(args.base, args.table, args.dedupe_field, token)

    unique = []
    dupes = 0
    for rec in planned:
        v = rec.get("fields", {}).get(args.dedupe_field)
        key = str(v).strip().lower() if v is not None else None
        if key is None or key not in existing:
            unique.append(rec)
        else:
            dupes += 1

    out_path = planned_path.with_suffix(planned_path.suffix + ".unique.json")
    out_path.write_text(json.dumps(unique, indent=2))

    print(
        f"existing={len(existing)} planned={len(planned)} "
        f"duplicates={dupes} unique={len(unique)}"
    )
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
