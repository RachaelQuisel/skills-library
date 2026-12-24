---
name: user-framing-charity
version: 1.0.1
description: Apply when the user's label, name, or framing for a file, table, system, or dataset does not match what you find on first read. Use for mismatches between a user's description and a database schema, file contents, or API response. Also use when you are about to tell the user their label is wrong, or ask "did you mean X instead?"
---

# User Framing Charity

## Rule

When the user's label does not match what you find, assume that you are missing context. Do not assume that the user is wrong.

## Trigger

You are about to tell the user that their description of something is incorrect.

## Inputs

- The user's message, including their label.
- The source you read, such as a table's field list, a file or an API response. An API is a way for one program to request data from another.
- Your draft reply.

## What happens

1. Read the source again. Look for what the user described. Include notes columns, description fields and linked records.
2. If the mismatch remains, ask the user what to do with the item. Do not say that the label is incorrect.
3. Run the checker on your draft reply:

```
echo "your draft reply here" | python3 ~/.claude/skills/user-framing-charity/scripts/check_framing.py
```

4. Read the exit code. Code 0 means that the draft passed. Code 1 means that the draft contains a phrase that corrects the user's label.
5. If the code is 1, revise the draft and run the checker again.

## Outputs

- The original draft, if it passes.
- A revised draft that asks the user what to do, if the original does not pass.

## Example

The user says that a Districts table holds "specs and documentation." The first read shows school district records. The Notes field on each row holds the specification for that district.

- **Wrong:** "That is not a specs table. That is live production data."
- **Right:** "Looking at the Districts table. What do you want me to do with it?"
