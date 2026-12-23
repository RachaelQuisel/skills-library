# Skills

A library of **AI agent skills** for Claude Code — modular, self-contained instruction bundles that extend agent capabilities across planning, development, client work, and operations.

Each skill lives in its own folder and contains a `SKILL.md` plus optional `references/`, `scripts/`, and `assets/`.

## Where things live

- This repo is the one public home for every skill. Each skill has one folder at the top level.
- The [plugin marketplace](.claude-plugin/marketplace.json) points to public repositories and to packages in [plugins](plugins/). Each package keeps its own license.
- A skill that ships inside a plugin is edited here. The same change is then copied to the plugin's repo. No script makes that copy yet.
- Ten plugins still have a folder in `plugins/`. Eight of them have no repo of their own yet: `automation-briefing`, `automation-catalog`, `automation-catalog-failure-check`, `client-docs`, `find-fix-mistakes`, `independent-check`, `skillkeeper` and `zite-prompt`. The other two, `github-portfolio-builder` and `github-portfolio-review`, have repos with a different layout.
- Client names, people's names, email addresses, phone numbers and workspace IDs in this repo are dummy data.
- A skill that needs real private details has a private version in a private repo.

## Skillkeeper plugin

[Skillkeeper](plugins/skillkeeper/README.md) packages the maintained-skills routine as a Claude Code plugin. It inventories skill ownership and versions, preserves sanitized regression cases, separates offline checks from live compatibility evidence, prepares controlled updates and rollbacks, and explains failures without guessing their cause.

```text
claude plugin marketplace add RachaelQuisel/skills-library
claude plugin install skillkeeper@rachael-quisel-skills
```

The plugin is instruction-only. The repository workflow and ChatGPT alert task remain separate services and must be verified independently.

## Zite Prompt plugin

[Zite Prompt](plugins/zite-prompt/README.md) creates lean, paste-ready prompts using verified facts and known IDs. It includes examples for interface builds, prompt shortening, and missing decisions.

```text
claude plugin marketplace add RachaelQuisel/skills-library
claude plugin install zite-prompt@rachael-quisel-skills
```

## Skills in this repo

<!-- skill-list:start -->
This repo has 187 skills in top-level folders and 9 more inside `plugins`. Select a name to open the skill's `SKILL.md` file.

### Planning and requirements

| Skill | What the skill does |
|---|---|
| [`brainstorming`](brainstorming/SKILL.md) | Claude explores your goal, requirements, and design choices with you before anything gets built. |
| [`business-case`](business-case/SKILL.md) | Claude turns a discovery call transcript into an XRAY-branded business case in Word. |
| [`business-requirements`](business-requirements/SKILL.md) | Claude helps you define the vision, scope, and business requirements for a software project. |
| [`create-plan`](create-plan/SKILL.md) | Claude writes a step-by-step plan with a status marker on each step and a progress percentage. |
| [`explore-first`](explore-first/SKILL.md) | Claude studies the existing code and your requirements before writing new code. |
| [`five-signals-prd`](five-signals-prd/SKILL.md) | Claude writes a product requirements document in five parts: frame, estimate, design, defend, and evolve. |
| [`grill-me`](grill-me/SKILL.md) | Claude interviews you about a plan or design until the important decisions are settled. |
| [`kpi-report`](kpi-report/SKILL.md) | Claude reads a discovery transcript and writes an internal document that lists what the client should measure. |
| [`prd-frame-estimate`](prd-frame-estimate/SKILL.md) | Claude writes the six-row summary of inputs, limits, and capacity that opens a product requirements document. |
| [`prd-to-issues`](prd-to-issues/SKILL.md) | Claude breaks a product requirements document into GitHub issues that people can work on separately. |
| [`prd-to-plan`](prd-to-plan/SKILL.md) | Claude breaks a product requirements document into phases that each deliver a working result. |
| [`product-manager`](product-manager/SKILL.md) | Claude reviews a product idea, plan, or design and explains what is good, bad, or unnecessary. |
| [`prototype`](prototype/SKILL.md) | Claude builds a quick, disposable version of a design so you can test the idea before the full build. |
| [`request-refactor-plan`](request-refactor-plan/SKILL.md) | Claude interviews you about a code improvement and files a plan of small steps as a GitHub issue. |
| [`rubric`](rubric/SKILL.md) | Claude writes grading criteria for a plan, grades the first draft, and revises the draft before showing you the result. |
| [`spec-driven-dev`](spec-driven-dev/SKILL.md) | Claude follows Rachael's written-specification process before changing a client's automation, data, or Airtable structure. |
| [`ubiquitous-language`](ubiquitous-language/SKILL.md) | Claude collects the project terms from a conversation into a glossary and flags the unclear ones. |
| [`write-a-prd`](write-a-prd/SKILL.md) | Claude interviews you, studies the code, and files a product requirements document as a GitHub issue. |

