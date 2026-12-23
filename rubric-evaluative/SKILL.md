---
name: rubric-evaluative
version: 1.0.0
description: "Write a pass/fail checklist for a plan, build or automation fix, then grade the finished work against it with record links. Use when Rachael types /rubric-evaluative or asks for a rubric or QA checklist."
---

# Rubric: evaluative

Turn a plan into a pass/fail checklist before the work starts, then grade the finished work against the same checklist. The checklist measures the work against what Rachael asked for, not just whether something ran.

## When to use

- Rachael types /rubric-evaluative, with or without a plan attached
- Rachael asks for a rubric, QA checklist, grading criteria or acceptance criteria
- A plan from /create-plan is about to be run with /execute

## Part 1: Write the checklist

1. Find the plan. Use the plan in the conversation or the plan file Rachael names. If there is no plan, use the request and the work done so far. Do not invent steps the plan does not have.
2. Read Rachael's actual words for each step. Each checklist line traces back to something Rachael asked for or approved.
3. Read the live system before writing lines that name fields, statuses, records or automations. Client Airtable bases change daily, so pull field names and options from the live base. Never make up a field name or status.
4. For each plan step, write:
   - 2 to 6 Pass lines. Each Pass line is one thing a person can check and answer yes or no.
   - 1 or 2 Fail lines for the mistakes that would matter most.
5. Each line must:
   - Name the exact object: the automation by name, the field by name, the record, the file. No pronouns such as "it" or "this".
   - Say how the line gets checked, such as pulling the automation through the Airtable connector, opening the record or reading the run history.
   - Need evidence. Add a Fail line such as "the finding is a guess with no record links behind it" for any investigation step.
6. Add a Pass line for every approval rule in play. Example: "No record was changed or deleted before Rachael approved the change."
7. Keep the checklist short. If a step has more than 6 Pass lines, the step is too big. Suggest splitting the step.

### Checklist format

```markdown
**Step 1: [Step name from the plan]**
- **Pass:** [one checkable outcome, naming the exact object]
- **Pass:** [one checkable outcome]
- **Fail:** [the mistake that matters most]
```

No headers beyond the step names, no emojis, plain English. Run the wording through the voice-align skill when it is available.

## Part 2: Grade the finished work

Run Part 2 after the work is done, or when Rachael asks for a grade.

1. Check every line against the live system, not against memory or the plan. Re-pull automations, records and run history.
2. Mark each line Pass, Fail or Not checked. Not checked is only for a line that could not be checked, with the reason.
3. Back every mark with evidence: a record link, an automation link, a run summary or a screenshot.
4. For each Fail, say what needs to be fixed and recommend one fix.
5. Lead the grade with the result in one line, such as "8 of 10 lines pass. 2 need to be fixed."

### Grade format

```markdown
8 of 10 lines pass. 2 need to be fixed.

**Step 1: [Step name]**
- Pass: [line] ([evidence link])
- Fail: [line] — [what happened]. Fix: [one recommended fix]
- Not checked: [line] — [why the line could not be checked]
```

## Rules

- Never mark a line Pass without evidence.
- Never change or delete records, files or automations while grading. Grading only reads.
- If a line turns out to be wrong or impossible to check, say so and suggest a revised line rather than quietly skipping the line.
- End with one next action Rachael can do in under two minutes.
