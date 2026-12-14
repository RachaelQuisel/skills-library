---
name: zite-prompt
version: 1.3.1
description: "Create lean, paste-ready prompts for Zite. Use whenever the user asks what to tell Zite, asks for a Zite prompt, wants a Zite prompt shortened or corrected, or is stepping through a Zite build by pasting prompts into Zite. Keep expensive Zite usage focused on implementation: resolve research, codebase questions, schema details, conflicts, and known IDs outside Zite first, and ask the user when a genuine product decision or missing fact remains."
---

# Zite Prompt

## Purpose in plain English

This skill helps you write a focused request for the next Zite build step using the information already confirmed.

## How to explain the result

For a client-facing explanation, use ordinary words and the requested format. Explain unfamiliar abbreviations. Name what each number counts and explain its practical meaning. Keep internal identifiers out of the explanation. Keep necessary technical details in the working steps and technical references.

## Following the process

Use the process below. Preserve its conditions, commands, checks, and approval rules. Use information the user already supplied. Follow the existing questions or stopping rules when required information is missing.


Create the smallest prompt that lets Zite complete the next implementation step.

Zite prompts cost money, so do the thinking outside Zite and spend Zite context only on work Zite must perform.

## Before writing the prompt

1. Use decisions already made in the conversation.
2. Resolve implementation facts directly from the available source, such as GitHub, Airtable, Twilio, project files, or other connected tools.
3. Resolve conflicting documentation yourself when source code or live data answers it.
4. If a needed fact is still unknown, ask the user a short question instead of asking Zite to research it.
5. Use Zite for discovery only when the needed information exists only inside Zite and is required for the next build step.
6. If the user asked for a prompt, do not execute the prompt in Zite unless they separately ask you to execute it.

## Put only necessary build context in the prompt

Include:

- The exact thing to build or change now.
- The specific connected source, repository, table, app, or integration Zite must use.
- Immutable IDs when they are already known and relevant.
- The exact behavior or visual reference needed for this step.
- Constraints that prevent an unwanted change.
- Deferred work only when Zite needs to know not to wire it yet.

Reuse information already saved in the Zite workspace. Do not restate project history, integration setup, or prior decisions unless the current implementation step depends on them.

## Start each new Zite app with the universal rules

Read [universal-preamble.md](references/universal-preamble.md) when the prompt starts a new Zite app that uses Airtable. Put its preamble block at the top of that first prompt.

The block does not count toward the 250-word limit. Later prompts for the same app do not repeat the block. Repeat a single rule only when Zite broke it.

Before writing that prompt, look up these facts yourself and list them under the preamble:

- **People tables.** Every table that holds people, such as applicants, clients, or staff, with its ID.
- **Name fields.** For each people table, the IDs of its first name, middle name, last name, and full-name fields. Write "none" for any that do not exist.
- **Name automations.** The Airtable automations that run when those name fields change. Name each one. Write "none" when there are none. Write "could not check" when no tool can list them.
- **Fields the app cannot save.** Each table synced from an outside system, and each formula, lookup, rollup, or other computed field the app shows.
- **Status definitions.** Each status and unfamiliar term the app shows, with its meaning. Take meanings from field descriptions, project documents, or the user. Leave out a term with no source.
- **Test record.** The record the user names as a test record, if any.

Then trim the preamble to fit:

- **No people table:** delete FULL NAMES, EDITING NAMES, and the name tests.
- **A name part with no field:** delete its box and its test.
- **Only one name field:** tell Zite to show that field as it is. It saves the field unless the field is computed.
- **People table synced, or name fields computed:** delete EDITING NAMES and its test.
- **Name automations listed, or could not check:** delete the name-edit test. List it for the user to run.

After the user reports the app is published, remind them to run `/training-video` on the live app link.

## Pages save to Airtable and lists have search and filters

These defaults apply when a prompt creates a page or a list, or changes how a list works. That includes a new page in an existing app. The user does not have to ask for them. Do not add them to a prompt that fixes something else, such as a layout bug.

**Who the page is for.**
- These defaults are for staff and admin pages.
- On a page for members, applicants, contractors, or the public:
  - Records about a person, and contact details, are limited to the signed-in person's own.
  - Shared content, such as activities or events, lists for everyone.
  - A page with no sign-in shows no personal records. Its forms only create new records.
  - This limit is not a filter. It has no toggle, no clear button, and no count.

**Airtable is the source of truth.**
- Each staff action on the page creates or updates the Airtable record it relates to.
- A report page counts too. If staff act on what it lists, the page records that action in Airtable.
- Name the table, each field written, and what each button or form saves, using table and field IDs.
- If the request and the sources do not show what a staff action should save, ask the user one question.
- Never tell Zite a page is read-only, or that it must not write to Airtable, unless the user said so.
- **Exception:** Airtable rejects saves to synced tables and computed fields. Tell Zite those fields are display-only, and name them.

