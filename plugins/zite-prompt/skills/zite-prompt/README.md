# Write a focused request for the next Zite build step using the information already confirmed

This skill helps you write a focused request for the next Zite build step using the information already confirmed.

## What to share

Describe the result you need and share the relevant files, notes, or examples you want this skill to use.

A good request names four things: the page and what you saw (with a screenshot if you have one), who it's for and on what device, what "done" looks like in one sentence, and any limits such as "just this page" or "don't publish". Example: "On the Activities page on my phone, the Watch Back banner overlaps the heading. Fix just that, don't publish, and log it in the fix log."

For a new Zite app that uses Airtable, the first prompt starts with a standard set of rules: save every input to Airtable, show every select option, show visible filters only, give every list search, filters, and sort, show dates as MM/DD/YYYY, show a friendly welcome, build full names from first, middle, and last name, use a light stacked layout, and include a "How this works" page with numbered first-day steps.

A prompt that builds a page or a list, including a new page in an existing app, has staff actions save to Airtable, the source of truth. Every list it builds or changes gets search, filters, and sort. If a search or filter matches more than 100 records, the list loads every page so the results and count include all matches. The prompt never says a page is read-only unless you do, except for fields Airtable cannot save, such as synced or formula fields. Pages for members, applicants, or contractors show only that person's own records.

Before the first prompt for a new app, the assistant looks up the tables that hold people, their name fields, the automations those fields trigger, the fields the app cannot save, status definitions, and a test record. It deletes the name rules when no table holds people. The full list is in [universal-preamble.md](references/universal-preamble.md). After the app is published, the assistant reminds you to make a training video.

## How to start

Select this skill and describe your request. The assistant uses the information and tools available in that conversation.

## Detailed guidance

The [working instructions](SKILL.md) describe the skill's steps, required tools, and limits.
