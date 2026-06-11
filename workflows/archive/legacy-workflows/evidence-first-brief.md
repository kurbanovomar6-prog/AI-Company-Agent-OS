# Workflow: Evidence-First Brief

**Agents involved:** Agent 07, Agent 08, Agent 05, Agent 04
**Trigger:** Manual brief generation request (not triggered by automated monitoring)
**Use case:** Demo brief, first-time setup verification, customer request for historical evidence

---

## Pre-Check: Evidence Record Must Exist

A brief can only be generated for a run that already has a complete evidence record.

- [ ] Identify the record_id of the relevant evidence record
- [ ] Confirm `record_status: complete` in the database
- [ ] Confirm `integrity_status: VERIFIED`

If no complete evidence record exists for this run:
- Do NOT generate a brief.
- Run the monitoring pipeline first (see `workflows/monitoring-to-brief.md`).

---

## Step 1: Retrieve Evidence Record (Agent 07)

Retrieve the full evidence record for the record_id.

Verify all required fields are populated:
- [ ] source section complete (source_id, regulator, url, tier)
- [ ] run section complete (run_id, fetched_at, http_status)
- [ ] content section complete (current_hash, previous_hash, normalized lengths)
- [ ] change section complete (lines_added, lines_removed, diff_preview)
- [ ] files section complete (all four paths present)
- [ ] integrity section: hash_verified = true, integrity_status = VERIFIED

---

## Step 2: Read the Diff File

Read the actual diff file from the path in `files.diff`.

The diff is the primary input for brief generation. The diff_preview in the record may be truncated — use the full diff file.

---

## Step 3: Generate Brief (Agent 08)

Run Agent 08 with:
- Complete evidence record
- Full diff content
- Source specification (tier, regulator, display name, url)

See `workflows/monitoring-to-brief.md` Steps 3–5 for the rest of the process.

---

## Demo Brief Notes

If generating a brief for demo purposes (not a real customer send):
- Use real evidence records from the test run database — not invented data.
- Mark the brief with: `brief_status: demo` (not `ready_to_send`).
- Apply full legal and QA review even for demos — a demo brief represents the product's quality.
- Do not include real customer IDs in the downstream section.