**Lists get search, filters, and sort.**
- **Search:** search the record's name field, plus any other field staff look records up by, such as phone or email.
- **Filters:** add a filter for each field the list is grouped by, each status or select field shown, and each date shown, as a date range.
- **Sort:** sort by the dates shown. Put the date staff act on first, such as a due date.
- **Missing fields:** skip a filter or sort the list has no field for.
- **Field IDs:** name the field ID behind every search, filter, and sort. For a value the page works out, such as a due date, say it is worked out on the page.
- **Visible:** filters are shown on screen. Each has a toggle, a clear-filter button, or a count of hidden records.
- **All records:** search and filters cover every matching record. For both filtered and unfiltered lists, keep the same query and pass each returned `offset` to the next request until Airtable returns no `offset`. This also applies when using `filterByFormula`.

## Write the prompt as a brief

Zite does most of the hands-on building. The prompt's job is to brief it well, and the user's job is to check its work. A good brief has four parts:

1. **What was seen or is wanted**, with the page name. Tell the user to attach a screenshot when one exists.
2. **Who it's for and on what device**: members, Seekers, admins, staff, on phone or desktop.
3. **What "done" looks like**, in one sentence.
4. **Limits**: "just this page", "don't publish", "talk first, don't change anything yet".

Example:

> On the Activities page on my phone, the Watch Back banner overlaps the heading. Fix just that, don't publish, and log it in the fix log.

Add one of these phrases when the step calls for it:

- **"Investigate first and tell me the cause before changing anything."** Use for a bug whose cause lives only inside the running Zite app. If GitHub, Airtable, or another connected source can answer it, find the cause there first.
- **"Check the live data, not just the code."** Use when the problem depends on real records, such as missing rows, wrong values, or a filter that hides things.
- **"Mock it up first."** Use when the user wants to approve a layout before Zite wires data.
- **"Write it up in the project docs."** Use when the change should be recorded, such as a fix log entry or a decision note.

For a non-technical user, these four parts and four phrases are enough to write a usable prompt without code knowledge.

## Keep research out of the Zite prompt

Do not ask Zite to:

- Explain what the current code does when GitHub can answer it.
- Compare old and new implementations.
- Find conflicts that can be resolved from source.
- Decide product behavior for the user.
- Produce a planning report before a straightforward build step.
- Reinspect verified integrations.
- Repeat project history.
- Explain work the user did not ask to have explained.
- Perform unrelated cleanup, refactoring, schema changes, or architecture work.

Do not add speculative requirements. Saving to Airtable, search, filters, and sort are defaults, not speculation.

## Prefer one narrow build step

When the user asks for a mock-up, or to see a screen before it is wired, build the visible interface first and defer backend wiring that is not needed to review the screen. Otherwise, wire every action to Airtable in the same step.

Default to one compact prompt, usually under 250 words. Use more only when exact identifiers or tightly coupled requirements are necessary for a safe implementation.

Do not split one simple action into several Zite prompts.

## Output

If the next step is clear, return **one paste-ready Zite prompt and nothing else**.

If a genuine user decision or missing fact blocks the prompt, ask **one concise question instead**. Do not draft a speculative Zite prompt around the uncertainty.

## Prompt pattern

> Build [specific thing].
>
> Use [connected source/integration].
>
> Relevant IDs:
> - [object]: `ID`
> - [field]: `ID`
>
> Match [specific reference or behavior].
>
> Build [exact visible or functional behavior].
>
> Search by [field `ID`]. Filter by [field `ID`], [field `ID`]. Sort by [date field `ID`].
>
> [Action] saves to [table `ID`]: [field `ID`] = [value].
>
> For this step, focus on [scope]. Do not [deferred work].

## Examples for context

Read [examples.md](references/examples.md) when choosing scope, shortening a prompt, resolving conflicting context, or deciding whether a question is needed. Treat examples as context, not project defaults. Never reuse their IDs or business rules in another project. Verify relevance from the current conversation or connected source.

## Final check

Before returning the prompt, verify:

- The first prompt for a new app that uses Airtable starts with the universal preamble.
- Every sentence is needed for this build step.
- The prompt names the page, the audience and device, one-sentence "done", and the limits.
- Research that could be done outside Zite has already been done.
- Known IDs are used instead of relying only on display names.
- A prompt that creates or changes a list gives it search, filters, and sort, each tied to a field ID or marked as worked out on the page.
- Every staff action names the Airtable table and fields it saves to.
- No "read-only" or "never write to Airtable" line, unless the user asked for one. Synced tables and computed fields are named as display-only.
- A new app's first prompt lists the people tables, name fields, name automations, fields the app cannot save, status definitions, and test record. Name sections that do not apply are deleted.
- A page for members, applicants, contractors, or the public limits records about a person to the signed-in person's own. Shared content lists for everyone. The limit has no toggle.
- Saved Zite context is not repeated unnecessarily.
- Deferred work is not mixed into the current step.
- The user can paste the prompt into Zite without editing.
