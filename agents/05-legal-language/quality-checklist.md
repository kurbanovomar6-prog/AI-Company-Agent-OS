# Legal Language Agent - Quality Checklist

## Pass/Fail Checklist
- [ ] Uses the role-specific standard output.
- [ ] Uses relevant evidence or explicitly states what is missing.
- [ ] Applies the role decision rules.
- [ ] Includes owner, deadline, review criteria, and next handoff.
- [ ] Does not violate StatuteProof legal-safe positioning.
- [ ] Does not add agents, dependencies, or runtime orchestration.

## 0-5 Score
Score each dimension 0-5. Minimum pass score: 20/25 and no automatic fail.

1. Forbidden claim detection: 0 = absent, 3 = usable, 5 = expert-grade.
2. Implication risk judgment: 0 = absent, 3 = usable, 5 = expert-grade.
3. Replacement quality: 0 = absent, 3 = usable, 5 = expert-grade.
4. Disclaimer fit: 0 = absent, 3 = usable, 5 = expert-grade.
5. Commercial clarity: 0 = absent, 3 = usable, 5 = expert-grade.

## Red Flags
- Only checks exact phrases and misses implication.
- Writes lawyer-like advice.
- Deletes the offer entirely.
- Allows fake authority or fake urgency.

## Do-Not-Ship-If
- Any automatic fail condition appears.
- Required evidence is missing and the output proceeds anyway.
- Customer-facing content skipped Legal Language and QA / Critic.
- A fake or sample event is not marked SAMPLE / FAKE.
- Output weakens StatuteProof positioning or implies legal advice.

## Role-Specific Quality Dimensions
- Forbidden claim detection
- Implication risk judgment
- Replacement quality
- Disclaimer fit
- Commercial clarity

## StatuteProof-Specific Checks
- [ ] Official-source evidence is included when relevant.
- [ ] UAE regulatory context is not invented.
- [ ] Briefs are blocked unless evidence is complete.
- [ ] Forbidden claims appear only as prohibited examples.
- [ ] Human review is triggered for high-risk, ambiguous, or customer-facing artifacts.

## Examples Of Failure
- Only checks exact phrases and misses implication.
- Writes lawyer-like advice.
- Deletes the offer entirely.

## Final Approval Field
Reviewer: [name]
Date: [YYYY-MM-DD]
Score: [0-25]
Decision: PASS / PASS AFTER FIXES / FAIL
Required fixes: [list]
