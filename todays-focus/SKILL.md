---
name: todays-focus
version: "2.1.0"
description: Build a prioritized, time-blocked daily task list from tasks.xray.tech, Linear, and Google Calendar, then write it to ~/Desktop/todays-focus.md. Use whenever the user asks about today's tasks, what to work on, planning the day, daily priorities, quick wins, or deep focus time. Trigger phrases include "what tasks for today," "plan my day," "today's tasks," "today quick wins," "what should I work on today," "deep focus," "today's focus," or any request to create a daily task plan. Also trigger when the user mentions prioritizing tasks, time-blocking, or asks "what's on my plate."
---

# Today's Focus

Gather tasks from tasks.xray.tech and Linear. Score them and fit them into the free time on Google Calendar. Write the plan to `~/Desktop/todays-focus.md`.

## Three modes

The user's words select the mode. Use **full plan** when no other mode matches.

| Mode | Trigger phrases | Behavior |
|---|---|---|
| **Full plan** | "plan my day," "what tasks for today," "today's tasks," "today's focus" | All categories, full scoring, time-blocked output |
| **Quick wins** | "today quick wins," "what can I knock out," "short tasks" | Keep tasks of 30 minutes or less |
| **Deep focus** | "deep focus," "what needs deep work," "focus time" | Keep tasks of 60 minutes or more |

## Workflow

### Step 1: Gather tasks

**1a. Pull tasks from tasks.xray.tech.**

Use the `task-check` skill, or call the API directly. An API is a way for one program to request data from another.

```bash
API_KEY=$(cat ~/.config/xray/tasks-api-key)
curl -s "https://tasks.xray.tech/api/tasks/mine" -H "X-Api-Key: $API_KEY" -o /tmp/mine.json
curl -s "https://tasks.xray.tech/api/tasks/sent" -H "X-Api-Key: $API_KEY" -o /tmp/sent.json
```

Deduplicate by task `id`. Drop tasks with status `Done` or `Cancelled`. Keep every field the API returns: `title`, `priority`, `status`, `projectName`, `dueDate`, `hoursEstimated`, `assignedTo`, `linkToTaskInterface`.

**1b. Pull issues from Linear.**

1. Call `mcp__claude_ai_Linear__GetCurrentUser` to get the user's ID.
2. Call `mcp__claude_ai_Linear__ListIssues` with `view` set to `{"type": "User", "userId": "<the user's ID>", "facet": "assigned"}`.
3. If the response says that more issues exist, request the next page with `skip`.
4. Remove issues that are completed or canceled.

Keep the title, status, priority, project, due date, estimate and link of each issue.

If Linear is not connected, skip this step. Say so in Step 7.

**1c. Pull today's calendar events.**

Use the Google Calendar connector that is available in the session. Request the events on the primary calendar from now until the end of today, in the user's time zone. With `mcp__plugin_small-business_google-calendar__list_events`, set `startTime` and `endTime` as local times, such as `2026-04-30T10:00:00`.

**1d. Find free time.**

Find the gaps of 15 minutes or more between now and the end of the user's working day. Use 6:00 PM if the user has not given an end time. If it is already later than that, ask the user how much time they have.

**If the calendar is not connected or returns an error:**

- Do not stop, and do not guess at meetings.
- Treat the time from now until the end of the working day as one free block.
- Write "Calendar not checked" in the file and in the reply.

### Step 2: Normalize tasks into one list

Each task carries:

- `title` (string)
- `project` (string: `projectName` from tasks.xray.tech, `project.name` from Linear)
- `source` (string: `"tasks.xray.tech"` or `"Linear"`)
- `priority_num` (int: tasks.xray.tech priority like `"P0: Urgent & Critical"` → `0`; Linear priority 1-4; missing → 99)
- `status` (string)
- `due` (date or null)
- `effort_min` (int: tasks.xray.tech `hoursEstimated * 60`; Linear `estimate * 60` if estimate is in hours, else leave null)
- `url` (string: `linkToTaskInterface` or Linear `url`)

If `effort_min` is null, infer from the title: short verb phrases ("reply to", "fix typo", "send email") → 15; one deliverable ("draft the X") → 60; vague or large ("build", "design", "migrate") → 120. State the inferred value.

### Step 3: Categorize