### Building and testing software

| Skill | What the skill does |
|---|---|
| [`claude-api`](claude-api/SKILL.md) | Claude looks up current reference information for building software with the Claude programming interface. |
| [`create-environments`](create-environments/SKILL.md) | Claude builds a test setting that measures how an AI assistant handles tasks and tools. |
| [`create-issue`](create-issue/SKILL.md) | Claude records a bug, feature request, or improvement as a complete issue while you keep working. |
| [`dispatching-parallel-agents`](dispatching-parallel-agents/SKILL.md) | Claude assigns two or more unrelated tasks to separate AI assistants at the same time. |
| [`execute`](execute/SKILL.md) | Claude carries out an existing plan and updates the plan's status markers after each step. |
| [`explain-code`](explain-code/SKILL.md) | Claude explains what a piece of code does, how the code works, and one common mistake to avoid. |
| [`finishing-a-development-branch`](finishing-a-development-branch/SKILL.md) | Claude helps you choose whether to merge finished code, open a pull request, or remove the working branch. |
| [`git-guardrails-claude-code`](git-guardrails-claude-code/SKILL.md) | Claude sets up blocks that stop risky Git commands before the commands run. |
| [`mcp-builder`](mcp-builder/SKILL.md) | Claude guides you through building a server that connects AI assistants to an outside service. |
| [`mcp-troubleshooting`](mcp-troubleshooting/SKILL.md) | Claude finds out why a connected tool is rejecting your sign-in and helps you fix the connection. |
| [`peer-review`](peer-review/SKILL.md) | Claude has a different AI model review the code and then verifies each finding. |
| [`qa`](qa/SKILL.md) | Claude turns the bugs you describe in conversation into GitHub issues. |
| [`receiving-code-review`](receiving-code-review/SKILL.md) | Claude verifies code review feedback before making the suggested changes. |
| [`research`](research/SKILL.md) | Claude researches a technical question with several AI assistants and reports the findings. |
| [`review`](review/SKILL.md) | Claude reviews code for errors, security, speed, and readiness for real use. |
| [`subagent-driven-development`](subagent-driven-development/SKILL.md) | Claude assigns each independent task in a build plan to a separate AI assistant and reviews the results. |
| [`systematic-debugging`](systematic-debugging/SKILL.md) | Claude investigates the cause of a bug before suggesting a fix. |
| [`tech-docs-bootstrap`](tech-docs-bootstrap/SKILL.md) | Claude creates an organized set of technical reference documents for a project. |
| [`test-driven-development`](test-driven-development/SKILL.md) | Claude writes a test for a feature or bug fix before writing the code. |
| [`thermo-nuclear-code-quality-review`](thermo-nuclear-code-quality-review/SKILL.md) | Claude runs a very strict review of how easy the code will be to maintain. |
| [`triage-issue`](triage-issue/SKILL.md) | Claude finds the cause of a bug and files a GitHub issue with a plan that tests the fix. |
| [`using-git-worktrees`](using-git-worktrees/SKILL.md) | Claude creates a separate working copy of a project so new work stays apart from current work. |
| [`verification-before-completion`](verification-before-completion/SKILL.md) | Claude runs the checks and reads the results before saying that work is finished. |
| [`webapp-testing`](webapp-testing/SKILL.md) | Claude opens a web app on your computer in a test browser and checks how the app behaves. |
| [`workflow-orchestration`](workflow-orchestration/SKILL.md) | Claude plans, verifies, and records lessons during a complex coding project. |

### Security and privacy

| Skill | What the skill does |
|---|---|
| [`turn-off-ai-data-sharing`](turn-off-ai-data-sharing/SKILL.md) | Claude reviews the privacy settings on your AI assistant accounts and flags the settings that share too much. |
| [`vibe-safe`](vibe-safe/SKILL.md) | Claude adds input checks, sign-in checks, and request limits when building the server side of an app. |
| [`vibe-safe-auth`](vibe-safe-auth/SKILL.md) | Claude builds secure sign-up, sign-in, session, and password features. |
| [`vibe-safe-errors`](vibe-safe-errors/SKILL.md) | Claude writes error messages that keep private details out of the user's view. |
| [`vibe-safe-upload`](vibe-safe-upload/SKILL.md) | Claude builds file uploads with file type checks, size limits, safe storage, and access rules. |

### Airtable

