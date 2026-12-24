# Tracker schema

Collection: `jobs`. Document id: `company-role` in lowercase with hyphens, such as `acme-office-manager`. Cards added on the board have generated ids, so match on company and role, not on the id.

| Field | Value |
|---|---|
| `company`, `role` | as posted |
| `stage` | `interested`, `shortlist`, `applied`, `screen`, `interview`, `offer`, `closed` |
| `outcome` | empty unless closed: `Passed`, `Rejected`, `Withdrew`, `Ghosted`, `Declined`, `Accepted` |
| `priority` | `High`, `Medium`, `Low` |
| `source` | where it was found, such as `LinkedIn job alert` or `Indeed search` |
| `location`, `comp` | as posted, or empty |
| `url` | the posting, on the employer's site when possible |
| `dateAdded`, `dateApplied`, `nextDate` | `yyyy-mm-dd` in the person's time zone, or empty |
| `nextStep` | the next action, short |
| `contact` | recruiter or hiring manager |
| `notes` | plain text; add dated lines rather than replacing what is there |
| `resumeTitle`, `resumeUrl`, `coverTitle`, `coverUrl` | exactly what the employer received |
| `history` | list of `{ "stage": "...", "date": "yyyy-mm-dd" }`, oldest first |
| `updatedAt` | ISO timestamp, set on every write |

## What the board shows
- Stage `interested` appears as "To review": leads nobody has read closely yet. `shortlist` holds roles that clear the person's bar.
- Closed jobs fill two columns: "Passed / Withdrew" for those outcomes, "Closed" for the rest.
- A card is due when it is open and `nextDate` is today or earlier.
- Low priority cards are dimmed.

## New lead
```json
{
  "company": "Acme", "role": "Office Manager", "stage": "interested", "outcome": "",
  "priority": "Medium", "source": "LinkedIn job alert", "location": "Remote (US)", "comp": "",
  "url": "https://example.com/jobs/123", "dateAdded": "2026-01-15", "dateApplied": "",
  "contact": "", "nextStep": "Read the full posting", "nextDate": "", "notes": "",
  "resumeTitle": "", "resumeUrl": "", "coverTitle": "", "coverUrl": "",
  "history": [{ "stage": "interested", "date": "2026-01-15" }],
  "updatedAt": "2026-01-15T17:00:00Z"
}
```

## Writing safely
- Read the record right before changing it, and pass its version (`if_version` or the tool's equivalent) so a card moved on the board isn't overwritten.
- Prefer an update of the changed fields. A `set` replaces the whole record.
- On a version conflict, read again and redo the change.
- Add several new leads in one batch.
