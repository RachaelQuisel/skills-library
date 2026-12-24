# Documents and the Change Log row

Building the tables is a schema change on a client base, so it gets all seven documents and records in the table below. Adding a few rows (under 10) gets a Change Log row and an update to the existing diff and post-run documents. 10 or more rows is a bulk data change and gets its own full set.

## Where the files go

`~/Claude-Work/CLIENTS/<Client>/Documents/deliverables-tables/<YYYY-MM-DD>/`, named `<CLIENT>-<Type>-<YYYY-MM-DD>-deliverables-fyi-tables.md` (see the file-naming-convention skill).

For example: `~/Claude-Work/CLIENTS/Example/Documents/deliverables-tables/2026-12-02/`.

## The seven, for building the tables

| # | Document | When | What it holds |
|---|---|---|---|
| 1 | README | Before the first write | Plain English for the client: what the two tables are, what each field means, what they need to do (usually nothing yet). |
| 2 | Runner | | No script: the change is a few connector calls (the payloads come from `render_template.py`). Say so in the design document's list of the seven. |
| 3 | Design | Before the first write | Why; the live check for existing tables; the full field list (paste `render_template.py --markdown`); the automation script check; side effects; repeat-run safety; the writes; the Change Log row values; how to undo. |
| 4 | Rubric | Before the first write | Run the /rubric-iterative skill on the design. Save the score and the fixes made. |
| 5 | Diff | After | Table list before and after (save both as JSON in `before/` and `after/`), the new table and field IDs, the select option IDs, and the `check_schema.py` output. |
| 6 | Change Log row | After | See below. |
| 7 | Post-run | After | What happened, links to 3, 4, 5 and 6, anything left for Rachael (attachments, views), and open questions. |

## Repeat-run safety

Before each `create_table`, read the live table list again. If a table with the same name exists, use it instead of creating another. Before each `create_field`, read the table's fields. Before the Change Log row, look for a row with the same Change text.

## The Change Log row

Use the base's own change table and its existing select options; do not create options. These fields are an example:

| Field | Value for a table build | Value for rows |
|---|---|---|
| Change | "Deliverables and FYI tables added" | "Deliverables: 4 dashboard rows added" |
| Date | Today | Today |
| Area | Table | Records |
| What changed | Plain English, one or two sentences | Plain English |
| Records changed | 0 | The number of rows |
| Done by | Claude for Rachael Quisel | Claude for Rachael Quisel |
| IDs and undo | Table IDs; undo is deleting both tables (creator access needed; export to CSV first if they have rows) | Record IDs, field IDs and the old values; how to undo |
| Document | The design or post-run path inside the client folder | The post-run path |

If the base has no change table, say so to Rachael and write the same information in the post-run document. Do not create a change table unless she asks.

## Views

The connectors cannot create grid views. Suggest these in the post-run document for Rachael to make in the Airtable interface:

- Deliverables grouped by Type.
- Deliverables where Client To-Do is not empty.
- FYI grouped by Topic, showing Status = Final.
