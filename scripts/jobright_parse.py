#!/usr/bin/env python3
"""Extract jobs from a Jobright alert email.

Jobright's PLAIN_TEXT body has no titles or companies, so fetch the thread with
Gmail get_thread messageFormat FULL_CONTENT (the result is too big and gets saved
to a tool-results JSON file) and pass that file here:
    python3 -I jobright_parse.py <saved get_thread json>
Prints one line per job: jobright id | company | title | location | pay | posted.
Job URL: https://jobright.ai/jobs/info/<id>
"""
import json, re, html, sys
d = json.load(open(sys.argv[1]))
for m in d["messages"]:
    h = m.get("htmlBody") or ""
    t = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    t = re.sub(r'<a [^>]*href="https://jobright\.ai/jobs/info/([0-9a-f]+)[^"]*"[^>]*>', r" [JOB \1] ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", html.unescape(t))
    seen = []
    for jid in re.findall(r"\[JOB ([0-9a-f]+)\]", t):
        if jid not in seen:
            seen.append(jid)
    for jid in seen:
        parts = [p.strip() for p in re.split(r"\[JOB " + jid + r"\]", t)]
        chunk = " ".join(p for p in parts[1:-1] if p)  # text between this job's links
        chunk = re.sub(r"\[JOB [0-9a-f]+\].*", "", chunk)
        print(jid, "|", chunk[:220])
