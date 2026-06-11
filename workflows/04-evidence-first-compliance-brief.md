# Workflow 04 — Evidence-First Compliance Brief

## Purpose

Create a brief only after the evidence record is complete, auditable, and eligible for risk scoring.
This workflow is operated by the founder through the named agents.
It is not an automation runtime and does not create new active agents.
Every output must preserve StatuteProof as official-source monitoring with evidence-backed compliance briefs.
SAMPLE / FAKE data must remain clearly labeled when used.

## When To Use

Use when a monitored source run may become a StatuteProof brief or internal SAMPLE / FAKE brief.
Use this only when the required inputs are available or the first step is to identify missing inputs.
Do not use it for unrelated projects during StatuteProof execution blocks.

## Required Inputs

- evidence_record.json
- raw.html path
- current.normalized.txt path
- previous.normalized.txt path if CHANGED
- diff.txt path if CHANGED
- risk scoring guide
- target brief audience

## Agents Involved

- 07 Evidence Trail Agent
- 08 Risk + Brief Pipeline Agent
- 05 Legal Language Agent
- 04 QA / Critic Agent
- Founder when required

## Step-by-Step Procedure

1. Check evidence_record_status before drafting any brief.
2. If evidence_record_status is not complete, return BLOCK.
3. Evidence Trail verifies raw.html exists at declared path.
4. Evidence Trail verifies current.normalized.txt exists.
5. Evidence Trail verifies diff.txt exists when run_status is CHANGED.
6. Evidence Trail verifies previous.normalized.txt exists when needed for diff context.
7. Evidence Trail recomputes current_hash from normalized text.
8. Evidence Trail confirms storage path follows evidence/{regulator_slug}/{source_id}/{run_id}/.
9. Risk + Brief Pipeline scores component-by-component with references to diff text.
10. Risk + Brief Pipeline states confidence value and ambiguity notes.
11. Risk + Brief Pipeline drafts JSON matching schema and a human-readable markdown brief.
12. Legal Language reviews disclaimer completeness and all forbidden-claim risks.
13. Legal Language removes implied guarantees, advice language, or affiliation language.
14. QA / Critic checks evidence linkage, schema fit, affected entities, and safety.
15. QA / Critic returns SHIP, SHIP AFTER FIXES, or NO-SHIP.
16. Founder reviews if risk >= 70, confidence < 0.70, or output is customer-facing.

## Handoff Format

```markdown
From agent: 08 Risk + Brief Pipeline Agent
To agent: 05 Legal Language Agent
Artifact: SAMPLE / FAKE brief ER-SAMPLE-001
Risk score: 72
Confidence: 0.65
Evidence: diff.txt lines 5-17
Concern: affected entities may be ambiguous
Required next action: disclaimer and legal-safe review
```

## Stop Conditions

- Evidence missing.
- No disclaimer present.
- Invented obligation not present in source evidence.
- Confidence < 0.50 for customer-facing use.
- Risk >= 70 without founder review flag.
- Diff excerpt retyped from memory instead of stored path.

## Output Format

Brief package containing JSON draft, markdown draft, evidence references, risk component notes, disclaimer, review decisions, and founder review flag.

## Example Run using SAMPLE / FAKE Data

SAMPLE / FAKE CHANGED run shows a new reporting deadline in diff.txt. Evidence Trail passes the record. Risk + Brief scores 72 with confidence 0.65. Legal Language narrows wording. QA returns SHIP AFTER FIXES until a SAMPLE / FAKE label is added.

## Memory Updates

Update memory/evidence-audit-log.md with Evidence Trail decision. Update memory/decisions.md for founder approval on High-risk or low-confidence briefs.

## Validation Checklist

- evidence_record_status is complete.
- Hash reproduced from normalized text.
- Risk score has component rationale.
- Affected entities come from source text.
- All 7 disclaimer elements present.
- Legal Language decision attached.
- QA decision attached.
