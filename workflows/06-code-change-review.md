# Workflow 06 — Code Change Review

## Purpose

Make scoped code and validator changes without adding frameworks, secrets, or schema-breaking behavior.
This workflow is operated by the founder through the named agents.
It is not an automation runtime and does not create new active agents.
Every output must preserve StatuteProof as official-source monitoring with evidence-backed compliance briefs.
SAMPLE / FAKE data must remain clearly labeled when used.

## When To Use

Use when code, scripts, validators, schemas, or repository structure need a controlled change.
Use this only when the required inputs are available or the first step is to identify missing inputs.
Do not use it for unrelated projects during StatuteProof execution blocks.

## Required Inputs

- User story
- Acceptance criteria
- Must-not-change list
- Target file paths
- Rollback note
- Validation commands

## Agents Involved

- 02 Product Manager Agent
- 03 Code Architect / Dev Agent
- 04 QA / Critic Agent
- 01 Chief of Staff Agent

## Step-by-Step Procedure

1. Product Manager writes a scoped user story.
2. Product Manager states what changes.
3. Product Manager states what must not change.
4. Product Manager defines acceptance criteria and done-state.
5. Code Architect reads exact target files before editing.
6. Code Architect creates an implementation plan with file paths.
7. Code Architect confirms no new framework or dependency is needed.
8. Code Architect adds a rollback note.
9. Code Architect implements the narrow change.
10. Code Architect runs python3 tools/validate_agent_os.py.
11. Code Architect runs python3 tools/scan_for_secrets.py.
12. Code Architect runs python3 tools/scan_for_forbidden_claims.py.
13. QA / Critic reviews silent failures, schema compatibility, secret handling, and evidence immutability.
14. QA / Critic returns SHIP or NO-SHIP with reason.
15. Chief of Staff records the approved decision in memory/decisions.md.
16. Commit message uses type(scope): description when committing is appropriate.

## Handoff Format

```markdown
From agent: 03 Code Architect / Dev Agent
To agent: 04 QA / Critic Agent
Artifact: SAMPLE / FAKE validator change
Files changed: tools/scan_for_placeholder_content.py
Validation run: validate_agent_os, secrets scan, forbidden scan
Rollback note: restore previous scanner from backup
Required next action: QA silent-failure review
```

## Stop Conditions

- New framework added.
- Secret appears in code.
- Schema-breaking change lacks QA review.
- Validation script fails.
- Rollback note missing.
- Evidence records would be mutated.

## Output Format

Change package with user story, file paths, diff summary, validation outputs, QA decision, rollback note, and memory decision.

## Example Run using SAMPLE / FAKE Data

SAMPLE / FAKE request raises placeholder threshold. Product Manager scopes only scanner and validator. Code Architect edits tools. QA checks that redirect file exception is intentional. Chief of Staff records SHIP decision.

## Memory Updates

Update memory/decisions.md with code change decision, validation status, changed files, rollback note, and QA decision.

## Validation Checklist

- User story is scoped.
- Must-not-change list exists.
- No new dependency.
- Validation commands run.
- Secrets scan passes.
- QA decision present.
- Rollback note present.

## Founder Review Notes

- Confirm the workflow output can be inspected without opening unrelated files.
- Confirm any SAMPLE / FAKE artifact is labeled before it is shown outside internal QA.
- Confirm the next agent has one clear action, not several possible interpretations.
- Confirm the artifact has either a PASS path or a named blocker.
- Confirm no deferred idea moved into active scope during this workflow.
- Confirm any required human decision is recorded before downstream work resumes.
