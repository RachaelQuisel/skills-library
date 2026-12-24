---
name: full-table-before-bulk-dedupe
version: 1.0.1
description: Apply before any bulk create operation that should skip existing duplicates. Use when inserting multiple records into a database table, Airtable base, spreadsheet, or similar store where some rows might already exist. Also use before claiming a dedupe count ("one duplicate found", "no duplicates exist") to the user.
---

# Full Table Before Bulk Dedupe

## Rule

Read every existing row in the target table before you add several records and skip duplicates. A default list request returns one page. Duplicates can be on a later page.

## Trigger

You are about to create more than one record, and the user expects you to skip rows that already match.

## Inputs

- The Airtable base ID (`appXXX`).
- The Airtable table ID (`tblXXX`).
- The ID of the field to compare (`fldXXX`). Use the primary name field unless the user names another field.
- A JSON file of planned records. JSON is a text format for structured data. The file holds a list, and each record has a `fields` object keyed by field ID.
- An Airtable access token that can read the base's records.

## What happens

1. Run the script:

```
export AIRTABLE_TOKEN=pat_xxx
python3 ~/.claude/skills/full-table-before-bulk-dedupe/scripts/dedupe_against_table.py \
  --base appXXX \
  --table tblXXX \
  --dedupe-field fldXXX \
  --planned planned_records.json
```

2. The script requests pages of records until no page remains.
3. The script collects the existing values in the comparison field.
4. The script compares each planned record with those values. It ignores capital letters and spaces at either end.
5. The script writes the planned records that have no match to a new file.
6. The script prints the counts.

For a store other than Airtable, read every existing row with that store's own tools. Then make the same comparison.

## Outputs

- `<planned>.unique.json`: the planned records that do not match an existing row. For `planned_records.json`, the file is `planned_records.json.unique.json`.
- One line with the number of different existing values, planned records, duplicates and records to create.

## Example

The target table has 5 records with different names. The default request returns 3. The script reads all 5 and finds 2 duplicates among 22 planned records. It prints:

```
existing=5 planned=22 duplicates=2 unique=20
```
