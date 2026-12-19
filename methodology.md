# Methodology

**What is covered.** Bills, enacted laws, agency rules, executive orders and court actions about artificial
intelligence that AI Threads tracks in the United States, at the state and federal level. This is a tracked
sample, not every AI-related bill in existence. Counts describe what we track.

**Sources.** Official legislature and agency websites, Congress.gov, the Federal Register, and LegiScan
(state bill data, CC BY 4.0). Every record links to its official source (`official_url`) and to its
AI Threads page (`url`).

**Stages.** Each item gets one current stage: introduced, in committee, passed one chamber, passed,
signed, effective, enjoined, vetoed, failed, expired, revoked, published (rules), or "Status not confirmed"
when no dated official action has been recorded yet. Copies of the same bill are merged into one record.

**Dates.** `stage_date` is the date of the latest recorded official action. `effective_date` is the
date the law takes effect, when the official text or record states it. `deadlines.json` adds checked
compliance start dates and comment deadlines, each with a link.

**Updates.** The site checks sources daily; this repository is refreshed from the live endpoints with
`scripts/refresh.py`. The `updated` field in each JSON file gives the data date.

**Limits.** AI-assisted classification can miss items or assign a topic imperfectly. Not legal advice:
check the official source before relying on any record. Report errors to support@aithreads.org.
