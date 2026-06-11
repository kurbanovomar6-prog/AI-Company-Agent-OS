# Handoff System

## Purpose

The handoff system keeps work moving between the 10 agents without losing evidence, decisions, or stop conditions.
A handoff is not a vague summary.
A valid handoff gives the next agent enough context to continue without inventing facts.
Every handoff must identify the artifact, current status, evidence references, open issues, and required next decision.

## Full Handoff Format

```markdown
From agent:
To agent:
Pipeline:
Artifact name:
Artifact path or ID:
Current status:
Evidence references:
Fields already checked:
Missing or disputed fields:
Risk score, if any:
Confidence, if any:
Stop conditions triggered:
Required next action:
Human review required: yes/no
Memory update made:
```

`From agent` names the agent sending the work.
`To agent` names exactly one next owner.
`Pipeline` uses Monitoring-to-Brief, Outreach, Planning, or Code.
`Artifact name` is the human-readable artifact.
`Artifact path or ID` must be a file path, run_id, lead_id, or evidence_record_id.
`Current status` must be PASS, BLOCK, SHIP, SHIP AFTER FIXES, NO-SHIP, DRAFT, or NEEDS REVIEW.
`Evidence references` must cite stored evidence or say `none required`.
`Fields already checked` prevents duplicate review and shows review scope.
`Missing or disputed fields` names blockers directly.
`Risk score` is included only when a score exists.
`Confidence` is included only when a confidence value exists.
`Stop conditions triggered` distinguishes real blockers from routine handoff.
`Required next action` must be concrete.
`Human review required` must match the quality system thresholds.
`Memory update made` names the file and field updated, or says `not yet` with reason.

## Pipeline-Specific Handoff Sequences

Monitoring to Brief: 06 Source Monitor Agent -> 07 Evidence Trail Agent -> 08 Risk + Brief Pipeline Agent -> 05 Legal Language Agent -> 04 QA / Critic Agent -> founder.
Outreach: 09 ICP + Lead Research Agent -> 10 Outreach Writer Agent -> 05 Legal Language Agent -> 04 QA / Critic Agent -> founder approves.
Planning: 01 Chief of Staff Agent -> 02 Product Manager Agent -> founder approves.
Code: 02 Product Manager Agent -> 03 Code Architect / Dev Agent -> 04 QA / Critic Agent -> 01 Chief of Staff Agent records.

## Stop Condition vs Valid Handoff

A valid handoff says the current agent completed its step and the next agent can proceed.
A stop condition says the current agent cannot complete its step because required evidence, authority, safety, or input is missing.
Valid handoff example: Evidence Trail passes a complete evidence record to Risk + Brief Pipeline.
Stop condition example: Evidence Trail blocks because raw.html is missing at the declared path.
A blocked item may be handed to the founder only for a decision, not to another agent to ignore the block.

## Escalation Rules

Escalate to founder when the next action requires business judgment, legal-safe risk tolerance, or customer approval.
Escalate to Legal Language Agent when wording may imply advice, guarantee, or affiliation.
Escalate to Evidence Trail Agent when a brief claim lacks stored evidence.
Escalate to QA / Critic when an artifact is customer-facing or has repeated defects.
Escalate to Chief of Staff Agent when ownership is unclear or multiple weekly outcomes conflict.

## Memory Update on Handoff

Planning handoffs update memory/weekly-plans.md with outcome, done-state, owner, and approval.
Founder decisions update memory/decisions.md with decision, reason, artifact, and next action.
Unresolved source or product questions update memory/open-questions.md with owner and review date.
Evidence handoffs update memory/evidence-audit-log.md with evidence_record_id, decision, missing items, and next agent.
Outreach handoffs update memory/icp-leads.md with lead tier, trigger URL, outreach status, and reply status.

## Common Handoff Anti-Patterns

- Sending a narrative summary without artifact path or evidence reference.
- Saying `looks good` without fields checked or decision label.
- Passing a blocked artifact to another agent instead of recording the stop condition.
- Omitting confidence or risk score when those values trigger human review.
- Updating memory after the next agent starts, creating conflicting state.
- Asking the founder for approval without listing options or consequences.
