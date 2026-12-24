---
name: draft-in-better-format
version: 1.0.1
description: Apply when drafting something for the user to review where multiple formats are possible (plain URLs vs Slack <url|label> syntax, prose vs bullets vs table, dense vs scannable). Use before asking "want me to reformat?" or "should I use X instead?" when one format is clearly better for the medium.
---

# Draft in the Better Format

## Rule

When one format clearly suits the medium better, use it in the first draft. Do not ask the user to approve the better format.

## Trigger

You are drafting content for Slack, email, GitHub, Markdown or chat. The draft holds a list of links, a long list of items or dense text.

## Inputs

- `--medium slack|markdown|email|plain`: where the content will appear.
- A JSON list of items. JSON is a text format for structured data. Send the list to the script as input, or name a file with `--file`.
- Each link item is `{"url": "...", "label": "..."}`. Each plain item is `{"text": "..."}`.

## What happens

1. Choose the format that suits the medium.
2. For a list, run the script. This command formats Slack links:

```
echo '[{"url":"https://a.com","label":"Doc A"},{"url":"https://b.com","label":"Doc B"}]' \
  | python3 ~/.claude/skills/draft-in-better-format/scripts/format_links.py --medium slack
```

This command formats Markdown links from a file:

```
cat links.json | python3 ~/.claude/skills/draft-in-better-format/scripts/format_links.py --medium markdown
```

3. For dense text, choose paragraphs, bullets or a table yourself. The script formats lists only.

## Outputs

The script prints the formatted list. The Slack command above prints:

```
• <https://a.com|Doc A>
• <https://b.com|Doc B>
```

## When to ask the user

Ask when the choice is a real preference:

- **Tone:** formal or casual.
- **Audience:** someone who will scan the text, or someone who will read all of it.
- **Detail:** one line, or a full report.

## Example

You are drafting a Slack message with 20 links. Bare links can add a preview for each link and make the message very long. The `<url|label>` format gives a short list that people can click. Use that format in the first draft.
