# Product Requirements Template

## Purpose
Provide a copy-paste-ready prompt for product requirements template in the Agent OS.

## When To Use
Use when the current workflow requires this exact artifact and the relevant agent owns the decision.

## Required Inputs
Project:
Objective:
Audience:
Evidence available:
Constraints:
Deadline:
Output needed:
Review gate:

## Exact Prompt
```text
Act as [specific active agent].
Project: [StatuteProof or future project]
Objective: [single concrete objective]
Audience: [internal/customer/prospect]
Evidence available: [source URLs, records, files, customer signals, code diff]
Constraints: [time, legal, technical, channel]
Deadline: [date]
Output needed: [artifact]
Review gate: [Legal Language / QA / Evidence / Human Review]

Use the agent's standard output format. Separate facts from assumptions. Do not invent evidence. End with owner, deadline, review criteria, and handoff target.
```

## Output Format
- Objective
- Inputs reviewed
- Structured deliverable
- Missing evidence
- Risks
- Owner/deadline
- Review criteria
- Handoff target

## Good Example - SAMPLE / FAKE
Project: StatuteProof. Objective: create a SAMPLE / FAKE evidence-backed brief format. Evidence available: sample evidence record. Review gate: Legal Language + QA.

## Bad Example - SAMPLE / FAKE
"Write something about compliance updates." This is too vague, has no evidence, no audience, no output format, and no review gate.

## Quality Checks
- [ ] Uses one active agent.
- [ ] Inputs are specific.
- [ ] Evidence is named or missing.
- [ ] Review gate is named.
- [ ] SAMPLE / FAKE data is labeled.

## Handoff Target
Route to the next agent named by `AGENT_ROUTER.md`.
