# Workflow 09 — Human Review Gate

## Purpose

Route stop conditions and high-judgment artifacts to founder review before an agent continues.
This workflow is operated by the founder through the named agents.
It is not an automation runtime and does not create new active agents.
Every output must preserve StatuteProof as official-source monitoring with evidence-backed compliance briefs.
SAMPLE / FAKE data must remain clearly labeled when used.

## When To Use

Use whenever an agent hits a stop condition, human threshold, or important customer-facing decision.
Use this only when the required inputs are available or the first step is to identify missing inputs.
Do not use it for unrelated projects during StatuteProof execution blocks.

## Required Inputs

- Artifact path or ID
- Agent that flagged the issue
- Stop condition or review trigger
- What was checked
- What is missing
- Decision options

## Agents Involved

- Any triggering agent
- 01 Chief of Staff Agent
- Founder
- Relevant specialist agent after decision

## Step-by-Step Procedure

1. Triggering agent records which stop condition occurred.
2. Triggering agent records what evidence, fields, or claims were checked.
3. Triggering agent records what is missing or ambiguous.
4. Triggering agent states what founder decision is required.
5. Chief of Staff packages the review request.
6. Founder receives exactly three options: approve, add evidence, or reject.
7. Founder reviews the artifact and missing items.
8. If approved, founder states conditions and next agent.
9. If add evidence, founder names the required evidence and owner.
10. If rejected, work stops and reason is recorded.
11. Chief of Staff records decision in memory/decisions.md.
12. If approved, triggering agent continues with decision attached to handoff.
13. If rejected, no downstream agent proceeds.
14. If evidence is requested, the item returns to the agent responsible for missing evidence.
15. Repeated unclear decisions are escalated to Friday review.

## Handoff Format

```markdown
From agent: 04 QA / Critic Agent
To agent: founder
Artifact: SAMPLE / FAKE brief ER-SAMPLE-001
Trigger: risk score 72 and confidence 0.65
Checked: evidence linkage, disclaimer, affected entities
Missing: founder approval for external demo
Options: approve internal demo, add evidence, reject external use
```

## Stop Conditions

- Founder decision missing.
- Agent proceeds before founder responds.
- Review request omits what was checked.
- Review request gives no decision options.
- Stop condition is hidden in a normal handoff.

## Output Format

Founder review packet with trigger, checked items, missing items, three options, decision, next action, and memory entry.

## Example Run using SAMPLE / FAKE Data

SAMPLE / FAKE QA flags High-risk low-confidence brief. Founder chooses add evidence before any external use. Chief of Staff logs the decision and routes back to Evidence Trail for additional source excerpt verification.

## Memory Updates

Update memory/decisions.md with date, agent that flagged, decision made, next action, and review date. Update other memory files only if the decision changes lead, evidence, or weekly plan status.

## Validation Checklist

- Trigger is named.
- Checked items are listed.
- Missing items are listed.
- Three decision options included.
- Founder decision recorded.
- Next action assigned.
- No agent continues before decision.

## Founder Review Notes

- Confirm the workflow output can be inspected without opening unrelated files.
- Confirm any SAMPLE / FAKE artifact is labeled before it is shown outside internal QA.
- Confirm the next agent has one clear action, not several possible interpretations.
- Confirm the artifact has either a PASS path or a named blocker.
- Confirm no deferred idea moved into active scope during this workflow.
- Confirm any required human decision is recorded before downstream work resumes.
