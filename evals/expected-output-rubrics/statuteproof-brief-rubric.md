# StatuteProof Brief Rubric
## Purpose
Evaluate whether a StatuteProof brief can be trusted as an evidence-linked monitoring artifact and reviewed safely by a compliance professional.
## When To Use
Use for SAMPLE / FAKE briefs, pilot briefs, customer-facing briefs, and internal brief drafts before Legal Language and QA final decisions.
## Scoring Scale
Score 5 means the dimension is strong enough to proceed.
Score 3 means usable after specific fixes.
Score 1 means materially weak and should not pass review.
Score 0 means missing, unsafe, or unusable.
## Dimension 1: Evidence linkage
- 5: Every substantive claim points to a specific stored evidence line, path, diff excerpt, or evidence_record field.
- 3: Most claims are linked, but one minor claim needs a clearer evidence reference.
- 1: Several claims rely on broad summary without enough stored-evidence references.
- 0: Claims are not traceable to stored evidence.
## Dimension 2: Risk explanation
- 5: Risk score is supported by named components from the scoring table and tied to quoted diff or source facts.
- 3: Risk score has components but one component needs clearer explanation.
- 1: Risk number appears with weak component support.
- 0: Risk score is missing or unsupported.
## Dimension 3: Affected entity precision
- 5: Affected entities are copied from source text or explicitly marked unclear.
- 3: Entities are mostly source-based but one label needs narrowing.
- 1: Entities are inferred from general knowledge without enough caveat.
- 0: Entities are guessed or invented.
## Dimension 4: Ambiguity handling
- 5: Unclear scope, dates, entities, and obligations are flagged as ambiguity notes.
- 3: Ambiguity is mostly flagged, with one missing note.
- 1: Ambiguity is acknowledged vaguely.
- 0: The brief guesses through ambiguity.
## Dimension 5: Disclaimer completeness
- 5: All 7 required disclaimer elements are present and correct.
- 3: Disclaimer is present but one element needs tightening.
- 1: Disclaimer is partial and misses several required boundaries.
- 0: Disclaimer is missing.
## Automatic Fail Conditions
- evidence_record_status is not complete.
- Brief gives legal advice or a compliance conclusion.
- Risk score >= 70 lacks human review flag.
- Confidence < 0.70 lacks human review flag.
- SAMPLE / FAKE example is not labeled.
- Disclaimer missing.
## Pass Example
SAMPLE / FAKE brief cites diff.txt lines 4-12, names a 72 risk score with components, marks affected entities as unclear, includes confidence 0.65, and routes to founder review.
## Fail Example
Brief says a rule applies to all VASPs without source text support, gives score 80 without components, and omits the disclaimer.
## Human Review Trigger
Human review is required for risk >= 70, confidence < 0.70, enforcement or penalty language, ambiguous affected entities, or any customer-facing brief.
## Reviewer Checklist
- Evidence paths checked.
- Risk components checked.
- Affected entities checked against source text.
- Ambiguity notes present.
- Disclaimer has 7 elements.
- Human review flag correct.
- SAMPLE / FAKE label present when applicable.

## Reviewer Notes for Statuteproof Brief Rubric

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
