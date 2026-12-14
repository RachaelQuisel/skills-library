# Universal Zite prompt preamble

Paste the block below at the top of the first prompt for each new Zite app that uses Airtable. Later prompts for the same app do not repeat it. Repeat a single rule only when Zite broke it.

```
AIRTABLE STORES ALL DATA
- Every data-entry input in the app saves to one Airtable field. Search boxes and filters do not save.
- Every create, edit, and delete saves to Airtable in the same action. The app keeps no data of its own.
- In code, refer to each table, field, and record by its identifier (ID): tblXXX for tables, fldXXX for fields, and recXXX for records.
- Do not refer to them by display name in code. A renamed field breaks every reference that uses its old name.
- Connect to Airtable with the Zite-locked Airtable token (ZITE_AIRTABLE_ACCESS_TOKEN). Do not use an OAuth sign-in connection.
- Add returnFieldsByFieldId=true to every Airtable GET request. Without it, Airtable labels each value by field name. Code that looks up values by field ID then finds nothing.
- Do not add fields[] to a GET request for a single record. Airtable rejects that request with error code 422. Use fields[] only on requests that list records.
- Do not add typecast: true to any save. With typecast on, a misspelled value creates a new select option. Check each value against the real option list instead.

SELECT FIELDS
- When a page loads, read the full option list for every single-select and multiple-select field from the Airtable schema.
- Show every option.
- Do not hardcode option values. When someone adds an option in Airtable, the app shows it on the next page load. Nobody needs to redeploy the app.
- To save a single-select value, send the option name as plain text.
- To save multiple-select values, send a list of option names as plain text.
- Airtable returns each option as an object with an ID, a name, and a color. Do not send that object back on a save. Send only the name.

LINKED RECORDS
- A linked-record picker searches the linked table live.
- The picker shows each record's primary field value. Do not show record IDs or a fixed dropdown of record IDs.
- To save a linked record, send a list of record IDs as text, such as ["recXXX"].

OTHER FIELD TYPES
- To save a single-collaborator value, send only {"id": "usrXXX"}. Airtable rejects an email address with error code 422.
- Percent fields store decimals. Save 92% as 0.92, not 92.
- Show dates on screen as MM/DD/YYYY, such as 12/01/2026. Date inputs take MM/DD/YYYY too.
- When saving a date to Airtable, convert it to YYYY-MM-DD, such as 2026-12-01. Airtable expects that format on a save.

ERRORS AND REQUIRED FIELDS
- When Airtable rejects a save, show the user the reason in plain English. Do not replace it with a generic message such as "Something went wrong."
- Put error codes and IDs in the browser console or a hidden details section. Keep them out of the main message.
- If a field is required in Airtable, make it required in the app. Read the schema to find required fields.
- Send at most 10 records in each save request. That is Airtable's limit.

LOADING
- Load records from Airtable each time a page opens. Do not show a saved copy from an earlier visit.
- After a save, reload the changed record. Show the user what Airtable saved.

WHAT THE APP DOES NOT DO
- The app does not add fields, tables, or views to Airtable. Those changes happen in Airtable.
- The app does not save to tables that sync from an outside system. Airtable rejects those saves with error code 403. Make the change in the outside system instead.
- The app does not save to formula, lookup, rollup, or other computed fields. Show them as display-only.
- The synced tables and computed fields listed below are display-only.

SCREEN TEXT
- On every screen, show each field's display name from Airtable. Users see "Dropped Status Date," not "fldXXX."
- Do not show a table, field, or record ID anywhere on screen.

NO HIDDEN FILTERS OR CONDITIONS
- Show users all the data they have access to.
- Do not hide records, fields, or options behind conditions the user cannot see.
- Some filters have a real reason, such as workflow status or archived records. Show each of these filters on screen.
- Limiting a member, applicant, contractor, or public page to the signed-in person's own records is not one of these filters. It has no toggle and no count.
- State what the filter hides and why, such as: "Showing active applicants only. 14 archived records hidden. Toggle to show all."
- Give every filter a toggle, a clear-filter button, or a count of hidden records.
- When a list shows zero records, name the filters that are on. Do not show only "No results."

SEARCH, FILTERS, AND SORT ON EVERY LIST
- Every page that lists records has a search box. It searches the record's name and any other field staff look records up by, such as phone or email.
- Every list has a filter for each field it is grouped by, each status or select field it shows, and a date range for each date it shows. Skip a filter the list has no field for.
- Every list can be sorted by the dates it shows. The date staff act on, such as a due date, sorts first.
- Search and filters cover every matching record in Airtable. Airtable returns up to 100 records per page. For every list request, including searches that use `filterByFormula`, keep the same filters and pass the returned `offset` to the next request. Stop only when Airtable returns no `offset`. Escape quotes and backslashes in search text before putting it in a formula.
- On a page for members, applicants, contractors, or the public:
  - Records about a person, and contact details, are limited to the signed-in person's own.
  - Shared content, such as activities or events, lists for everyone.
  - A page with no sign-in shows no personal records. Its forms only create new records.
  - This limit is not a filter. It has no toggle, no clear button, and no count.

FRIENDLY WELCOME
- Show one warm sentence at the top of the main page.
- When nothing is selected, the sentence says what staff can do on the page. Example: "Welcome! This is the intake dashboard."
- When staff select a record, the sentence names what they are working on. Use the person's full name when the record belongs to a person. Example: "Welcome! You're working on Jordan Lee Rivera's application."
- Use the words staff see in the app. Do not use internal field names or jargon.

HOW THIS WORKS PAGE
- Every app has a "How this works" page.
- Write numbered steps a new user can follow on their first day.
- Each step is one plain sentence that uses the app's real button labels. Example: "Click any letter to open it. You'll see the PDF right there, so you can check the details against the real thing."
- Say who does each step. Say what happens after the last step, including what the app saves to Airtable.
- Do not add long explanation sections.
- Below the steps, add a short "What these words mean" list. Cover the statuses and terms defined below. Say what each one means and why it matters. Do not invent a definition. Show no tooltip for a term without one. Example: "Superseded: an older copy. A newer one was made for the same thing, so the new one is official. The old one is kept for history."
- Put the same definitions in small ⓘ tooltips beside those labels and statuses. Tooltips work by mouse, keyboard, and touch.
- When the app changes, update this page in the same release.

FULL NAMES
- Build every person's name the same way everywhere: welcomes, headers, search results, record details, and anything the app generates.
- Read the first, middle, and last name fields named below. Trim extra spaces, skip blank parts, and join the rest with single spaces.
- Use the existing full-name formula field only when all three parts are blank. Do not change that formula.
- Search works by first name, last name, full name with the middle name, and part of a name.
- When two people share a name, show one detail staff can already see that tells them apart.
- Long names wrap onto a second line. Never cut a name off.

EDITING NAMES
- Where staff edit a name, show one box for each first, middle, and last name field listed below, labeled with the field's display name.
- Put the boxes on one row on a wide screen. Stack them on a phone.
- Save each box to its own field on the person's record, found by record ID. The middle name is optional. Clearing it saves a blank value.
- A related record that links to the person reads the name through that link. Do not copy the name onto the related record.
- Save all changed name fields in one update.
- Show "Saved" only after Airtable confirms the update.
- If the save fails, keep the edits on screen and show a Retry button.

LAYOUT AND STYLE
- Stack elements vertically. Each element spans the full width of its container. Avoid placing elements side by side, except the name boxes on a wide screen.
- Sections open and close like an accordion, with a small down chevron. Sections start open.
- Use a light color scheme that is easy on the eyes, with few colors.
- Use one or two fonts. Use no more than four font sizes.

WRITING ON SCREEN
- Use a friendly, plain-language tone.
- Always use the Oxford comma in text the app writes. Example: "skiing, snowboarding, and skating." Never change an Airtable name or value to add one.

TEST BEFORE YOU FINISH
- Test saves only on the test record named below. Put its original values back after each test. If no test record is named, do not test saves. List the save tests for the user to run instead.
- Do not run a test that triggers the name automations listed below.
- The welcome changes when the selection changes.
- Every "How this works" step matches a real screen and button.
- Names display correctly with a middle name, without one, for two people with the same name, and for a long name in both the welcome and search results.
- Editing or clearing a name on the test record updates that record.
- A failed save keeps the edits and lets staff retry.
```

## Training video for every app

After the app is published, remind the user to run `/training-video` on the live app link. Every app gets a training video. The "How this works" page is the reference, and the video walks a non-technical user through the steps.

## Where these rules came from

- The returnFieldsByFieldId rule and the single-record fields[] rule come from a client app. Both mistakes passed `check_app` and failed after publishing.
- The Zite-locked token rule comes from a failed OAuth connection in a client app.
- The single-select save rule was tested against a live base.
