---
name: task-check
version: "1.0.1"
description: List active tasks from tasks.xray.tech and write them to a markdown file. Use when checking task status, reviewing workload, or asking "what's on my plate". Triggers on "task check", "check tasks", "my tasks", "what needs attention", "overdue", "blocked tasks".
---

# Task Check

Get all active tasks from the XRAY Task Inbox and write them to a Markdown file. The Task Inbox has an API, which lets one program request data from another.

## Authentication

1. Check that `~/.config/xray/tasks-api-key` exists. If it does not, stop and say: "No API key found at ~/.config/xray/tasks-api-key. Create one at tasks.xray.tech > Settings > API Keys."
2. Read the key and pass it as an `X-Api-Key` header.

## Fetch

Make both requests. The first returns tasks assigned to the user. The second returns tasks the user sent to other people.

```bash
API_KEY=$(cat ~/.config/xray/tasks-api-key)
# Tasks assigned to me
curl -s -w "\n%{http_code}" "https://tasks.xray.tech/api/tasks/mine" -H "X-Api-Key: $API_KEY"
# Tasks I sent to others
curl -s -w "\n%{http_code}" "https://tasks.xray.tech/api/tasks/sent" -H "X-Api-Key: $API_KEY"
```

- **Status 401:** The key was not accepted. Ask the user to create a new key at tasks.xray.tech > Settings > API Keys and save it in the file. Stop.
- **Any other status except 200:** Show the status code and the error. Stop.

Remove tasks with the status "Done" or "Cancelled" from both responses. Keep one copy of each task `id`, because a task can appear in both responses.

## Response

The response is a JSON object with a `tasks` list. JSON is a text format for structured data. Each task includes these fields:
- `title`, `description`, `status`, `priority`, `projectName`, `dueDate`, `startDate`
- `assignedTo` / `requestedBy` (objects with `name`, `email`)
- `hoursEstimated`, `hoursUsed`, `triageStatus`, `origin`, `linkToTaskInterface`
- Internal IDs and lists of links. Do not use these.

Examples of priority values are `"P1: Top Priority"` and `"P2: High"`.

Examples of status values are `"In Progress"`, `"Ready to Start"`, `"Backlog"`, `"Blocked"` and `"Someday/Maybe"`.

## Output

Write a Markdown file to `~/Desktop/tasks.md`. Show the same content in the chat.

### Format

1. **Header:** `# Tasks: {date}`, with today's date.
2. **Summary line:** The total and the count for each flag. For example: "54 tasks: 2 blocked, 3 overdue, 1 due soon."
3. **Table:** Task, Priority, Status, Project, Assigned To, Due and Flag.
4. **Order:** Sort by the number in the priority, lowest first. For example, "P0: Urgent & Critical" is 0. Within one priority, put the earliest due date first. Put tasks with no due date last.

### Flag Column

Using today's local date:
- `BLOCKED`: the status is "Blocked".
- `OVERDUE`: `dueDate` is before today.
- `DUE SOON`: `dueDate` is today or within the next 7 days.
- Separate two flags with ` · `, such as `BLOCKED · OVERDUE`.
- Leave the column blank when no flag applies.

### No active tasks

If no active tasks remain, say: "You have no active tasks."