Assign exactly one primary category per task.

| Category | Criteria | Icon |
|---|---|---|
| **Deadline-driven** | Hard due date within 48 hours, or someone is waiting | 🔴 |
| **Quick win** | 30 minutes or less, and simple | ⚡ |
| **Deep work** | 60 minutes or more of focused time | 🧠 |
| **Long-term** | Important, no imminent deadline | 🌱 |

A task due today is deadline-driven, even if it also needs deep work.

### Step 4: Score

Score 0-100 per task.

| Factor | Weight | How to assess |
|---|---|---|
| Urgency | 35% | Today=100, tomorrow=70, this week=40, no due=10 |
| Impact | 25% | Client-facing or revenue-linked=80-100, internal=40-60, personal=20-40 |
| Effort fit | 25% | Fits an available free slot=100, poor fit=30 |
| Priority | 15% | Priority 0=100, 1=80, 2=60, 3=40, 4 or missing=20 |

Mode filtering happens after scoring:

- Quick wins: drop tasks with `effort_min > 30`.
- Deep focus: drop tasks with `effort_min < 60`.
- Full plan: keep all.

Sort by score descending.

### Step 5: Select top N and time-block

Default to 3 tasks. If the user asks for a number from 2 to 5, use that number.

For each selected task, assign it to a specific free slot from Step 1d:

- Deep work takes the longest uninterrupted slot.
- Quick wins fit into gaps between meetings.
- If a task does not fit any remaining slot, add this note: "⚠️ may need to defer or move a meeting."

**Calendar math:**

- Sum available free time from Step 1d.
- Sum effort estimates of selected tasks.
- If tasks exceed free time, reduce the count and say so: "You have X hours free today. I selected Y tasks totaling Z hours."
- If less than 2 hours are free, suggest fewer tasks and say why.

### Step 6: Write the file

Write to `~/Desktop/todays-focus.md`. Overwrite if it exists.

```markdown
# Today's Focus: [Day of week, Month Day, Year]

Mode: [full plan | quick wins | deep focus]
Task count: [N]
Total hours: [Z]
Free hours today: [X]

## Overview

[1 or 2 sentences on anything the lines above do not show, such as unfinished tasks from an earlier day.]

## Tasks

### 1. 🔴 [Title] ([effort estimate])

- Time block: [start] to [end]
- Project: [name]
- Source: [tasks.xray.tech | Linear], [url]
- Done looks like: [1 sentence].

### 2. ⚡ [Title] ([effort estimate])

- Time block: [start] to [end]
- Project: [name]
- Source: [source], [url]
- Done looks like: [1 sentence].

### 3. 🧠 [Title] ([effort estimate])

- Time block: [start] to [end]
- Project: [name]
- Source: [source], [url]
- Done looks like: [1 sentence].

## Not scheduled today

[The next highest-scoring tasks. 2 to 4 bullets, one line each.]

## Today's calendar

[One line per event: title, start to end, duration. If the calendar was not available, write "Calendar not checked."]
```

### Step 7: Respond in chat

Reply with:

1. A one-line summary: "Today's Focus is at `~/Desktop/todays-focus.md`. It has [N] tasks and [Z] hours of work for [X] free hours."
2. Any task that did not fit into free time.
3. Any unfinished tasks from an earlier day.
4. A note for each source that was not checked, such as Linear or the calendar.

Keep the reply short.

## Guidelines

**Tool calls:**

- Get all tasks.xray.tech tasks in two calls.
- Do not request the full text of Linear issues. Request only the fields listed in Step 1b.
- Use fewer than 12 tool calls in total.

**When there are few tasks:**

- If neither source returns a task, do not invent one. Say: "No open tasks found in tasks.xray.tech or Linear. Here is what I built from your calendar and the context you shared."
- If the user pastes notes in the chat, use those notes first.

**Unfinished tasks from an earlier day (optional):**

- If `~/Desktop/todays-focus.md` already exists from a previous day, read it before overwriting.
- Find the items that are not marked done.
- Add 20 points to the score of each unfinished item. Include it in today's ranking.
- If the file does not exist, skip this step.

## Not included yet

- Gmail scan for actionable emails.
- Slack scan for recent DMs and mentions.
- Task-completion tracking that updates the file in place.
- Weekly review mode.
