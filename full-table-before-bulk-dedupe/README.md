# Full Table Before Bulk Dedupe

Use this skill before you add several records to an Airtable table that might already hold some of them. The included script reads every existing row before it looks for duplicates.

- **Trigger:** You plan to add more than one record and skip the ones that already exist.
- **Inputs:** The Airtable base, the table, the field to compare and a file of planned records.
- **What happens:** The script reads the whole table and compares each planned record with it.
- **Outputs:** A file of records that are not in the table, and a count of duplicates.

The script does not add records to Airtable. [SKILL.md](SKILL.md) has the command and an example.