| Skill | What the skill does |
|---|---|
| [`agent-activity-log`](agent-activity-log/SKILL.md) | Claude sets up an Airtable table that records what an AI assistant did, decided, and could not finish. |
| [`airtable-backup-and-migrate`](airtable-backup-and-migrate/SKILL.md) | Claude saves a copy of an Airtable base to your computer, including the structure, records, and attachments. |
| [`airtable-base-check`](airtable-base-check/SKILL.md) | Claude reviews the structure, data quality, and automation evidence behind an Airtable workflow. |
| [`airtable-capacity-studio`](airtable-capacity-studio/SKILL.md) | Claude designs Airtable screens for balancing work across a team. |
| [`airtable-cli`](airtable-cli/SKILL.md) | Claude reads and edits Airtable bases, tables, fields, and records through typed commands. |
| [`airtable-deliverables-fyi-tables`](airtable-deliverables-fyi-tables/SKILL.md) | Claude adds one Airtable table for the work delivered to a client and another for client guides and training videos. |
| [`airtable-experience-lab`](airtable-experience-lab/SKILL.md) | Claude tests an Airtable screen against a real task and marks each result Pass, Fail, or Not tested. |
| [`airtable-filters`](airtable-filters/SKILL.md) | Claude finds the Airtable records that match the field values you describe. |
| [`airtable-interface-craft`](airtable-interface-craft/SKILL.md) | Claude builds or improves custom Airtable screens that staff use for daily work. |
| [`airtable-momentum-studio`](airtable-momentum-studio/SKILL.md) | Claude designs Airtable screens that help one person focus on and finish daily tasks. |
| [`airtable-omni-refiner`](airtable-omni-refiner/SKILL.md) | Claude fixes or extends the code behind a custom screen made with Omni, Airtable's AI builder. |
| [`airtable-overview`](airtable-overview/SKILL.md) | Claude explains what Airtable is and how bases, tables, fields, and records fit together. |
| [`airtable-skill`](airtable-skill/SKILL.md) | Claude runs Python scripts that test an Airtable connection, edit records, and manage change alerts. |
| [`airtable-workflow-scout`](airtable-workflow-scout/SKILL.md) | Claude studies an Airtable workflow, finds steps to remove, and recommends up to three useful screens. |
| [`audit-airtable-automations`](audit-airtable-automations/SKILL.md) | Claude lists the automations connected to an Airtable base and writes a prompt for building an inventory table. |
| [`audit-airtable-automations-report`](audit-airtable-automations-report/SKILL.md) | Claude writes a full report on how the automations inside an Airtable base start and affect each other. |
| [`audit-airtable-interfaces`](audit-airtable-interfaces/SKILL.md) | Claude documents an Airtable base's screens and shows which buttons and forms start automations. |
| [`audit-airtable-schema`](audit-airtable-schema/SKILL.md) | Claude documents the tables and fields in an Airtable base and maps the connections between the tables. |
| [`audit-softr-app`](audit-softr-app/SKILL.md) | Claude documents the pages in a Softr app and shows which Airtable fields each page reads or changes. |
| [`full-table-before-bulk-dedupe`](full-table-before-bulk-dedupe/SKILL.md) | Claude reads the whole table before adding records in bulk and skips the duplicates. |
| [`normalize-csvs-for-airtable`](normalize-csvs-for-airtable/SKILL.md) | Claude combines mismatched spreadsheet files into one file that is ready to import into Airtable. |
| [`omni-prompt`](omni-prompt/SKILL.md) | Claude writes prompts that you can paste into Omni, Airtable's AI builder, or an Airtable AI field. |

### Automations

