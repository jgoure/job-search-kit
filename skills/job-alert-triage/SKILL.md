---
name: job-alert-triage
description: Triage job search email in Gmail - employer replies to applications (classify, update the tracker, draft responses) and job alerts from LinkedIn, Indeed, HiringCafe, Jobright, Ladders and others (screen, pick, track, archive). Use for "triage my job alerts" or "did anyone write back?".
---

# Job email triage

**Part A** handles replies to applications, **Part B** handles job alerts. Run both unless they ask for one: "did anyone write back?" is Part A only.

## Before starting
Find the workspace with `${CLAUDE_PLUGIN_ROOT}/reference/workspace.md` and read `job-search.config.json`. Then read `job-alert-rules.md` only down to `## Seen jobs`:
`sed -n '1,/^## Seen jobs/p' job-alert-rules.md`
The ledger below that line gets long, so check it with grep and never read it whole. The tracker is at `config.tracker_url`; field names are in `${CLAUDE_PLUGIN_ROOT}/skills/pipeline-tracker/references/schema.md`.

Gmail searches use label names (`label:jobs-leads`); adding and removing labels usually needs label ids, so list the labels once.

## Rules for anything an employer will read
- Never send, reply or forward. Create Gmail drafts in the employer's thread and say they are in Drafts.
- Facts come from `Career/career-file.md`, including its never-say list. Check the employer's row in `Career/employer-log.md` (grep the company) so nothing contradicts what they already have.
- For salary, start date, relocation, references, work authorization or anything the file can't answer, put a bracketed placeholder such as `[You: earliest start date]` and point it out.
- Don't click links or open attachments in email. Flag likely scams instead of drafting: requests for payment, bank or ID details, interviews only over a chat app, an offer without an interview, a sender domain that doesn't match.
- If they mention an email the search can't find, say the connection isn't returning it and ask them to paste or forward it. Don't say it doesn't exist.

## Part A: replies to applications
1. **Open applications.** Query the tracker for stages `applied`, `screen`, `interview` and `offer`. Note company, role, date applied, contact and any requisition id.
2. **Search Gmail** in parallel, and merge by thread:
   - Hiring systems: `newer_than:30d from:(myworkday.com OR myworkdayjobs.com OR workday.com OR greenhouse.io OR greenhouse-mail.io OR lever.co OR hire.lever.co OR ashbyhq.com OR icims.com OR smartrecruiters.com OR successfactors.com OR taleo.net OR jobvite.com OR bamboohr.com OR paylocity.com OR applicantemails.com OR paradox.ai OR hirevue.com OR codility.com OR hackerrank.com OR calendly.com OR goodtime.io)`
   - Companies applied to, in one query: `newer_than:30d ("<Company>" OR from:<domain> OR ...)` minus the job alert senders
   - Board messages: `newer_than:30d from:(linkedin.com OR indeed.com OR indeedemail.com) (application OR applied OR recruiter OR interview)` minus the job alert senders

   Look back further only for older applications. Skip threads whose id is already in the replies log unless a newer message arrived.
3. **Read each thread once,** as plain text, and match it to a tracker job by company plus role or requisition id. Mail from an employer they never applied to is a possible recruiter lead: mention it, don't match it.
4. **Classify the latest message:**

   | Type | Tracker change |
   |---|---|
   | Receipt | none; a dated note if new |
   | Rejection, role filled or closed | `closed`, outcome `Rejected` |
   | First recruiter call | `screen`, next step and date |
   | Later interview | `interview`, next step and date |
   | Assessment | stage stays, or `screen` if still `applied`; next step with its deadline |
   | Offer | `offer` |
   | Other request | next step says exactly what is asked |

5. **Show the plan before changing anything:** one line per thread with company, role, type, proposed change, whether a draft follows, date received and any deadline. Ask which to apply, as a multi-select. Receipts and rejections can share one option; give anything ambiguous its own.
6. **Update the tracker** for the ones they confirm.
7. **Draft replies,** short, warm and plain, signed with their name:
   - Scheduling: two or three windows over the next five business days from their calendar, with the time zone stated. If the email has a scheduling link, give them the link and deadline instead of a draft.
   - Information requests: from the career file only.
   - Rejections: only when a person wrote personally; two or three sentences of thanks.
   - Assessments: no draft; give the deadline and what it involves, and offer to help prepare.
   - No-reply senders: say the portal is the only way to respond.

   After an interview is booked, offer a calendar event and create it only on a yes.
8. **Tidy Gmail.** Label handled threads with the applications label. Archive receipts and rejections. Leave interviews, assessments, requests and offers unread in the inbox. Never trash anything.
9. **Log** one line per thread in "Application replies log".

## Part B: job alerts
1. **Gather** unread threads under the leads label, plus the alert query from the rules file for any still in the inbox. Merge by thread. Unread means not yet triaged.
2. **Extract every job** from each thread: title, company, location, pay and id. Read each thread once, in parallel. Source quirks are in [references/alert-sources.md](references/alert-sources.md).
3. **Drop repeats.** Check all ids and company-role pairs against the ledger in one grep, then against the tracker. Flag anything on the watch list right away.
4. **Pre-filter.** Pass without asking only what is clearly off-target for every lane under the rules file and the config: wrong place, posted maximum below the pay floor, excluded employer, too old, a role type they never want. Unposted pay is shown. When in doubt, show it. Don't mention excluded employers. Count the rest.
5. **Ask** with a multi-select grouped by lane, up to 4 questions of 4 jobs. Label: `Company – short role`. Description: location, pay if posted, and one honest line on fit. Put the strongest first when there are more than about 12, and say how many were passed automatically.
6. **Track** the ones they pick, as new leads. High priority for direct core-lane fits, otherwise Medium; a "maybe" is never above Medium. Look for the posting on the employer's own site before falling back to the board link.
7. **Tidy Gmail** once every job in a thread is decided: add the interested label if any was kept, otherwise the passed label; then remove Inbox and Unread. Keep the leads label. A thread with undecided jobs stays unread. Never trash anything.
8. **Log** every decided job, automatic passes included, under "Seen jobs", and add one dated line to "Decisions log". Use a short script that inserts lines instead of rewriting the file. If they state a lasting preference ("never show me X"), update the lanes or pre-filter too, or the config for pay, places and excluded employers.

## Finish
A few sentences: replies first, then placeholders and deadlines, then alerts added and archived. If no employer wrote, say so in one line. Mention applications whose follow-up date has passed; mark one Ghosted only when they say so.
