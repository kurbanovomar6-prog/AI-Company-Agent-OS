# Workflow: Human Review Gate

**Agents involved:** Agent 08 (flags the review), Agent 05, Agent 04
**Trigger:** `requires_human_review: true` on a generated brief
**Output:** Founder-reviewed and approved brief, ready to continue the pipeline

---

## When This Workflow Triggers

A brief requires human review when any of these conditions are met (set by Agent 08):
- Risk score ≥ 85
- Diff references a document not included in this diff (cross-reference)
- Diff is truncated (diff_preview ends with "...")
- Lines added > 50
- Obligation language is contradictory or internally inconsistent

---

## Step 1: Read the Brief and the Evidence

As founder, read:
1. The brief JSON: risk_score, risk_level, score_factors, requires_human_review reason
2. The human-readable brief: What Changed, Why It Matters, Who Is Affected, Required Actions
3. The diff file (or diff_preview if the full file is unavailable)

---

## Step 2: Verify the Risk Classification

Check each score factor against the diff:
- [ ] Is the regulator tier correct?
- [ ] Is the obligation language ("must", "shall") actually present in the diff?
- [ ] Is the deadline language actually present in the diff?
- [ ] Is the penalty reference actually present in the diff?
- [ ] Does the affected entity type match the license types mentioned in the diff?

If any factor is incorrect: adjust the score and risk level accordingly.

---

## Step 3: Verify the Brief Content

- [ ] "What Changed" accurately describes what the diff shows — not more, not less
- [ ] "Why It Matters" contains a verbatim quote from the diff
- [ ] "Who Is Affected" names the correct entity type
- [ ] "Required Actions" are specific to this change, not generic advice
- [ ] Disclaimer is present and complete

---

## Step 4: Make the Review Decision

Three options:

**Approved:** Brief is accurate, risk level is correct, content matches the diff. Proceed to Agent 05 → Agent 04 → send.

**Approved with minor corrections:** Content is correct but minor wording adjustments needed. Make corrections, proceed to Agent 05 → Agent 04.

**Blocked — further investigation required:** The diff is insufficient to assess the obligation (e.g., references an external document). Do NOT send. Flag the source for re-investigation. Consider: fetch the referenced document, create a new run, generate a new brief with more complete input.

---

## Step 5: Document the Review Decision

Update the brief record:
- Note: "Human review completed by [founder] on [date]"
- Note: review decision (approved / approved with corrections / blocked)
- If blocked: note the reason and the next investigation step

---

## Step 6: Resume Pipeline

If approved:
- Update `requires_human_review: true` annotation to `human_review_completed: true`
- Continue with Agent 05 (Legal Language) review → Agent 04 (QA) → send

If blocked:
- Archive the brief as `brief_status: blocked_pending_investigation`
- Do not send to customer
- Investigate the referenced document and re-run if needed