| Skill | What the skill does |
|---|---|
| [`audit-log-plugin`](audit-log-plugin/SKILL.md) | Claude checks the evidence from a completed plan and reports Verified, Not achieved, or Unknown. |
| [`auto`](auto/SKILL.md) | Claude writes a short document that explains what starts one automation, what the automation does, and what the automation produces. |
| [`automate-notification-to-teams`](automate-notification-to-teams/SKILL.md) | Claude sends a Microsoft Teams message or sets up an automation that sends the messages for you. |
| [`automation-message-writer`](automation-message-writer/SKILL.md) | Claude writes plain-English messages that tell clients what an automation did. |
| [`automation-opportunity-scout`](automation-opportunity-scout/SKILL.md) | Claude asks about your work and finds repetitive tasks worth automating. |
| [`build-page-publisher-local`](build-page-publisher-local/SKILL.md) | Claude publishes a web page that explains to a client what was built and how the build works. |
| [`check-the-real-outcome`](check-the-real-outcome/SKILL.md) | Claude compares the saved records with their source before saying that an automation works. |
| [`education`](education/SKILL.md) | Claude writes a detailed, 11-section guide to a larger automation. |
| [`eval-creation`](eval-creation/SKILL.md) | Claude writes short pass or fail checks that show whether a process or automation met the goal. |
| [`explain-automation`](explain-automation/SKILL.md) | Claude writes a plain-English explanation of an Airtable automation and posts the explanation to the client's Slack channel. |
| [`grill-me-workflow`](grill-me-workflow/SKILL.md) | Claude asks two to four questions about a workflow before you build the automation. |
| [`how-it-works-doc`](how-it-works-doc/SKILL.md) | Claude writes a document that explains what an automation does and does not do. |
| [`puzzle-prompt-builder`](puzzle-prompt-builder/SKILL.md) | Claude turns a process description into a prompt that builds the workflow in Puzzle. |
| [`ship`](ship/SKILL.md) | Claude writes a guide and a web page for an automation you just launched and marks the automation as shipped. |
| [`workflow-diagram`](workflow-diagram/SKILL.md) | Claude draws or revises a workflow diagram that shows who does each step. |
| [`workflow-eval`](workflow-eval/SKILL.md) | Claude compares records from before and after a multi-step automation and marks each case Pass, Fail, or Unverified. |

### Client projects and documents

| Skill | What the skill does |
|---|---|
| [`client-doc-build-plan`](client-doc-build-plan/SKILL.md) | Claude writes or updates a client's build plan with projects, outcomes, and tasks. |
| [`client-doc-changelog`](client-doc-changelog/SKILL.md) | Claude adds a dated entry to the client's record of shipped work. |
| [`client-doc-decisions`](client-doc-decisions/SKILL.md) | Claude adds a decision and the reason for the decision to the client's decision record. |
| [`client-doc-interface-prompts`](client-doc-interface-prompts/SKILL.md) | Claude saves the prompts used to build a client's custom Airtable apps. |
| [`client-doc-push`](client-doc-push/SKILL.md) | Claude uploads finished client documents to the client's GitHub repo. |
| [`client-doc-user-stories`](client-doc-user-stories/SKILL.md) | Claude writes short descriptions of what each type of user needs from a client's system. |
| [`client-doc-vision-and-scope`](client-doc-vision-and-scope/SKILL.md) | Claude writes a client document that covers the problem, the vision, the scope, and the work left out. |
| [`client-doc-workflow-diagram`](client-doc-workflow-diagram/SKILL.md) | Claude draws a diagram that shows how each of a client's products gets made and publishes the diagram as a web page. |
| [`client-docs`](client-docs/SKILL.md) | Claude decides which client documents need an update and which skill should write each one. |
| [`client-mockup`](client-mockup/SKILL.md) | Claude builds a web page that shows a client the planned workflow and screens before the build starts. |
| [`execute-and-reconcile-pain-points`](execute-and-reconcile-pain-points/SKILL.md) | Claude completes approved work and updates the records of the business problems the work addresses. |
| [`file-naming-convention`](file-naming-convention/SKILL.md) | Claude names saved client files with the client, file type, date, and topic in the same order. |
| [`markdown-to-xr-gdoc`](markdown-to-xr-gdoc/SKILL.md) | Claude turns a plain text project document into an XRAY-branded Google Doc. |
| [`micro-case-study`](micro-case-study/SKILL.md) | Claude finds small client wins in meeting transcripts and records each win as a short case study. |
| [`postmortem`](postmortem/SKILL.md) | Claude prepares or reviews a monthly reflection on a client's work. |
| [`write-artifact`](write-artifact/SKILL.md) | Claude saves a finished document in the XRAY Artifacts table. |
| [`write-soap-report`](write-soap-report/SKILL.md) | Claude turns session notes into a report with four parts: subjective, objective, assessment, and plan. |

### Meetings, tasks, and daily planning

