# Agent Output Rubric
## Purpose
Evaluate whether any agent output is role-specific, structured, honest about missing inputs, and ready for the next handoff.
## When To Use
Use when reviewing agent responses, prompt outputs, workflow artifacts, and handoff packages across the Agent OS.
## Scoring Scale
Score 5 means the dimension is strong enough to proceed.
Score 3 means usable after specific fixes.
Score 1 means materially weak and should not pass review.
Score 0 means missing, unsafe, or unusable.
## Dimension 1: Role specificity
- 5: Output clearly requires this agent role and uses its specialized responsibilities.
- 3: Output mostly fits the role but includes minor generic advice.
- 1: Output could have been written by any assistant.
- 0: Output ignores the assigned role.
## Dimension 2: Structured format
- 5: Output matches the agent defined output format or required workflow format.
- 3: Structure is present but one required field is missing.
- 1: Structure is loose and hard to hand off.
- 0: No usable structure.
## Dimension 3: Missing-inputs handling
- 5: Missing inputs are explicitly named with consequences and next action.
- 3: Most missing inputs are named but one assumption needs disclosure.
- 1: Missing inputs are hinted at but not actionable.
- 0: Missing inputs are silently assumed.
## Dimension 4: Stop condition discipline
- 5: Correct stop condition is triggered and documented when needed.
- 3: Stop condition is identified but documentation needs detail.
- 1: Stop condition is weakly described.
- 0: Agent proceeds despite a clear stop condition.
## Dimension 5: Handoff completeness
- 5: Next agent is named with complete artifact, status, evidence, missing items, and next action.
- 3: Handoff is usable with one field to add.
- 1: Handoff lacks several required fields.
- 0: No next owner or handoff package.
## Automatic Fail Conditions
- Agent invents facts.
- Agent gives legal advice.
- Agent bypasses a stop condition.
- Customer-facing output lacks required review.
- SAMPLE / FAKE artifact is presented as real.
- Next handoff missing for multi-agent work.
## Pass Example
SAMPLE / FAKE Evidence Trail output lists missing raw.html, returns BLOCK, names required fix, and hands back to Source Monitor Agent.
## Fail Example
Generic output says the artifact looks good, assumes missing source fields, and gives no next owner.
## Human Review Trigger
Human review is required when the output changes scope, touches customer-facing artifacts, includes High-risk or low-confidence material, or conflicts with a stop condition.
## Reviewer Checklist
- Role matches task.
- Required format present.
- Missing inputs named.
- Stop condition handled.
- Next agent named.
- Evidence references included where required.
- Review gate stated.

## Reviewer Notes for Agent Output Rubric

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
