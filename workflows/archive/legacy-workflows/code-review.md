# Workflow: Code Review

**Agents involved:** Agent 02, Agent 03, Agent 04, Agent 07 (for evidence record changes)
**Trigger:** A new feature or bug fix is ready for review before merging
**Output:** Approved code, ready to merge

---

## Step 1: Confirm User Story Exists (Agent 02)

Before code review, verify:
- [ ] A user story with acceptance criteria exists for this feature
- [ ] The "done when" statement is specific and testable
- [ ] This feature is in "Now" status in the backlog

If no user story exists: create one with Agent 02 before reviewing code.

---

## Step 2: Self-Review (Agent 03)

Before submitting to Agent 04, the author (Agent 03 context) should verify:
- [ ] Every HTTP request has timeout and max_retries
- [ ] Every evidence record operation has the immutability check
- [ ] No credentials in code
- [ ] Every external call has error logging
- [ ] No silent exception swallowing

---

## Step 3: QA Review (Agent 04)

Submit to Agent 04:
- Full code file(s) or diff
- The acceptance criteria from Agent 02
- Any known concerns

Expected: BLOCKER / ISSUE / NOTE findings + merge decision.

If DO NOT MERGE:
- Fix all blockers.
- Re-submit to Agent 04.

If MERGE AFTER FIXES:
- Fix issues.
- Self-review the fixes (Step 2).
- Re-submit to Agent 04 if any fixes were non-trivial.

---

## Step 4: Evidence Record Compatibility (Agent 07 — if applicable)

Required only if the code change touches:
- `evidence_records` database table
- Evidence record file storage paths
- Integrity check logic
- Brief generation that reads from evidence records

If applicable:
- [ ] Submit the schema change or affected function to Agent 07 for review
- [ ] Agent 07 confirms compatibility with the evidence record JSON schema

---

## Step 5: Disclaimer Compliance (Agent 05 — if applicable)

Required only if the code change affects:
- Brief generation output
- Alert email templates
- Any customer-facing text

If applicable:
- [ ] Submit the output template text to Agent 05
- [ ] Agent 05 confirms no forbidden phrases and disclaimer is correctly injected

---

## Step 6: Merge

After all relevant reviews pass:
- [ ] Create a focused commit describing the change (not "cleanup" or "misc fixes")
- [ ] Confirm the acceptance criteria from Step 1 are met by the merged code

---

## Decision Points

| Condition | Action |
|-----------|--------|
| No user story exists | Create one with Agent 02 before reviewing |
| Code touches evidence_records | Agent 07 review required before merge |
| Code affects brief output text | Agent 05 review required before merge |
| Agent 04 finds BLOCKER | Fix and re-submit. Do not merge with open blockers. |