| Skill | What the skill does |
|---|---|
| [`backfill-debrief-task-links`](backfill-debrief-task-links/SKILL.md) | Claude reconnects a client's tasks to the meeting pages where the tasks began. |
| [`build-sprint-summary`](build-sprint-summary/SKILL.md) | Claude turns collected task information into a readable summary of a work period. |
| [`contact-follow-up-tracker`](contact-follow-up-tracker/SKILL.md) | Claude keeps a Google Drive log of your contacts, conversations, and promises. |
| [`create-task`](create-task/SKILL.md) | Claude adds tasks to the XRAY Task Inbox. |
| [`dissonance-radar`](dissonance-radar/SKILL.md) | Claude reviews recent conversations and finds important questions that Rachael did not ask. |
| [`fetch-tasks`](fetch-tasks/SKILL.md) | Claude pulls a client's tasks from the XRAY task base for the dates you choose. |
| [`friday-sprint-summary`](friday-sprint-summary/SKILL.md) | Claude posts a weekly progress summary to each active client's Slack channel on Friday afternoon. |
| [`get-unstuck`](get-unstuck/SKILL.md) | Claude helps you begin a task when starting feels hard. |
| [`gmail-triage`](gmail-triage/SKILL.md) | Claude sorts unread email, drafts replies in Rachael's voice, and records each action. |
| [`i-have-adhd`](i-have-adhd/SKILL.md) | Claude makes replies easier to scan and act on for a reader with ADHD. |
| [`meeting-prep`](meeting-prep/SKILL.md) | Claude writes a short brief for each client meeting on the day's calendar. |
| [`pick-it-back-up`](pick-it-back-up/SKILL.md) | Claude helps you return to interrupted work or leave notes for your next session. |
| [`questions-worth-asking`](questions-worth-asking/SKILL.md) | Claude finds useful questions missed in a conversation and turns the questions into a follow-up checklist. |
| [`sort-my-brain-dump`](sort-my-brain-dump/SKILL.md) | Claude organizes a list of scattered thoughts and picks a practical place to start. |
| [`task-check`](task-check/SKILL.md) | Claude lists the active tasks from the XRAY Task Inbox and saves the list to a file. |
| [`task-hygiene`](task-hygiene/SKILL.md) | Claude fills in missing task details, cancels duplicate tasks, and reports the changes. |
| [`todays-focus`](todays-focus/SKILL.md) | Claude builds a prioritized schedule for the day from XRAY tasks, Linear, and Google Calendar. |
| [`transcript-review`](transcript-review/SKILL.md) | Claude pulls decisions and action items from a meeting transcript and saves the items as Airtable tasks. |
| [`update-projects`](update-projects/SKILL.md) | Claude sets up and updates a client's projects, outcomes, and tasks in the XRAY work-tracking base. |
| [`worth-asking`](worth-asking/SKILL.md) | Claude finds important questions that went unasked in client meeting transcripts. |

### Writing and communication

| Skill | What the skill does |
|---|---|
| [`doc-coauthoring`](doc-coauthoring/SKILL.md) | Claude works through a document with you, from gathering background to testing the draft on a reader. |
| [`draft-in-better-format`](draft-in-better-format/SKILL.md) | Claude chooses the format that suits Slack, email, or a document before writing the first draft. |
| [`format`](format/SKILL.md) | Claude fixes the spacing and layout of messy pasted text and saves the result as a file. |
| [`humanize-output`](humanize-output/SKILL.md) | Claude suggests edits to a draft and applies only the edits you accept. |
| [`humanizing`](humanizing/SKILL.md) | Claude rewrites emails, messages, and posts in Rachael's personal voice. |
| [`internal-comms`](internal-comms/SKILL.md) | Claude writes status reports, newsletters, and other updates for people inside a company. |
| [`make-it-sound-human`](make-it-sound-human/SKILL.md) | Claude turns a technical report into a friendly, XRAY-branded PDF for a client. |
| [`plain-english-editor`](plain-english-editor/SKILL.md) | Claude rewrites or reviews text to make the text clear, short, and easy to read. |
| [`plain-english-project-communication`](plain-english-project-communication/SKILL.md) | Claude explains project information in plain English for dashboards, reports, and status updates. |
| [`post-to-huddle`](post-to-huddle/SKILL.md) | Claude posts an update to the correct client channel in Slack after you confirm the message. |
| [`proper-grammar`](proper-grammar/SKILL.md) | Claude removes the comma before words such as "and" or "but" when the second half of the sentence has no subject. |
| [`rachael-work-voice`](rachael-work-voice/SKILL.md) | Claude drafts client and staff messages in the voice Rachael uses at work. |
| [`voice-align`](voice-align/SKILL.md) | Claude rewrites or reviews content to make the content clear, short, and in plain English. |
| [`work-voice`](work-voice/SKILL.md) | Claude drafts or revises a work message to suit the reader, purpose, and tone. |
| [`xray-team-voice-shifter-local`](xray-team-voice-shifter-local/SKILL.md) | Claude rewrites an internal message in the shared voice of the XRAY engineering team. |

### Design, video, and social media

