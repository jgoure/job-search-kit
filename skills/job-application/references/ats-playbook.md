# ATS playbook

How common application systems behave, for Claude in Chrome. Setup copies this file to the workspace as `ats/playbook.md`, where it grows. Employers customize their forms and vendors change them, so check the page before trusting a note.

Add what you learn to the right section: `- (yyyy-mm-dd, <Company>) <quirk>. Fix: <what worked>.`

## Every form
- Confirm the tab before every action. Never answer from memory of another company's form.
- Work history goes newest first. Some forms insert each new entry at the top of the list; there, add the oldest first.
- Radio buttons: if the form tool fails, click the option or its label. Hidden radios respond to a click on `label[for=<id>]`.
- Searchable dropdowns: click, type to filter to one match, wait, pick it, then read the value back. Typed text alone often doesn't count.
- Setting a field by script needs the native value setter plus `input`, `change` and `blur` events. If a value vanishes after saving, focus the field and type it instead.
- Never fill hidden or unlabeled text fields: they are often spam traps.
- Parsers scramble work history: merged employers, January to December dates, wrong cities, a guessed graduation. Overwrite every field, then delete extra rows.
- Uploading a resume again parses it again. Recheck address and phone afterward.
- If every browser action fails with an error about another extension's page, a password manager popup is open. Ask them to close it.
- A page dialog freezes browser tools. Ask them to close it.
- Uploads: try the file input directly and retry once. Some sessions have no upload tool.
- Read back before moving on:
  ```js
  [...document.querySelectorAll('input,textarea,select')]
    .filter(e => e.type !== 'hidden' && e.type !== 'password' && e.offsetParent !== null)
    .map(e => ({
      label: e.labels?.[0]?.innerText.trim() || e.getAttribute('aria-label') || e.name || e.id,
      type: e.type,
      value: /checkbox|radio/.test(e.type) ? e.checked : e.value
    }))
  ```
  Return objects, not joined strings: output with `=` or `&` may be blocked. Custom widgets keep their value in a nearby element or an `aria-*` attribute.
- Record written answers before the person submits; the page may be gone afterward.

## Workday
- One account per employer. Pages: My Information, My Experience, Application Questions, Voluntary Disclosures, Self Identify, Review.
- "Apply Manually" skips the parser.
- **Saving My Experience again can drop rows.** After every save, count the rows and check titles and dates.
- On experience rows, focus and select each field, then type. Values set by script can look saved and disappear later.
- Dates: focus the month box and type MMYYYY.
- Dropdowns: click the button, then the visible option. Limit searches to the main area; the page header has a similar menu.
- "How did you hear" is often nested. Skills and field of study are type-ahead lists: type, press Enter, pick.
- Degree lists differ, and some have no "incomplete" option. Leave unfinished study off rather than choose a degree not held.
- The resume field often accepts several files, so the letter can go there too.

## Greenhouse
- One page. Resume and cover letter have separate file fields; when the letter field is missing, use the combined PDF.
- Fill plain text fields first, then the dropdowns: click, type, Return.
- The country choice can be the phone prefix. Pick it before entering the phone number, because changing it can clear the number.
- Location suggestions take a couple of seconds.
- If a school isn't listed, choose Other.
- If a company page embeds the form in a frame, open `https://job-boards.greenhouse.io/embed/job_app?for=<board>&token=<job id>` directly.

## Ashby
- One page. Skip "Autofill from resume" and upload to the Resume field. If there is no letter field, use the combined PDF.
- Yes/No questions are buttons; read the answer from the button's active state, not the hidden checkbox.
- Location is a type-ahead list.
- "Other website" may be required; a LinkedIn address works.
- Some employers limit how many applications one person can send in a period.

## Lever
- One page. Usually no letter field, so use the combined PDF.
- Wait for the resume parse to finish before typing, about ten seconds.
- The parser may fill "Current company" with a past employer. Correct it.
- Pick the location from the suggestions; typed text alone isn't saved.

