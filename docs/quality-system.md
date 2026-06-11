# Quality System

## Purpose

The quality system prevents StatuteProof artifacts from moving forward with missing evidence, unsafe claims, unclear ownership, or weak review history.
It applies to documents, source specs, evidence records, briefs, outreach, website copy, code changes, and weekly plans.
Quality is not a single final read-through; it is a chain of gates matched to artifact risk.
The founder remains the final approval point for High-risk, customer-facing, ambiguous, or scope-changing work.

## Four Review Types

### Self-Check

The producing agent checks its own output before handoff.
Self-check confirms required fields, scope, input assumptions, and obvious safety issues.
Self-check is mandatory for every artifact.
Self-check never replaces agent review or human review.

### Agent Review

A different specialist agent reviews the artifact against its role.
Legal Language Agent reviews disclaimers and legal-safe boundaries.
Evidence Trail Agent reviews evidence completeness.
QA / Critic Agent reviews final quality, silent failure risk, and ship decision.
Agent review is required before any customer-facing artifact moves to founder approval.

### Human Review

Founder review is required when judgment, risk tolerance, customer promise, or legal-safe boundary matters.
Human review is mandatory when risk score is 70 or higher.
Human review is mandatory when confidence is below 0.70.
Human review is mandatory when an artifact is High-risk, ambiguous, enforcement-related, or customer-facing.
Human review records the decision in memory/decisions.md.

### Final Approval

Final approval is the explicit PASS, SHIP, or founder-approved decision that allows the artifact to be used.
Final approval must name the reviewer, date, artifact, decision, and any conditions.
Final approval cannot be assumed from silence.
Final approval must happen after required fixes are complete.

## Review Type by Artifact

| Artifact | Required review |
| --- | --- |
| Source spec | Source Monitor self-check, Evidence Trail review, founder approval before production. |
| Evidence record | Evidence Trail audit, QA review if used in a brief. |
| Risk brief | Risk + Brief self-check, Legal Language review, QA review, founder review if risk >= 70 or confidence < 0.70. |
| Outreach message | Outreach Writer self-check, Legal Language review, QA review, founder batch approval. |
| Landing page copy | Product Manager review, Legal Language review, QA review, founder approval. |
| Code change | Code Architect self-check, validation scripts, QA review, Chief of Staff decision log. |
| Weekly plan | Chief of Staff draft, founder approval. |
| ICP lead record | ICP + Lead Research self-check, founder review before important outreach. |

## Numeric Thresholds

Risk score >= 70 requires human review.
Confidence < 0.70 requires human review.
Confidence < 0.50 blocks customer-facing briefs unless the output is rewritten as an internal question list.
Evidence record status must be complete before any brief is drafted.
A failed fetch must never be treated as UNCHANGED.
A source quality drop must stop downstream brief creation until reviewed.

## NO-SHIP Fix Cycle

When QA / Critic returns NO-SHIP, work stops.
The producing agent records each reason as a required fix.
The owner fixes only the specific defects, not the entire artifact unless necessary.
The artifact returns to the same reviewing agent.
If the second review still returns NO-SHIP, founder review is required before more work continues.
A NO-SHIP item cannot be bypassed by sending the artifact to a different agent.

## Quality Failure Log Format

```markdown
Date:
Artifact:
Owner agent:
Reviewing agent:
Decision: NO-SHIP / BLOCK / PASS AFTER FIXES
Failure type:
Evidence reference:
Required fix:
Founder review required: yes/no
Resolution date:
```

## Agent-to-Review-Gate Mapping

| Agent | Gate owned |
| --- | --- |
| 01 Chief of Staff Agent | Weekly plan approval, blocker routing, decision logging. |
| 02 Product Manager Agent | MVP scope, acceptance criteria, pilot offer fit. |
| 03 Code Architect / Dev Agent | Code plan, validation commands, rollback note. |
| 04 QA / Critic Agent | SHIP, SHIP AFTER FIXES, NO-SHIP, silent failure detection. |
| 05 Legal Language Agent | Disclaimer, legal-safe wording, forbidden-claim review. |
| 06 Source Monitor Agent | Source spec, fetch status, normalization status. |
| 07 Evidence Trail Agent | Evidence completeness, hash reproducibility, chain of custody. |
| 08 Risk + Brief Pipeline Agent | Risk scoring and evidence-linked brief draft. |
| 09 ICP + Lead Research Agent | Public-source lead quality and buying-trigger evidence. |
| 10 Outreach Writer Agent | Channel fit, one CTA, sourced personalization. |

## Common Quality Mistakes

- Drafting a brief while evidence_record_status is pending.
- Treating a source fetch failure as if the page was unchanged.
- Guessing affected entities from general knowledge instead of source text.
- Sending outreach with more than one call to action.
- Publishing website copy with a monitoring claim but no visible disclaimer.
- Updating memory with private credentials or unsupported legal conclusions.
- Adding scope because a tool is interesting rather than because a customer signal requires it.
- Marking SAMPLE / FAKE output as if it were production evidence.
