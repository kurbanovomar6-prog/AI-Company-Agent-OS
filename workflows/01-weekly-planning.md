# Workflow 01 — Weekly Planning

## Purpose

Create a strict weekly plan with exactly 3 StatuteProof outcomes, each with a done-state and review gate.
This workflow is operated by the founder through the named agents.
It is not an automation runtime and does not create new active agents.
Every output must preserve StatuteProof as official-source monitoring with evidence-backed compliance briefs.
SAMPLE / FAKE data must remain clearly labeled when used.

## When To Use

Use on Monday morning, after a Friday review, or when the founder needs to convert a brain dump into a focused week.
Use this only when the required inputs are available or the first step is to identify missing inputs.
Do not use it for unrelated projects during StatuteProof execution blocks.

## Required Inputs

- Founder brain dump with all candidate tasks
- Prior memory/weekly-plans.md entry
- Current blockers from memory/open-questions.md
- StatuteProof MVP milestone for the week
- Any customer or source verification deadlines

## Agents Involved

- 01 Chief of Staff Agent
- 02 Product Manager Agent
- Founder approval

## Step-by-Step Procedure

1. Chief of Staff receives the founder brain dump as raw input.
2. Chief of Staff separates StatuteProof tasks from unrelated projects.
3. Chief of Staff extracts candidate outcomes, not tiny actions.
4. Chief of Staff applies an opportunity-cost filter against StatuteProof first revenue and evidence proof.
5. Chief of Staff removes any candidate that does not support monitoring, evidence, briefs, ICP learning, outreach, or validation.
6. Chief of Staff selects exactly 3 outcomes.
7. Each outcome receives a concrete done-state that can be checked Friday.
8. Chief of Staff creates a do-not-do list with at least 3 items and a reason for each.
9. Chief of Staff assigns daily blocks with max 3 actions per day.
10. Chief of Staff assigns max 1 deep work block per day.
11. Chief of Staff identifies blockers and names an owner for each blocker.
12. Product Manager checks whether each outcome stays inside MVP scope.
13. Product Manager adds acceptance criteria where an outcome is vague.
14. Chief of Staff updates memory/weekly-plans.md with the draft plan.
15. Founder reviews the plan and returns PASS or REJECT.
16. If rejected, Chief of Staff revises only the failed outcomes and resubmits.

## Handoff Format

```markdown
From agent: 01 Chief of Staff Agent
To agent: founder
Pipeline: Planning
Artifact name: SAMPLE / FAKE weekly plan 2026-06-15
Current status: NEEDS APPROVAL
Outcome count: 3
Do-not-do count: 4
Blockers: official source URL verification owned by founder
Required next action: Founder decision PASS or REJECT
```

## Stop Conditions

- No StatuteProof outcome appears in the top 3.
- Any outcome has no done-state.
- The do-not-do list is empty.
- More than 3 outcomes are selected.
- A side project appears in a daily execution block.

## Output Format

Weekly plan with Outcome 1-3, done-states, daily blocks, blockers, do-not-do list, and founder decision field.

## Example Run using SAMPLE / FAKE Data

SAMPLE / FAKE brain dump includes: verify VARA page, build dashboard, write landing copy, research 20 leads, update LinkedIn, test evidence hash, start V4, learn n8n. Output keeps verify VARA page, test evidence hash, and research 20 leads. It parks dashboard, LinkedIn, V4, and n8n with reasons.

## Memory Updates

Update memory/weekly-plans.md with approved outcomes, daily blocks, blockers, and founder PASS/REJECT. Update memory/open-questions.md for unresolved source verification questions.

## Validation Checklist

- Exactly 3 outcomes are present.
- Each outcome has a done-state.
- Do-not-do list has at least 3 reasoned items.
- Daily blocks contain no more than 3 actions.
- At least one outcome supports customer or revenue learning.
- Every blocker has an owner.
- Founder decision field is present.

## Founder Review Notes

- Confirm the workflow output can be inspected without opening unrelated files.
- Confirm any SAMPLE / FAKE artifact is labeled before it is shown outside internal QA.
- Confirm the next agent has one clear action, not several possible interpretations.
- Confirm the artifact has either a PASS path or a named blocker.
- Confirm no deferred idea moved into active scope during this workflow.
- Confirm any required human decision is recorded before downstream work resumes.
