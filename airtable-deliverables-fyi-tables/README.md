# Airtable: Deliverables and FYI Tables

Use this skill to give a client two tables in their Airtable base:

- **Deliverables** lists what XRAY delivered, such as dashboards, apps, documents, training videos and automations.
- **FYI** holds guides and training that the client's team can search.

How it works:

- **Trigger:** You ask for either table, or ask to log something you delivered.
- **Inputs:** The client's name, their Airtable base, their main tools or processes, and the items to add.
- **What happens:** The assistant checks for an existing table first. It then builds the tables from a saved template, or adds and updates rows.
- **Outputs:** The tables or rows, a check against the template and a record of the change.

## Files

- [SKILL.md](SKILL.md) has the full steps.
- [references/table-templates.json](references/table-templates.json) holds the table design.
- Run the tests with `python3 -m pytest -q scripts/`.
