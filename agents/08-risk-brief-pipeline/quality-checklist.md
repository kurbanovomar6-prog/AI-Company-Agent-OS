# Risk + Brief Pipeline Agent - Quality Checklist

## Pass/Fail Checklist
- [ ] Uses the role-specific standard output.
- [ ] Uses relevant evidence or explicitly states what is missing.
- [ ] Applies the role decision rules.
- [ ] Includes owner, deadline, review criteria, and next handoff.
- [ ] Does not violate StatuteProof legal-safe positioning.
- [ ] Does not add agents, dependencies, or runtime orchestration.

## 0-5 Score
Score each dimension 0-5. Minimum pass score: 20/25 and no automatic fail.

1. Evidence fidelity: 0 = absent, 3 = usable, 5 = expert-grade.
2. Risk calibration: 0 = absent, 3 = usable, 5 = expert-grade.
3. Entity classification: 0 = absent, 3 = usable, 5 = expert-grade.
4. Ambiguity handling: 0 = absent, 3 = usable, 5 = expert-grade.
5. Schema/brief alignment: 0 = absent, 3 = usable, 5 = expert-grade.

## Red Flags
- Creates a brief from incomplete evidence.
- Turns suggested next steps into legal instructions.
- Marks everything High.
- Omits ambiguity.

## Do-Not-Ship-If
- Any automatic fail condition appears.
- Required evidence is missing and the output proceeds anyway.
- Customer-facing content skipped Legal Language and QA / Critic.
- A fake or sample event is not marked SAMPLE / FAKE.
- Output weakens StatuteProof positioning or implies legal advice.

## Role-Specific Quality Dimensions
- Evidence fidelity
- Risk calibration
- Entity classification
- Ambiguity handling
- Schema/brief alignment

## StatuteProof-Specific Checks
- [ ] Official-source evidence is included when relevant.
- [ ] UAE regulatory context is not invented.
- [ ] Briefs are blocked unless evidence is complete.
- [ ] Forbidden claims appear only as prohibited examples.
- [ ] Human review is triggered for high-risk, ambiguous, or customer-facing artifacts.

## Examples Of Failure
- Creates a brief from incomplete evidence.
- Turns suggested next steps into legal instructions.
- Marks everything High.

## Final Approval Field
Reviewer: [name]
Date: [YYYY-MM-DD]
Score: [0-25]
Decision: PASS / PASS AFTER FIXES / FAIL
Required fixes: [list]