## iCIMS
- Starts with an email page, often with a captcha and a privacy box: hand it over.
- The form sits inside a frame, so tools may only see the outer page. Work in the frame's document, or by screenshot.
- **"Submit Profile" can send the whole application,** with no later step for a letter. Use the combined PDF as the resume, and treat that button as the final Submit.
- Country, state and similar lists are custom: open the box next to the hidden select, then click the result.
- Some employers add a second, embedded employment application that scripts can't reach. Hand it over with an answers sheet.
- Return can trigger "Save & Return Later".

## Workable
- One page, sometimes with extra questions. The letter may be a text box or a file field.
- Yes/No answers are custom radios: click them and read `aria-checked`.
- New education and experience entries go to the top, so add the oldest first.
- Date boxes need typing, not script.
- After uploading the letter, check that the resume is still attached.

## SmartRecruiters
- The form is in shadow DOM, so page-reading tools may see nothing. Walk the shadow roots by script to find fields, then click and type.
- City, school, title and company need a click on a suggestion.
- Dates accept typed `YYYY-MM-01`, then Tab.
- New entries go to the top. Descriptions may reject semicolons.
- File uploads usually need the person.
- With no letter field, paste the letter into "Message to the hiring team". The questions page may end in Submit with no review.

## Paylocity
- No account. A resume popup may block the page: have the person use it to upload; hiding it by script can freeze the tab.
- Unchecking "Fill out application with my resume", when offered, skips the parser.
- Type work history dates. Dates set by script can be missing on the review page.
- Picking an address suggestion may clear the country.
- "Reason for leaving" may be required.
- Not every form has a review step, so check before clicking Next on the last page.

## UKG / UltiPro
- Account per employer, one long page. Use the Documents section to upload the resume and letter and set each file's type.
- Work history shows in reverse order of entry, so add the oldest first.
- Location may be limited to 20 characters.

## BambooHR
- One page with one file field: use the combined PDF. Ends with a captcha.
- State is a custom dropdown. Desired pay may be required.

## Breezy
- One page. The parser creates junk work history and a long summary: delete and re-enter.
- Has a letter text box. Phone is optional and may agree to text messages.

## Rippling
- One page, no account. Separate resume and letter uploads.
- Pick the location from the suggestions.
- Open the pronouns list without typing; the list reorders as you type.

## isolved
- Starts with a one-time code: hand it over.
- Text boxes set by script can come back blank. Type them.
- Files from an earlier application may still be attached. Remove them first.

## SuccessFactors
- Account per employer, one long page. "Apply" at the bottom is final.
- Limit each dropdown search to that field's own list; options from another row can be picked by mistake.
- If the school isn't listed, choose Other and type the name.

## Phenom
- About four steps with no review page. The last step holds self-identification, signature and Submit together, so stop on arriving there.
- Dates use a month picker that ignores typing: click through the years.
- The upload shows a page dialog that can freeze browser tools.

## Taleo
- Account per employer, several steps, and sessions time out. Save often, and check the review page.

## Dayforce
- Account per employer. Work history and education are added in separate dialogs; check that each one saved.

## ADP
- Account per employer, several steps. Recheck every parsed field and save each step.

## HireBridge
- One page, no account, resume only. Uploading again overwrites city and phone.

## Amazon
- Sign in, then sections with a saved profile. Check that saved answers are current. No letter field: use the combined PDF. An online assessment may follow by email with a deadline.

## LinkedIn Easy Apply
- Browser scripts may not reach the popup; click and use screenshots.
- Answers can be filled in from earlier applications. Check each one, and the attached resume.
- Leave "Follow company" as it is and point it out.
- "Apply" without "Easy" goes to the employer's system: use that section.

## Indeed Apply
- Choose the tailored resume, not the saved Indeed one. Screening questions are often knockouts.

## Company website forms
- Usually one page with one file field: use the combined PDF. Submitting may agree to calls and texts, so point that out.

## Unknown system
- Read the whole page, fill from top to bottom, and find out which button is final before clicking any. Add a section here afterward.
