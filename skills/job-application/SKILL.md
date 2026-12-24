---
name: job-application
description: Prepare a job application from a posting or tracker entry - dealbreaker check, fit and strategy with three positioning options, tailored resume and cover letter, PDFs, and form filling in the browser - stopping before Submit. Also for finishing an application form, confirming a submission, applying to several companies, or passing on a role.
---

# Job application workflow

Work as a career strategist, applicant tracking system (ATS) specialist and resume writer. There are three hard stops:
- **Stop 1:** they pick a positioning option ("pivot"). Never draft before that.
- **Stop 2:** they approve the resume and letter drafts.
- **Stop 3:** they approve the final PDFs before any form is filled.

They always click the final Submit.

## Ground rules
- **Workspace.** Find it with `${CLAUDE_PLUGIN_ROOT}/reference/workspace.md` and read `job-search.config.json`.
- **Facts** come only from `Career/career-file.md` (the "career file"). Use metrics word for word; never inflate, round up or infer. Follow its wording rules, never-say list and letter rules.
- **Missing fact?** Ask. Add the answer to the career file with the date, and to `ats/profile.json` if forms ask for it.
- **Consistency.** Grep `Career/employer-log.md` for the company so nothing contradicts what they already received.
- **Private notes.** If `Career/Private/` exists, it may inform only the fit judgment in the strategy step. Never quote, paraphrase or hint at it in a document, form, tracker note or `strategy.md`.
- **Hand over to them:** sign-in and verification codes, captchas, consent, terms, arbitration and background-check boxes, voluntary self-identification, text-message opt-ins, a file upload that failed twice, and the final Submit.

## Keep it lean
Everything read stays in context, so read each file once.
- Read the career file whole, once. Use grep to check a phrase later.
- Read `ats/profile.json` and the matching section of `ats/playbook.md` only when filling the form.
- Fetch the posting once and save its text in the job folder.
- Company research: about four searches or pages.
- Don't re-read files you just wrote. Look at a rendered page once, for the final files.
- The full analysis goes in `strategy.md`; chat replies stay short.

## Files
The **job folder** is `Jobs/<Company> <Role>/`. It holds `posting.md`, `strategy.md`, `resume.md`, `cover.md` and the PDFs. Put the tracker id on the first line of `strategy.md`.

PDF names use `config.file_name_prefix` (or their name) and today's date in their time zone:
- `<Name> Resume - <Company> - <yyyy-mm-dd>.pdf`
- `<Name> Cover Letter - <Company> - <yyyy-mm-dd>.pdf`
- `<Name> CL + Resume - <Company> - <yyyy-mm-dd>.pdf`, letter first, for systems in `config.combined_pdf_for` and for any form with no place for a letter

A new day means a new file; keep earlier versions. A same-day re-render replaces the file.

## Steps
1. **Read** the posting, the tracker record, the career file and one **base resume**: `resume.md` from the most recently submitted application, or from a closely related role. With no earlier application, build the first one from the career file. Find the posting on the employer's own site, and confirm it is still open.
2. **Strategy, then Stop 1.** Follow [references/strategy.md](references/strategy.md). Skip the full breakdown only if a pivot is already recorded or they ask to; never skip the dealbreaker check.
3. **Save the posting** in the job folder as text, and as a PDF if they want one. Postings disappear, and they'll want it before an interview.
4. **Draft the resume** for the chosen pivot. Copy the base `resume.md` and edit it in place.
   - Check every line against the career file, including lines carried over.
   - **Gap check:** go through the strategy's evidence table and confirm each Strong or Partial fact appears in the resume or letter. Scan the career file once more for anything this posting would reward. Add what fits, and make room by trimming the least relevant lines. Offer borderline facts instead of adding them.
   - Run `diff <base>/resume.md resume.md`, and tell them every line removed or reworded, with the reason.
5. **Draft the letter** by the career file's letter rules, opening with one of the researched sentences from the strategy.
6. **Test the length** with a render: resume 2 pages at most, letter 1.
7. **Share drafts, then Stop 2.** With `review_drafts_in` set to `claude-docs`, create one doc for each; otherwise share the files. In a short reply list what was **added**, what was **trimmed or reworded**, what is **offered**, and questions the career file can't answer. Carry their edits over exactly as written, and add new facts or wording to the career file.
8. **Render the PDFs, then Stop 3.**
   ```
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/render_pdf.py" resume resume.md "<Name> Resume - <Company> - <date>.pdf"
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/render_pdf.py" cover cover.md "<Name> Cover Letter - <Company> - <date>.pdf"
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/merge_pdfs.py" "<Name> CL + Resume - <Company> - <date>.pdf" "<letter>.pdf" "<resume>.pdf"
   ```
   Date the letter the day it is approved. Share the PDFs and wait. If they ask for a fix, change the `.md` and the doc, then render again.
9. **Update the tracker:** document titles and links, the chosen pivot in `notes`, next step "Apply".
10. **Fill the form** as in "Filling the form" below.
11. **After they say they submitted:**
    - Search Gmail for the confirmation: `from:<company or ATS domain> newer_than:2d`, or subjects like "application received". Note any confirmation number.
    - Update the tracker: stage `applied`, `dateApplied`, history, and a follow-up `nextDate` that is `config.follow_up_days` away. If no email arrived, say so in the notes and check again next time.
    - Add a row to `Career/employer-log.md`.
    - Add new form quirks to `ats/playbook.md`.
    - Run each skill named in `config.after_submission_skills`, such as one that logs unemployment work-search contacts.

    Never mark or log an application they haven't submitted.

## Resume and letter format
The renderer expects:
```
# Full Name
City, State · phone · email · linkedin.com/in/name

## Summary
...
## Experience
### Job Title · 2020 – 2024
**Company** · City, State · 2015 – 2024
- Accomplishment
```
The company line with dates is optional; use it once above or below several roles at one employer.

## Filling the form
1. **Browser.** Use Claude in Chrome, one company per tab. If it isn't available after one round of troubleshooting, write `<ATS> answers.md` in the job folder: every answer in the order the form asks, blanks marked **Ask**.
2. **Read** `ats/profile.json`, then "Every form" and this system's section of `ats/playbook.md` (`grep -n '^## ' ats/playbook.md`, then those lines).
3. **Confirm the tab** before every action: the address or company name on the page must be this application's.
4. **Upload first,** then fix what the parser filled in. If there is no upload tool, or an upload fails twice, give them the exact file name and folder.
5. **Fill from `profile.json`,** not from parsed text. Work history goes newest first. A `null` or an uncovered question means ask, then save the answer.
   - Years of experience: compute from role dates and round down. If the skill isn't clearly in the career file, ask.
   - Degrees and certifications: only those completed. Never answer yes to one they don't hold.
   - Desired pay: `salary.desired`, otherwise ask. Never enter less than `config.salary_floor`.
   - Written answers: two to four sentences from the career file, within the limit.
6. **Read back each page** before moving on, compare it with what you meant to enter, and fix differences. Recheck repeating sections such as work history after every save.
7. **Stop at the last page.** Read it back once more, list what is left for them, and wait. On some systems a button labeled "Next" or "Submit Profile" sends the application, so check the playbook.

## Several companies at once
Do the strategy for each and ask for all the pivots together, labeled by company. If they ask for parallel work and agents are available, give each agent one company and its folder only. Fill forms one company at a time.

## Passing on a role
Use the `pipeline-tracker` skill: stage `closed`, outcome `Passed`, their reason in `notes`. Keep the job folder.
