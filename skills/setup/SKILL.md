---
name: setup
description: Set up or change a Job Search Kit workspace - folders, settings, target roles, career file, form answers, Gmail labels and the pipeline tracker. Use on first run, when another job search skill finds no workspace, or to change search settings.
---

# Set up the job search workspace

Creates the person's own workspace from the plugin's templates. Read `${CLAUDE_PLUGIN_ROOT}/reference/workspace.md` first: it covers the layout, how to find an existing workspace, and tool names.

If a workspace already exists, change only what was asked. Never overwrite a filled-in file with a template.

## Steps
1. **Choose the folder.** Suggest a "Job Search" folder in a place they already sync, such as Google Drive or a connected folder. It must not be inside the plugin folder or a public repository: it will hold contact details and work history.
2. **Copy the templates** from `${CLAUDE_PLUGIN_ROOT}/templates/`, skipping any file that already exists:
   - `job-search.config.json` and `job-alert-rules.md` to the workspace root
   - `career-file.md` and `employer-log.md` to `Career/`
   - `profile.json` to `ats/`
   - `${CLAUDE_PLUGIN_ROOT}/skills/job-application/references/ats-playbook.md` to `ats/playbook.md`

   Create `Jobs/` and `Logs/`.
3. **Settings.** Ask in small groups, and leave out what the resume or profile they share already answers:
   - Name as it should appear in file names, time zone, home area and nearby cities
   - Remote, hybrid or on-site; relocation; most travel they'd accept
   - Lowest base pay they'd consider
   - Employers never to show, and companies where they have a referral
   - Where to review drafts: `claude-docs` or `files`
4. **Lanes and pre-filter.** Ask which job titles and fields they want (core lane), what else is worth seeing (variety lane), and what they never want. Write these into `job-alert-rules.md` with search terms for each lane, and read them back in a few lines for a yes.
5. **Career file.** Ask for a current resume, and a LinkedIn PDF export if they have one. Fill `Career/career-file.md` from those only. List anything unclear, conflicting or missing a source as questions; don't fill gaps. Ask them to confirm it, because every application is checked against this file.
6. **Form answers.** Fill `ats/profile.json` from the confirmed career file. Ask for the rest or leave it `null`: the application skill asks when a form needs it. Never store passwords, government ID numbers, bank details or voluntary self-identification answers.
7. **Tracker.** Run the `pipeline-tracker` skill's "Create the tracker" steps, and save the link to `tracker_url`.
8. **Gmail (optional).** If Gmail is connected, create the labels in `config.gmail_labels` that don't exist yet. Suggest a filter that skips the inbox and files job alerts under the leads label; create it only if they say yes and a tool allows it, otherwise give them the steps.
9. **Remember the location.** Save one line, `Job search workspace: <path>`, to project memory or project instructions if the session has them.

## Finish
Say what is ready, list the values still empty, and name the first thing to try: "triage my job alerts", "search the job boards" or "apply to <link>".

## Connections
| Connection | Used for | Without it |
|---|---|---|
| Gmail | alerts, employer replies, confirmations | paste emails into the chat |
| Google Drive or a local folder | the workspace | a workspace is required |
| Claude in Chrome | filling forms, boards that block fetching | answers sheet to paste from; fewer boards |
| Google Calendar | proposing interview times | asks for times |
| Indeed | board search | web search |
