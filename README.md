# Job Search Kit

A Claude plugin that runs a job search with you: it triages job email, searches job boards, tracks every role on a pipeline board, and prepares tailored applications. You approve every document and click every Submit.

## What's inside

| Skill | What it does | Try |
|---|---|---|
| `setup` | Creates your workspace: settings, target roles, career file, form answers, tracker | "Set up my job search" |
| `job-alert-triage` | Sorts employer replies and job alerts in Gmail, updates the tracker, drafts responses | "Triage my job alerts" |
| `search-job-boards` | Searches boards, screens results against your targets, adds the ones you pick | "Search the job boards" |
| `job-application` | Checks dealbreakers, suggests three ways to position you, writes the resume and letter, fills the form | "Apply to <link>" |
| `pipeline-tracker` | Creates and updates the board, lists follow-ups that are due | "What follow-ups are due?" |

It also includes the tracker page, templates for your workspace, a starter playbook for about 20 application systems, and scripts that make the PDFs.

## Install

In Claude Code:

```
claude plugin marketplace add jgoure/job-search-kit
claude plugin install job-search-kit@job-search-kit
```

To try it from a local copy: `claude --plugin-dir ./job-search-kit`

Then say "Set up my job search". Setup asks for a folder and a current resume, and publishes your own empty tracker.

## Requirements

- A folder for your workspace, local or in Google Drive
- Gmail connected, for triage
- Claude in Chrome, for filling forms and for boards such as LinkedIn
- A Claude app that can publish artifacts, for the tracker board
- Python 3 and Chrome, Brave, Edge or Chromium, for PDFs; `pip install pypdf` to combine a letter and resume into one file

Google Calendar and Indeed connections are optional.

## How it fits together

```
job alerts ─┐
            ├─► To review ─► Shortlist ─► Applied ─► Screen ─► Interview ─► Offer
job boards ─┘        (pipeline tracker)      ▲
                                             │
                       strategy ► drafts ► PDFs ► form ► you submit
```

- **One source of facts.** Resumes, letters and form answers come from your career file. Missing facts become questions.
- **It remembers.** Every job you decide on is logged, so you don't see it twice.
- **It learns.** New form quirks go into your copy of the playbook.

## Privacy

Your data stays in your workspace folder, not in this plugin. Don't put the workspace inside a public repository. The `.gitignore` blocks the usual file names as a backstop. The tracker is a private artifact in your account until you share it.

The skills never send email, submit applications, enter passwords or answer voluntary self-identification questions.

## Customize

- Target roles, search terms and filters: `job-alert-rules.md`
- Pay floor, places, labels and follow-up timing: `job-search.config.json`
- Resume and letter rules: sections 1.6 to 1.8 of `Career/career-file.md`
- Extra steps after each application, such as logging unemployment work-search contacts: add your own skill's name to `after_submission_skills`

## License

[MIT](LICENSE)
