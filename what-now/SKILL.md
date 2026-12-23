---
name: what-now
version: 1.1.0
description: Recommends the single next skill to run based on what the user is currently working on. Use when the user types "/what-now", "/whatnow", "what now", "what skill should I use", "which skill", "what's next", "what should I do next", or when the user seems stuck mid-task without naming the next step. Invoke this whenever the user asks for skill guidance without naming a skill, even if they do not say the exact trigger phrase. Returns one skill name and the exact command to run it; says "no skill fits" when nothing matches.
---

# What Now

Recommend the one skill the user should run next, based on their current work.

Find the user's skills, folders and task tools each time this skill runs. Do not assume a person, company, client or folder name.

## What happens

### 1. Read the user's current work

Read the sources below that are available, in this order. Give the conversation the most weight. Skip a source that is missing, and do not ask the user to set it up.

1. **The conversation.** Read the user's last 10 to 15 messages. Give the most recent ones the most weight. Identify what they want to do and what they have tried. Identify whether they are deciding, building, debugging or reviewing.
2. **The current folder.** Look for a plan, a notes file, a README and files changed in the last 24 hours. In a Git repository, also check the branch name and uncommitted changes. Do not search the user's home folder or folders outside the current project.
3. **Recent transcripts.** Look in the current project for call transcripts or meeting notes from the last 24 hours. A new transcript usually means that a summary or a build comes next.
4. **A connected task tool.** If the conversation and the folder do not show the current work, read the user's in-progress tasks from a tool that is already connected, such as Linear, Asana or Jira. If the file `~/.config/xray/tasks-api-key` exists, you can use tasks.xray.tech. The task changed most recently usually shows the current work.

Stop when the current work is clear. If no source shows recent work, no skill fits. Say so and give one sentence of advice.

### 2. Pick the skill

- Use only the skills list in the current session. It shows which skills this user has available now. Do not recommend a skill that is not on it, including the skills named in this file.
- Do not recommend `/what-now`.
- Copy the exact name from the list. Include any prefix, such as `client-docs:` or `superpowers:`.
- Prefer the skill whose description most specifically matches the user's work.
- If the user has not defined the problem yet, prefer a skill on the list that helps with planning, brainstorming or debugging.
- Recommend one skill. A list would make the user choose again.
- If two skills fit equally well, pick the more specific one. Name the other in one last line.
- If no description matches the user's work, say "no skill fits, here is what I'd do without one." Then give one sentence of advice.

### 3. Give the answer

Use this format, with no introduction:

```
Next: /<skill-name>

Why: <one sentence that connects the user's work to what the skill does. Name the file, project or decision you saw.>

Run: /<skill-name> <arguments from the conversation, or blank if none>
```

If a second skill is close, add one line: `Also consider /<other>.`

## Example

This example assumes that the user has a skill named `write-soap-report`.

The user pastes a 2,000-line transcript from a client call and says, "Okay, now what?"

```
Next: /write-soap-report

Why: You just pasted today's client call transcript, and this skill turns it into a report of what was decided and what is owed.

Run: /write-soap-report Example Client 2026-12-01
```

## Limits

- Use plain English. Do not use metaphors, analogies or em dashes. Avoid absolute words such as "always," "never," "every" and "all."
- Do not make a workflow that uses several agents the main recommendation. You may name one as an option.
- If a skill charges credits, such as video generation or long voice recordings, state the cost.
- If the user asks right after a correction or a visible mistake, prefer a skill on the list that reviews the assistant's own work.
- Do not explain how you chose.
- Do not run the recommended skill. The user starts it.

## Done means

1. The answer names one skill from the session's list, with its exact command.
2. The reason names something specific from the conversation, folder, transcript or task inbox.
3. The command is ready to paste.
4. If nothing fits, the answer says "no skill fits" and gives one sentence of advice.
