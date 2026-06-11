# Source Monitor Rubric
## Purpose
Evaluate a Source Monitor output for correct run status, clean normalization, failure handling, and handoff readiness.
## When To Use
Use after manual or scheduled source runs before Evidence Trail creates or approves an evidence record.
## Scoring Scale
Score 5 means the dimension is strong enough to proceed.
Score 3 means usable after specific fixes.
Score 1 means materially weak and should not pass review.
Score 0 means missing, unsafe, or unusable.
## Dimension 1: Status accuracy
- 5: Run status matches fetch result, hash comparison, quality facts, and source structure facts.
- 3: Status is likely correct but one supporting field needs clarification.
- 1: Status is plausible but not proven by the run facts.
- 0: Status conflicts with fetch, hash, or quality facts.
## Dimension 2: Normalization quality
- 5: Normalized text removes navigation, footer, scripts, cookie banners, and unrelated boilerplate while preserving monitored content.
- 3: Normalization is mostly clean with small removable boilerplate.
- 1: Normalization contains enough noise to weaken comparisons.
- 0: Normalization is unusable or empty.
## Dimension 3: Failure handling
- 5: FAILED is explicitly logged and never treated as UNCHANGED.
- 3: Failure is logged but alert detail needs one missing field.
- 1: Failure handling is vague and could be missed.
- 0: Failure is hidden or mislabeled as unchanged.
## Dimension 4: Evidence handoff readiness
- 5: All run log fields needed by Evidence Trail are complete.
- 3: One non-critical run log field needs completion.
- 1: Several handoff fields are incomplete.
- 0: Evidence Trail cannot act on the output.
## Dimension 5: Selector resilience
- 5: Content selector is named, tested, and drift-aware with quality-drop logic.
- 3: Selector is named but test notes need detail.
- 1: Selector exists but drift behavior is weak.
- 0: No selector or drift plan is documented.
## Automatic Fail Conditions
- FAILED mapped to UNCHANGED.
- raw snapshot path missing.
- current_hash missing for successful run.
- source_id missing.
- QUALITY_DROP ignored.
- official_url missing or unverified without marker.
## Pass Example
SAMPLE / FAKE run logs CHANGED, stores raw.html and normalized text, names selector main.content, records diff path, and alerts Evidence Trail.
## Fail Example
Run says UNCHANGED even though fetch timed out and no normalized text was produced.
## Human Review Trigger
Human review is required when source structure changes, selector reliability is uncertain, official source URL is unverified, or source failure affects a customer-facing output.
## Reviewer Checklist
- Run status matches facts.
- Normalization sample reviewed.
- FAILED handling explicit.
- Run log complete.
- Selector named and tested.
- Quality-drop threshold present.
- Handoff package ready.

## Reviewer Notes for Source Monitor Rubric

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
