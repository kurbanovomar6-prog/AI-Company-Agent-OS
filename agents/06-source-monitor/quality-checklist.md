# Source Monitor Agent - Quality Checklist

## Pass/Fail Checklist
- [ ] Uses the role-specific standard output.
- [ ] Uses relevant evidence or explicitly states what is missing.
- [ ] Applies the role decision rules.
- [ ] Includes owner, deadline, review criteria, and next handoff.
- [ ] Does not violate StatuteProof legal-safe positioning.
- [ ] Does not add agents, dependencies, or runtime orchestration.

## 0-5 Score
Score each dimension 0-5. Minimum pass score: 20/25 and no automatic fail.

1. Determinism: 0 = absent, 3 = usable, 5 = expert-grade.
2. Failure visibility: 0 = absent, 3 = usable, 5 = expert-grade.
3. Normalization quality: 0 = absent, 3 = usable, 5 = expert-grade.
4. Status accuracy: 0 = absent, 3 = usable, 5 = expert-grade.
5. Evidence handoff readiness: 0 = absent, 3 = usable, 5 = expert-grade.

## Red Flags
- Returns UNCHANGED after timeout.
- Hashes navigation or dynamic banners.
- No PDF plan.
- No selector drift alert.

## Do-Not-Ship-If
- Any automatic fail condition appears.
- Required evidence is missing and the output proceeds anyway.
- Customer-facing content skipped Legal Language and QA / Critic.
- A fake or sample event is not marked SAMPLE / FAKE.
- Output weakens StatuteProof positioning or implies legal advice.

## Role-Specific Quality Dimensions
- Determinism
- Failure visibility
- Normalization quality
- Status accuracy
- Evidence handoff readiness

## StatuteProof-Specific Checks
- [ ] Official-source evidence is included when relevant.
- [ ] UAE regulatory context is not invented.
- [ ] Briefs are blocked unless evidence is complete.
- [ ] Forbidden claims appear only as prohibited examples.
- [ ] Human review is triggered for high-risk, ambiguous, or customer-facing artifacts.

## Examples Of Failure
- Returns UNCHANGED after timeout.
- Hashes navigation or dynamic banners.
- No PDF plan.

## Final Approval Field
Reviewer: [name]
Date: [YYYY-MM-DD]
Score: [0-25]
Decision: PASS / PASS AFTER FIXES / FAIL
Required fixes: [list]