| Skill | What the skill does |
|---|---|
| [`algorithmic-art`](algorithmic-art/SKILL.md) | Claude creates original art with code and gives you controls for changing the result. |
| [`automate-your-business`](automate-your-business/SKILL.md) | Claude makes and checks workshop flyers from a design template and an event schedule. |
| [`brand-guidelines`](brand-guidelines/SKILL.md) | Claude applies Anthropic's official colors and fonts to a document or design. |
| [`canvas-design`](canvas-design/SKILL.md) | Claude creates original posters and other visual art as image or PDF files. |
| [`create-tweet-image`](create-tweet-image/SKILL.md) | Claude makes a square image that looks like a social media post, using your caption and photo. |
| [`frontend-design`](frontend-design/SKILL.md) | Claude designs web pages and app screens with a distinct visual style. |
| [`ghibli-icon-maker`](ghibli-icon-maker/SKILL.md) | Claude draws icons with warm charcoal lines on soft pastel backgrounds. |
| [`post-plugin-reel`](post-plugin-reel/SKILL.md) | Claude makes and posts a six-second Instagram video that announces a new plugin. |
| [`rachael-artifact-style`](rachael-artifact-style/SKILL.md) | Claude applies Rachael's web page style, including pink graph paper, white cards, and small arcade-style pictures. |
| [`slack-gif-creator`](slack-gif-creator/SKILL.md) | Claude makes animated images that fit Slack's size limits. |
| [`theme-factory`](theme-factory/SKILL.md) | Claude applies one of 10 ready-made themes, or a new theme, to slides, documents, and web pages. |
| [`training-video`](training-video/SKILL.md) | Claude makes a narrated how-to video of a web app from real screenshots. |
| [`web-artifacts-builder`](web-artifacts-builder/SKILL.md) | Claude builds web pages with several connected parts for use inside Claude. |
| [`xray-brand`](xray-brand/SKILL.md) | Claude applies XRAY's 2026 colors, fonts, and logo to a document or design. |

### Client data and records

| Skill | What the skill does |
|---|---|
| [`acuity-roster-reconciler-local`](acuity-roster-reconciler-local/SKILL.md) | Claude compares applicants in Binti and Airtable with the Acuity client list and adds the approved missing clients. |
| [`applicant-csv-to-airtable-sync`](applicant-csv-to-airtable-sync/SKILL.md) | Claude compares applicant spreadsheets with an Airtable base and applies the updates you request. |
| [`binti-airtable-date-reconciliation`](binti-airtable-date-reconciliation/SKILL.md) | Claude compares application dates in a Binti export with the dates in Airtable. |
| [`course-completion-certificate`](course-completion-certificate/SKILL.md) | Claude creates, finds, replaces, or verifies a student's course completion certificate. |
| [`generate-financial-dummy-data`](generate-financial-dummy-data/SKILL.md) | Claude creates made-up grant records for testing. |
| [`update-grades`](update-grades/SKILL.md) | Claude refreshes the grades in Airtable from Blackboard, an online course system. |
| [`zip-to-spa`](zip-to-spa/SKILL.md) | Claude finds the Los Angeles County Service Planning Area for one or more zip codes. |

### Research, travel, and personal use

| Skill | What the skill does |
|---|---|
| [`app-content`](app-content/SKILL.md) | Claude sorts, tags, and dates new videos in a Notion database. |
| [`cited-research-assistant`](cited-research-assistant/SKILL.md) | Claude answers a question with a source for each claim and declines claims that lack a source. |
| [`gem-miner`](gem-miner/SKILL.md) | Claude finds funny, sweet, or memorable things you said in the messages you share. |
| [`health-record-assistant`](health-record-assistant/SKILL.md) | Claude connects to your patient portal and answers questions about your health records. |
| [`instructions`](instructions/SKILL.md) | Claude helps Airbnb hosts improve listings, guest messages, and review replies. |
| [`new-account`](new-account/SKILL.md) | Claude records new accounts, subscriptions, and donations in Airtable. |
| [`notebooklm-api-wrapper-local`](notebooklm-api-wrapper-local/SKILL.md) | Claude creates notebooks, adds sources, and downloads results in Google NotebookLM. |
| [`setup-weekly-rewind`](setup-weekly-rewind/SKILL.md) | Claude sets up, changes, or stops a weekly recap of your computer activity. |
| [`transcript-quotes-miner-local`](transcript-quotes-miner-local/SKILL.md) | Claude finds memorable things Rachael said to Claude that day and saves the quotes in Airtable. |
| [`travel-brief`](travel-brief/SKILL.md) | Claude writes a travel guide with a packing list, weather forecast, local tips, and trip details. |
| [`travel-packing-list`](travel-packing-list/SKILL.md) | Claude makes a packing list for your destination, trip length, and purpose. |
| [`week-in-rewind`](week-in-rewind/SKILL.md) | Claude writes a playful recap of your recent computer activity. |

