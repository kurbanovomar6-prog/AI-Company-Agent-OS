# Workflow: Monitoring to Brief

**Agents involved:** Agent 06, Agent 07, Agent 08, Agent 05, Agent 04
**Trigger:** Source monitor detects a CHANGED run
**Output:** Approved compliance brief ready to send to customer

---

## Step 1: Source Monitor Detects CHANGED (Agent 06)

Automated: the monitoring pipeline runs and produces a run result with status = CHANGED.

Verify the run log contains:
- [ ] run_id, source_id, url, fetched_at
- [ ] current_hash, previous_hash
- [ ] normalized_length, normalized_length_prev (quality check passes)
- [ ] lines_added, lines_removed, diff_preview
- [ ] raw_snapshot_path, normalized_current_path, normalized_previous_path

---

## Step 2: Create Evidence Record (Agent 07)

Run Agent 07 with the run result.

Expected: evidence record created with record_status = 'pending'.

Verify:
- [ ] All file paths written and files exist on disk
- [ ] Integrity check runs: SHA-256 recomputed from normalized file

If integrity check passes:
- [ ] record_status → 'complete', integrity_status → 'VERIFIED'
- → Proceed to Step 3

If integrity check fails:
- [ ] record_status → 'integrity_error'
- [ ] HALT: alert operator, investigate cause, do NOT proceed to brief

---

## Step 3: Generate Compliance Brief (Agent 08)

Run Agent 08 with the completed evidence record.

Provide: record_id, diff content, source specification (regulator, tier, url).

Expected output:
- [ ] Risk score computed with all factors listed
- [ ] risk_level set (Low / Medium / High)
- [ ] `requires_human_review` flag set correctly
- [ ] Brief JSON structure complete
- [ ] Human-readable brief complete (What Changed, Why It Matters, Who Is Affected, Required Actions)
- [ ] Full disclaimer injected as last section

If `requires_human_review: true`:
- Founder reviews brief before proceeding to Step 4.
- Do not send without founder approval.

---

## Step 4: Legal Language Review (Agent 05)

Pass the full brief text to Agent 05.

Expected: APPROVED or PUBLISH AFTER FIXES.

If PUBLISH AFTER FIXES:
- Apply fixes.
- Re-submit to Agent 05.
- Do not proceed until APPROVED.

---

## Step 5: QA Review (Agent 04)

Pass the approved brief to Agent 04.

Provide: full brief text + evidence record (for verification that brief matches diff).

Expected: APPROVED.

If CONDITIONAL or DO NOT USE:
- Fix blockers.
- Re-submit.

---

## Step 6: Send to Customer

After Agent 04 approves:
- [ ] Update downstream section of evidence record: `brief_triggered: true`, `brief_id`, `brief_generated_at`
- [ ] Send via email dispatcher
- [ ] Log: `sent_to_customers: true`, `customer_ids: [list]`

---

## Decision Points

| Condition | Action |
|-----------|--------|
| integrity_error | HALT — do not generate brief. Alert operator. |
| requires_human_review: true | Pause at Step 3. Founder reviews. |
| Agent 05 finds HIGH RISK | Fix and re-submit before proceeding. |
| Agent 04 finds BLOCKER | Fix and re-submit before sending. |
