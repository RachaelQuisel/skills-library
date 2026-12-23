# Today's Focus

Use this skill to plan your day. It gathers your tasks, ranks them and gives each selected task a time on your calendar.

- **Trigger:** You ask for today's tasks, a daily plan, quick wins or deep focus time.
- **Inputs:** Tasks from tasks.xray.tech, issues from Linear and events from Google Calendar.
- **What happens:** The assistant removes finished tasks and scores the rest. It then fits the highest-scoring tasks into your free time.
- **Outputs:** A plan in `~/Desktop/todays-focus.md` and a short summary in the chat.

## Before you start

- Save a tasks.xray.tech API key in `~/.config/xray/tasks-api-key`. The key lets the skill read your tasks.
- Connect Google Calendar. Without it, the skill still makes a plan. It treats the rest of your working day as free and says that it did not check your calendar.
- Connect Linear if you use it. The skill skips Linear when it is not connected.

## Choose a mode

- **Full plan:** Say "plan my day." The plan can include any kind of task.
- **Quick wins:** Say "today quick wins." The plan leaves out tasks longer than 30 minutes.
- **Deep focus:** Say "deep focus." The plan leaves out tasks shorter than 60 minutes.

[SKILL.md](SKILL.md) has the full steps and the scoring.