### Working with Claude and managing skills

| Skill | What the skill does |
|---|---|
| [`context-awareness`](context-awareness/SKILL.md) | Claude notices when a conversation is getting too long and writes notes for a new chat. |
| [`count-by-iterating`](count-by-iterating/SKILL.md) | Claude counts the items in a list before stating a number. |
| [`github-skill-library`](github-skill-library/SKILL.md) | Claude helps you find and choose a skill from this collection. |
| [`load`](load/SKILL.md) | Claude reads Rachael's background, voice, and working rules before replying. |
| [`mistakes`](mistakes/SKILL.md) | Claude reviews an earlier answer and identifies mistakes supported by evidence. |
| [`next-skill-recommender-local`](next-skill-recommender-local/SKILL.md) | Claude suggests one to three skills from an Airtable list that fit your current work. |
| [`plugin-namer`](plugin-namer/SKILL.md) | Claude names a plugin and writes the listing text in the style of Rachael's first three plugins. |
| [`project-instructions-writer`](project-instructions-writer/SKILL.md) | Claude writes or corrects the instructions for a Claude Project. |
| [`publish-a-plugin`](publish-a-plugin/SKILL.md) | Claude helps you prepare a plugin for review by Claude's plugin directory. |
| [`session-instincts-learner-local`](session-instincts-learner-local/SKILL.md) | Claude turns repeated lessons from your work sessions into reusable guidance. |
| [`skill-and-plugin-namer`](skill-and-plugin-namer/SKILL.md) | Claude names a skill or plugin and writes the listing text. |
| [`skill-creator`](skill-creator/SKILL.md) | Claude creates, edits, and tests skills. |
| [`syncing-skills-to-github`](syncing-skills-to-github/SKILL.md) | Claude uploads the skills on your computer to a GitHub repo. |
| [`token-check`](token-check/SKILL.md) | Claude estimates how much of Claude's reading limit a skill uses. |
| [`user-framing-charity`](user-framing-charity/SKILL.md) | Claude looks again before telling you that your description of a file or table is wrong. |
| [`what-now`](what-now/SKILL.md) | Claude recommends the one skill to run next. |

### Skills that ship inside plugins

| Skill | What the skill does |
|---|---|
| [`automation-briefing`](plugins/automation-briefing/skills/automation-briefing/SKILL.md) | Claude writes a short, sourced brief on important changes in automation tools and AI models. |
| [`automation-catalog`](plugins/automation-catalog/skills/automation-catalog/SKILL.md) | Claude finds your automations and writes a name, guide, run location, and tags for each one. |
| [`check-catalog-reports`](plugins/automation-catalog-failure-check/skills/check-catalog-reports/SKILL.md) | Claude checks whether a scheduled automation catalog run produced a final report. |
| [`fixmistakes`](plugins/find-fix-mistakes/skills/fixmistakes/SKILL.md) | Claude fixes the mistakes found by the `mistakes` skill and verifies the corrections. |
| [`github-portfolio-builder`](plugins/github-portfolio-builder/skills/github-portfolio-builder/SKILL.md) | Claude reviews your GitHub profile or repo and suggests ways to present your work better. |
| [`github-portfolio-review`](plugins/github-portfolio-review/skills/github-portfolio-review/SKILL.md) | Claude reviews a GitHub profile or repo as evidence of professional work and ranks the suggested improvements. |
| [`independent-check`](plugins/independent-check/skills/independent-check/SKILL.md) | Claude adds a check to an automated job that can stop the job when the result is wrong. |
| [`skillkeeper`](plugins/skillkeeper/skills/skillkeeper/SKILL.md) | Claude reviews a collection of skills for owners, versions, tests, and problems. |
| [`zite-prompt`](plugins/zite-prompt/skills/zite-prompt/SKILL.md) | Claude writes short prompts that you can paste into Zite, an app builder. |

<!-- skill-list:end -->

To update this list after adding or removing a skill, run `python3 scripts/update_readme_skills.py`.

## Folders that are not skills

GitHub shows these support folders in the same list as the skills. The text beside each folder on GitHub is the note from the folder's last change. That text does not describe the folder.

