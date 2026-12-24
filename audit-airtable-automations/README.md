# Find the automations connected to an Airtable workspace and document what each one does

This skill helps you find the automations connected to an Airtable workspace and document what each one does.

The skill makes one of two outputs:

- **Inventory table.** The skill writes a prompt for Airtable Omni. The prompt creates an `Automation Inventory` table in the base with one record for each automation, including automations that run outside Airtable.
- **Written audit report.** The skill writes a markdown document. The document covers what starts each automation, which fields each automation writes, who receives each email, and which automations can set off other automations. This output was the separate `audit-airtable-automations-report` skill until version 1.1.0.

## What to share

Name the Airtable base and say which output you need. For the inventory table, also share a list of the automations that run outside Airtable, when one exists.

## How to start

Select this skill and describe your request. The assistant uses the information and tools available in that conversation.

## Detailed guidance

The [working instructions](SKILL.md) describe the skill's steps, required tools, and limits. The [written report steps](references/written-report.md) hold the full process for the written audit report.

The [technical guide and examples](TECHNICAL-GUIDE.md) retain the earlier detailed documentation.
