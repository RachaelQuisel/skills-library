---
name: airtable-deliverables-fyi-tables
version: 1.0.2
description: "Airtable: deliverables and FYI tables. Builds a Deliverables table (what XRAY delivered to a client: dashboards, apps, documents, videos, with file and link fields) and an FYI table (client education: guides and training videos with attachments) in any client's Airtable base from a saved template, then adds or updates their rows. Use whenever Rachael asks for a deliverables table, an FYI table, a client education or client knowledge table, a place to log what was delivered, or says 'add these to the deliverables table', 'log this dashboard/app/video as a deliverable', 'put the training video in FYI', or pastes a message to a client listing dashboards or tools she shared, even if she does not name the tables. Also use to check whether a base's existing Deliverables or FYI table matches the template."
---

# Airtable: deliverables and FYI tables

Build and maintain two tables in a client's Airtable base:

- **Deliverables:** one row for each thing the client can open, such as a dashboard, app, document, video or automation. Each row holds the file, a link or both. It also says who the item is for and what the client still needs to do.
- **FYI:** one row for each guide or training item, such as a video, how-to document or reference sheet. Each row holds the file and its full text, so people can search it.

The template was built and checked in a live Airtable base on 2026-12-02. Client names and IDs in this public copy are dummy data.

## Files in this skill

- `references/table-templates.json`: the template. Both tables' fields, types, select options, date formats and field descriptions, with `{{CLIENT}}`, `{{TOPICS}}` and `{{PROVIDER}}` (XRAY unless told otherwise) left to fill in. Change the table design in this file, not in the scripts.
- `scripts/render_template.py`: fills in the template for one client and prints the exact `create_table` and `create_field` payloads (or, with `--markdown`, a field list for building the tables by hand in the Airtable interface).
- `scripts/check_schema.py`: compares a live table against the template and lists missing fields, wrong types, missing select options and wrong date formats.
- `references/rows-guide.md`: how to turn Rachael's message into Deliverables and FYI rows. Read it before adding rows.
- `references/docs-checklist.md`: the Seven Deliverables documents and the Change Log row for each kind of change, with an example. Read it before the first write to any client base.

Run the tests after editing either script: `python3 -m pytest -q scripts/`

## Rules for every step

Follow these rules. If you have your own Airtable rules, read those too.

- **Field and table IDs in every write and every document.** Names can change. IDs do not.
- **No `typecast`.** A surprise value would silently create a new select option. Write select values as the exact option name.
- **No linked-record, lookup, rollup or formula fields in these tables.** The two tables then cannot change a value anywhere else in the client's base. Supersedes is a text field for the same reason.
- **Write only to the client's own base.** Do not add these tables to an internal project-tracking base.
- **Keep each client separate.** Do not copy one client's rows or files into another client's base.
- **Cell text follows Rachael's writing rules:** plain English, no em dashes, no metaphors, nothing that says a deliverable is done or approved unless the client said so.

## Choose the Airtable connection

1. Try the Airtable connector (`mcp__airtable__*`) with `list_tables_for_base`. If the base is a collaborator base, call `list_skills` first, as the connector requires.
2. A 403 `INVALID_PERMISSIONS_OR_MODEL_NOT_FOUND` on a base ID that is spelled right means this connection cannot reach the base. Try the personal-token connection (`mcp__airtable-pat__list_bases`, then `list_tables`).
3. If neither can reach it, stop and tell Rachael which connections were tried. She can add the base to a token at airtable.com/create/tokens. Do not ask her for a token or read one from disk.

## Part 1: build the tables in a base

1. **Read the live base.** List its tables. Look for a table that already does this job: names containing Deliverable, FYI, Education, Knowledge, Library or Documentation (any case). If one exists, do not create a second one: run `check_schema.py` against it, show Rachael the gaps, and ask whether to add the missing fields to it. Missing fields can be added with `create_field`. Missing select options cannot: both connections' `update_field` change only names and descriptions (checked 2026-12-02), and typecast is not used. List those options as a manual step for Rachael in the Airtable interface. The check also finds fields under the older names in the template's `also_called` lists (Document Name, Document Type, Source Link, Document Date, Author) and lists them under `renamed_fields`, so they are not reported as missing. A base can also have no Airtable automations at all (as one client base did on 2026-12-02); then step 2 has nothing to read, so say that.
2. **Check scripts that find tables by name.** Automation scripts can call `base.getTable("FYI")`, and a new table with that name would start receiving their reads and writes. Read the script steps of the base's automations (`list_automations`, then `get_automation`) and search them for "FYI" and "Deliverable". Report what you found either way.
3. **Find the base's change record.** Most client bases have a Change Log or Automation Inventory table. Read its fields and existing select options so the row you add later uses an existing option.
4. **Pick the FYI topics.** Use the client's main tools or processes as their team names them: the app's tab names, the workflows in the build plan. For example: Order Tracker, Vendor Letters, Intake Window and Due Dates. Ask Rachael only if the base and the client folder give no clear answer.
5. **Write the documents that come before the first write:** the plain-English README, the design document and the /rubric-iterative pass. See `references/docs-checklist.md`.
6. **Fill in the template:**
   ```bash
   python3 scripts/render_template.py --client "<Client name>" --topics "<Topic A>, <Topic B>"
   ```
   It prints, for each table, a `create_table` payload and a list of `create_field` payloads. The descriptions say XRAY delivered the work. For one of Rachael's own bases, add `--provider "Rachael"` so no description mentions XRAY.
7. **Create the tables.** For each table, send its `create_table` payload exactly as printed (name, description, fields). Then send each `create_field` payload for that table. Created (`createdTime`) is added after the table exists because table creation has rejected automatic field types before; `create_field` accepted it on 2026-12-02. If it is rejected, skip it, say so in the diff document, and Rachael can add it in the Airtable interface.
8. **Check what was built.** Read both tables back and run `check_schema.py` on each (see its `--help` for the two input shapes). Both must report `"ok": true`. Also confirm both tables and every field have their descriptions.
9. **Finish the records:** the diff document, the Change Log row and the post-run document. The diff document compares the base before and after the change.

To build the tables by hand instead, for example in a base no connection can reach, run `render_template.py ... --markdown` and give Rachael the field list.

## Part 2: add or update rows

Read `references/rows-guide.md` first.

1. Read both tables' live schema for field IDs and current select options. Read existing rows, so a deliverable that is already listed gets updated instead of added again.
2. Turn each item in Rachael's message into one row. Fill in only what the message, the live app or the live base says. Look up each link yourself; ask Rachael for any you cannot find.
3. Confirm the scope with Rachael first if a single request would write 10 or more rows.
4. Write with field IDs, no typecast, select values by name. Then read every row back and compare each value.
5. Add a Change Log row (table, record IDs, field IDs, the old values, how to undo). Update the setup's diff and post-run documents, or start new ones if this is a later change.
6. Report what was saved: the record IDs and each field you left blank on purpose, with the reason.

## What to report when done

- The table IDs (for a setup) or the record IDs (for rows), and what `check_schema.py` reported.
- What Rachael still has to do by hand: attaching files too large for the connector, making views, and filling in anything only she knows.
- The paths of the documents and the Change Log record ID.
