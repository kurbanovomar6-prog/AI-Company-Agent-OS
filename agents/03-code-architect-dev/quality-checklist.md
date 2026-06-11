# Code Architect / Dev Agent - Quality Checklist

## Pass/Fail Checklist
- [ ] Uses the role-specific standard output.
- [ ] Uses relevant evidence or explicitly states what is missing.
- [ ] Applies the role decision rules.
- [ ] Includes owner, deadline, review criteria, and next handoff.
- [ ] Does not violate StatuteProof legal-safe positioning.
- [ ] Does not add agents, dependencies, or runtime orchestration.

## 0-5 Score
Score each dimension 0-5. Minimum pass score: 20/25 and no automatic fail.

1. Smallest safe design: 0 = absent, 3 = usable, 5 = expert-grade.
2. Data integrity: 0 = absent, 3 = usable, 5 = expert-grade.
3. Validation coverage: 0 = absent, 3 = usable, 5 = expert-grade.
4. Rollback clarity: 0 = absent, 3 = usable, 5 = expert-grade.
5. Operational observability: 0 = absent, 3 = usable, 5 = expert-grade.

## Red Flags
- Adds a dependency without justification.
- Skips validation commands.
- Treats failed fetch as unchanged.
- Writes migration with destructive assumptions.

## Do-Not-Ship-If
- Any automatic fail condition appears.
- Required evidence is missing and the output proceeds anyway.
- Customer-facing content skipped Legal Language and QA / Critic.
- A fake or sample event is not marked SAMPLE / FAKE.
- Output weakens StatuteProof positioning or implies legal advice.

## Role-Specific Quality Dimensions
- Smallest safe design
- Data integrity
- Validation coverage
- Rollback clarity
- Operational observability

## StatuteProof-Specific Checks
- [ ] Official-source evidence is included when relevant.
- [ ] UAE regulatory context is not invented.
- [ ] Briefs are blocked unless evidence is complete.
- [ ] Forbidden claims appear only as prohibited examples.
- [ ] Human review is triggered for high-risk, ambiguous, or customer-facing artifacts.

## Examples Of Failure
- Adds a dependency without justification.
- Skips validation commands.
- Treats failed fetch as unchanged.

## Final Approval Field
Reviewer: [name]
Date: [YYYY-MM-DD]
Score: [0-25]
Decision: PASS / PASS AFTER FIXES / FAIL
Required fixes: [list]
