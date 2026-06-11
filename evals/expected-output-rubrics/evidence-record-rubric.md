# Evidence Record Rubric
## Purpose
Evaluate whether an evidence record is complete, reproducible, and eligible to support a StatuteProof brief.
## When To Use
Use before any brief draft, audit note, or customer-facing reference relies on an evidence record.
## Scoring Scale
Score 5 means the dimension is strong enough to proceed.
Score 3 means usable after specific fixes.
Score 1 means materially weak and should not pass review.
Score 0 means missing, unsafe, or unusable.
## Dimension 1: File completeness
- 5: All 6 required files are present at the declared storage path.
- 3: One non-blocking supporting file needs clarification.
- 1: Multiple expected files are missing or misnamed.
- 0: Core evidence files are absent.
## Dimension 2: Hash reproducibility
- 5: current_hash independently reproduces from current.normalized.txt exactly.
- 3: Hash reproduces after a documented newline or encoding clarification.
- 1: Hash procedure is unclear or unstable.
- 0: Hash cannot be reproduced.
## Dimension 3: Status correctness
- 5: evidence_record_status correctly maps to run status and file availability.
- 3: Status is correct after one documented field fix.
- 1: Status is questionable given missing files.
- 0: Status is wrong or marked complete when pending.
## Dimension 4: Chain of custody
- 5: Timestamps, run_ids, source_ids, storage paths, and agent identifiers are complete.
- 3: One custody field needs completion.
- 1: Custody trail has several gaps.
- 0: Record cannot be audited later.
## Dimension 5: Brief eligibility
- 5: Evidence Trail would return PASS and allow Risk + Brief Pipeline to proceed.
- 3: Brief eligibility depends on one small fix.
- 1: Brief would require substantial evidence repair.
- 0: Evidence Trail must BLOCK.
## Automatic Fail Conditions
- raw.html missing.
- current.normalized.txt missing.
- Hash cannot be reproduced.
- diff.txt missing for CHANGED.
- evidence_record_status is pending.
- official_url missing.
## Pass Example
SAMPLE / FAKE ER-001 has raw.html, current.normalized.txt, previous.normalized.txt, diff.txt, metadata.json, evidence_record.json, reproducible hash, and complete status.
## Fail Example
ER-002 is marked complete but raw.html is absent and current_hash does not match normalized text.
## Human Review Trigger
Human review is required when a record supports a High-risk brief, has disputed source identity, or requires an exception to normal storage rules.
## Reviewer Checklist
- All files present.
- Hash reproduced.
- Status mapped correctly.
- Timestamps and run_id present.
- Agent identifiers present.
- Brief eligibility clear.
- Missing items listed when blocked.

## Reviewer Notes for Evidence Record Rubric

- Read the artifact once for structure before scoring dimensions.
- Read it a second time for safety, evidence, and missing-input handling.
- Score each dimension independently before deciding pass or fail.
- Do not average away an automatic fail condition.
- Record the lowest-scoring dimension in the review note.
- Record the exact sentence, field, or section that caused any 1 or 0 score.
- If the artifact is SAMPLE / FAKE, confirm the label is visible near the top.
- If the artifact is customer-facing, confirm the relevant human review trigger was considered.
- If evidence is required, cite the evidence path or state that evidence is missing.
- If a fix is required, write the fix as an action the producing agent can complete.
- Do not rewrite the artifact inside the rubric; score it and list required fixes.
- If the same issue appears twice, record it once and name both locations.
- If the reviewer cannot tell which agent owns the fix, return the artifact to Chief of Staff routing.
- A pass example is not a template for production content; it is a scoring illustration.
- A fail example is not exhaustive; any equivalent safety, evidence, or structure failure can block.
- Keep the review concise enough that the producing agent can act on it immediately.
- The final decision must match the automatic fail conditions even when most dimensions score well.
- When in doubt about legal-safe wording, route to Legal Language Agent before QA approval.
- When in doubt about evidence completeness, route to Evidence Trail Agent before risk review.
- When in doubt about customer impact, route to the founder through Workflow 09.
- Preserve the original artifact path in the review so the fix can be traced.
- Add the review date, reviewer role, and next handoff when the workflow requires it.
- Never mark an artifact as passing because it sounds polished.
- Never mark a score as 5 when the required field is implied but absent.
- Use score 3 only when the fix is small, specific, and does not change the artifact's substance.
- Use score 1 when the artifact needs material rework but the direction is still recoverable.
- Use score 0 when the dimension is missing, unsafe, invented, or blocks the workflow.
- Return NO-SHIP or BLOCK language when the artifact cannot move forward safely.
- Return PASS or SHIP only when the next user can rely on the artifact's stated boundaries.
