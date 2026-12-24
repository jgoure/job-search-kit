---
name: search-job-boards
description: Search job boards (LinkedIn, Indeed, HiringCafe, government, remote, tech and industry boards) for new openings, screen them against the person's lanes and pay floor, and add the ones they pick to the tracker. Use for "search the boards" or "find me jobs on <board>".
---

# Search job boards

Goal: a short, screened list of real, open jobs they haven't seen, so they choose what goes on the tracker. Never apply, contact employers, save searches or change account settings on a board. For job alert emails, use `job-alert-triage`.

## Before starting
Find the workspace with `${CLAUDE_PLUGIN_ROOT}/reference/workspace.md` and read `job-search.config.json`. Read `job-alert-rules.md` down to `## Seen jobs` for lanes, search terms, pre-filter, extra boards and board access notes. For honest fit notes, read sections 1.1 to 1.3 of `Career/career-file.md`.

## Scope
- Places, remote work and pay floor from the config; roles and search terms from the lanes.
- Posted within `config.max_posting_age_days` unless they ask for longer. Skip closed postings.
- If they name a board or lane, search only that.
- Check the career pages of `config.referral_companies` on every run. Screen them like the rest, and mark matches "Referral available".

## Boards
How to reach each board, and what to do when one is blocked: [references/boards.md](references/boards.md). "Board access notes" in the rules file is newer, so it wins.

Search boards that work without a browser first. For the others, use Claude in Chrome in a new tab. If no browser is available, search the rest and say which were skipped. If a board needs sign-in, ask them to sign in; never type a password.

## Steps
1. **Load the tracker** once, for repeats.
2. **Search** the boards in parallel where possible. Keep title, company, location, posted date, pay, link and a stable id. Prefer the employer's link over the board's.
3. **Merge** the same job across boards, then drop anything on the tracker or in the ledger. Check all ids in one grep.
4. **Screen** with the pre-filter. Also drop reposts of a job found directly, and likely scams: no company named, pay to apply, interviews only by chat app, high pay for simple work from home. When in doubt, show it. Flag watch list matches right away.
5. **Open the strongest,** about ten. Confirm each is still open and note level, team, location terms, pay, and anything that changes the fit, such as an individual contributor role despite a manager title.
6. **Show a shortlist** of up to about 15, grouped by lane and numbered across groups:
   `N. Company – Role · location · posted date · pay or "no pay listed" · board`
   with the role linked and one honest line on fit. Say how many more were found and passed. Put longer lists in `Logs/<yyyy-mm-dd>-board-search.md`.
7. **Wait for their picks** and add nothing else.
8. **Track** the picks as new leads, using `${CLAUDE_PLUGIN_ROOT}/skills/pipeline-tracker/references/schema.md`. Source is `<Board> search`. High for direct core-lane fits, otherwise Medium. Put the posted date and fit note in `notes`.
9. **Log** every job shown as kept or passed under "Seen jobs", one dated line in "Decisions log", and any change in "Board access notes". Insert lines; don't rewrite the file. Lasting preferences go into the lanes, pre-filter or config.

## Finish
One short reply: jobs added, boards searched, boards skipped and why, and anything they need to do.

Posted pay is the employer's range, never the person's ask. Don't write their salary expectations anywhere from this skill.
