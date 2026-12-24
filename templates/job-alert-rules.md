# Job alert rules and ledger

Used by `job-alert-triage` and `search-job-boards`. Read down to `## Seen jobs`; search below it with grep.

## Watch list
Postings to flag right away if they show up again: company, role, why.

## Lanes
Show a job if it fits any lane.
- **Core:** (target titles and fields)
  - Search terms:
- **Variety:** (other work worth seeing, and which skills transfer)
  - Search terms:

## Pre-filter (pass without asking)
Pass only what is clearly off-target for every lane. When in doubt, show it.
- On-site or hybrid outside the home area in the config.
- Posted maximum pay below the floor in the config. Unposted pay is shown.
- Employers on the excluded list in the config; don't mention these.
- Alerts older than the limit in the config.
- Already on the tracker, or already in the ledger below.
- (roles never wanted)

## Alert sources
Gmail query for alerts still in the inbox:
`in:inbox from:(jobalerts-noreply@linkedin.com OR jobs-listings@linkedin.com OR match.indeed.com OR alert@indeed.com OR nexxt.com OR glassdoor.com OR ziprecruiter.com OR hiring.cafe OR noreply@jobright.ai OR jobs@inform.theladders.com)`

## Extra boards
Industry, local or company boards to include in board searches: name, address, how to search it.

## Board access notes
What works and what is blocked for each board, with the date tested.

## Decisions log
- yyyy-mm-dd: kept X, Y; passed Z; auto-passed N.

## Seen jobs
`key | company — role | K or P` (K = kept, P = passed). LinkedIn keys are the job number; other sources use `Source: Company — Role (Location)` or the source's own id.

## Application replies log
`date | company — role | thread id | classification | action`
