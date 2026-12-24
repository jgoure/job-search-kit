# Alert sources

Formats change. If a source stops matching this, work from the email itself and note the change in the workspace's `job-alert-rules.md`.

- **LinkedIn** (jobalerts-noreply@, jobs-listings@linkedin.com): digests of several jobs. Plain text works but is long because of tracking links. The id is the number in `/jobs/view/<id>/`; the clean link is `https://www.linkedin.com/jobs/view/<id>/`.
- **Indeed** (match.indeed.com, alert@indeed.com): loose matching, so screen hard. "Use your skills in a new industry" matches rarely fit.
- **HiringCafe** (hiring.cafe): digests; each posting page links to the employer's application system.
- **Jobright** (noreply@jobright.ai): plain text has no titles or companies. Fetch the full content, save the result to a file, and run:
  `python3 -I "${CLAUDE_PLUGIN_ROOT}/scripts/jobright_parse.py" <saved file>`
  The id is the hex string in `jobright.ai/jobs/info/<id>`. Matches are nationwide. Single-job alerts can be screened from the subject line when the title is clearly off-target.
- **Ladders** (jobs@inform.theladders.com): each job is a linked title followed by `Company | Location`. Links are redirects without a stable id, so the ledger key is `Ladders: Company — Role (Location)`. "Virtual / Travel" means remote. Mail without a job list is marketing.
- **State workforce sites:** digests often leave out the employer. Open the posting to get the employer and full description before showing a possible match. Use the posting id as the key.
- **Nexxt, ZipRecruiter, Glassdoor:** mostly repeats of other boards. Match on company and role.

## Reposts
Some "employers" on job boards only repost other companies' jobs: small staffing or recruiting accounts, "confidential" companies, or a listing whose apply button leads to another board. Click through to find the real employer, use its name, and check the tracker for an earlier application to the same role. If the employer can't be confirmed, say so.