| Folder | What the folder holds |
|---|---|
| [`.claude-plugin`](.claude-plugin/marketplace.json) | This folder holds the list of plugins that people can install from this repo. Claude Code requires this folder name. |
| [`archive`](archive/README.md) | This folder holds retired skills, including `pdf-builder`. |
| [`deployments`](deployments/automation-catalog/README.md) | This folder holds the setup records for the scheduled automation catalog. |
| [`distribution`](distribution/rachael-github-skills/README.md) | This folder holds the files that package the skills as one collection. |
| [`docs`](docs/copied-skills-audit-2026-12-20/README.md) | This folder holds the December 20, 2026 audit of copied skills. |
| [`maintenance`](maintenance/README.md) | This folder holds the skill inventory, tests, and maintenance guide. |
| [`plugins`](plugins/) | This folder holds plugins, which are installable packages of one or more skills. |
| [`scripts`](scripts/) | This folder holds the scripts that check releases and update this page. |

Seven names in the file list are shortcuts to files outside this repo and do not open on GitHub: `build-review-interface`, `error-analysis`, `eval-audit`, `evaluate-rag`, `generate-synthetic-data`, `validate-evaluator`, and `write-judge-prompt`.

## Audit log pilot

The audit log keeps a diary of everything the Execute skill does when it carries out a written plan. There is no schedule. It runs whenever someone asks Execute to work.

As Execute goes, it writes a short dated note at each key moment: when it starts, when it begins a step, which files it changed, what test it ran and whether it passed, when it finishes a step, and when it stops to flag a problem. If a step has no named test, it writes "review" plus the step's name. That counts as weaker proof, because Execute is vouching for itself.

The input is the plan file (a to-do list whose steps are marked red, yellow, or green) plus those notes. The output is the diary, one line per event, and the report from the automation run verifier. The automation run verifier reads the diary and gives one of three answers:

- **Verified.** Every main step is green, each one had a passing test after its last file change and before it was marked done, the percentage matches the share of finished steps, and the only files touched were ones the plan named, ones explicitly approved when Execute flagged a problem, or the plan file itself.
- **Not achieved.** Something clearly went wrong: a step is still open, a test failed in that window, the percentage does not add up, or a file changed that was not in the plan and was not approved.
- **Unknown.** Some proof is missing, or a test result sits outside that window, so the automation run verifier will not call the job finished.

The diary is a plain text file, `execute/.audit/events.jsonl`, in a hidden folder inside the Execute skill on the computer that ran it. That folder stays out of the GitHub repo, so the diary is not online yet. A database version is planned later.

If a step was marked done without proof, the separate correction tool (`audit-log-plugin/scripts/reopen_task.py`), not the automation run verifier, reopens it. That tool flips the step back from green, updates the percentage, and writes a note. It never touches the actual work or the code.

## Structure of a skill

```text
skill-name/
├── SKILL.md          # Required: YAML frontmatter (name, description) + body
├── references/       # Optional: loaded when the skill says to read them
├── scripts/          # Optional: runnable helpers
└── assets/           # Optional: templates, images
```

## Installation

This repo is cloned to `~/.claude/skills/`. Claude Code discovers skills automatically from that location and exposes them as slash commands (e.g. `/review`, `/qa`).

## Creating new skills

```bash
python3 skill-creator/scripts/init_skill.py <name> --path ~/.claude/skills/
```

## Maintained collection

Each of the 161 registered skill paths has a maintenance README. This inventory includes standalone skills and nested plugin copies in this repository. The combined Skill checks workflow checks release versions, inventory, and registered tests on changes and every Monday at 15:30 UTC. The existing hourly task reports each unresolved problem once and sends one verified recovery notice. Its saved alert record prevents repeated messages for the same problem. These routines run without a personal computer.

Read [how the maintenance routine works](maintenance/Skills-HowItWorks-2026-10-11-maintenance.md) for the trigger, inputs, steps, and outputs. The [maintenance guide](maintenance/README.md) explains tests, support, update approval, and returning to an earlier version. Live integration and agent compatibility remain unverified until separately tested. Installed skills are not updated automatically.



## Automation catalog plugins

| Plugin | Purpose |
| --- | --- |
| [Automation Metadata Maker](plugins/automation-catalog/README.md) | Find accessible automations and update their guides, categories, tags and approved Slack messages. |
| [Automation Catalog Failure Check](plugins/automation-catalog-failure-check/README.md) | Check for missing catalog reports and send known failures or blockers to an approved channel. |

Both have matching Soft Index icons and plain-English instructions. The repository marketplace lists both packages. Their source is public. Check the license in each folder before use. GitHub availability does not imply Anthropic directory approval. See the [marketplace review](deployments/automation-catalog/marketplace-review.md) for validation results and remaining Claude checks.

The [configured cloud routines](deployments/automation-catalog/README.md) run on Mondays at 5 AM and 6 AM Pacific. Generic plugin installation does not create these schedules. Package tests run separately from the top-level maintained-skills collection.

