---
name: pipeline-tracker
description: Create, open, update or summarize the job search pipeline board. Use to add a job, move a role to another stage, mark one applied, rejected, ghosted or passed, list follow-ups that are due, or ask how the search is going.
---

# Pipeline tracker

The tracker is a private artifact page (`${CLAUDE_PLUGIN_ROOT}/assets/tracker/index.html`) with a small database. The person drags cards on the board; Claude reads and writes the same records. Its address is `config.tracker_url`. Find the workspace and tool names with `${CLAUDE_PLUGIN_ROOT}/reference/workspace.md`.

The record fields, stages and write rules are in [references/schema.md](references/schema.md). Read it before the first write of a session.

## Create the tracker
1. If `config.tracker_url` is set and opens, stop: it exists. If it is empty, list the person's artifacts for one titled "Job Search Pipeline" and ask before reusing it.
2. Publish `${CLAUDE_PLUGIN_ROOT}/assets/tracker/index.html` as it is, titled "Job Search Pipeline", with these capabilities:
   ```json
   {
     "db": {},
     "downloads": {},
     "mcp": { "servers": [{ "server": "Google Drive", "tools": ["get_file_metadata"] }] }
   }
   ```
   `db` saves the jobs and is required. `downloads` powers Export CSV. `mcp` fills in document titles from Drive links; leave it out if they don't use Google Drive.
3. Read the `jobs` collection. An empty list means the database works. Don't add sample jobs.
4. Save the link to `config.tracker_url`, give it to them, and mention that it is private until they share it.

If this session can't publish artifacts, keep `tracker.csv` in the workspace with the schema's fields as columns, and tell them the board needs a Claude app with artifacts.

## Add a job
Check for the same company and role first. Then add a record with stage `interested` following the schema. Link to the posting on the employer's own site when it can be found, because board links go stale.

## Update a job
1. Get the record and confirm its company and role are the ones meant. Several records can share a company.
2. Change only the fields involved. Append to `history` when the stage changes; never replace it.
3. Name the company, role and change in the reply.

**Passing on a role:** stage `closed`, outcome `Passed`, their reason in `notes`, and empty `nextStep` and `nextDate`. Ask for the reason if they didn't give one.

**Ghosted:** set only when they say so.

## Report
- **Due:** open jobs with `nextDate` today or earlier, oldest first, each with its next step.
- **How is it going:** counts by stage, applications in the last 7 and 30 days, response rate (jobs that reached a screen divided by jobs applied to), and what is due. Use the `history` dates, not the current stage alone.

## Changing the page
If they want the board changed, edit their published copy and keep the `jobs` collection and field names so saved cards still load. Read the live page before republishing it.
