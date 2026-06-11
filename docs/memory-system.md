# Memory System

## Purpose

The memory system stores durable operating facts for a solo founder running StatuteProof.
Memory is not a database, not a scratchpad, and not a place for secrets.
It helps future agent runs understand approved plans, decisions, open questions, evidence audits, and ICP learning.
Every memory entry must be specific enough to support later review.

## Memory Files

### memory/weekly-plans.md

Stores approved weekly outcomes, done-states, daily blocks, do-not-do lists, blockers, and Friday review notes.
Write when a Monday plan is approved or materially revised.
Update when an outcome is completed, blocked, or removed by founder decision.
Do not write raw brainstorms that were rejected.

### memory/decisions.md

Stores founder decisions, scope decisions, review-gate outcomes, pilot-offer decisions, and code-change approvals.
Write when a decision changes what the system will do next.
Update when a decision is superseded and link to the new entry.
Do not store private credentials or unsupported legal conclusions.

### memory/open-questions.md

Stores unresolved source verification questions, ICP uncertainties, workflow gaps, and product assumptions.
Write when a question blocks work or needs scheduled review.
Update when the answer is found, rejected, or no longer relevant.
Do not use it for vague ideas with no owner.

### memory/evidence-audit-log.md

Stores evidence_record_id, run_id, source_id, audit result, missing items, hash result, and next handoff.
Write whenever Evidence Trail Agent passes or blocks a record.
Update after required fixes are completed.
Do not store raw source content here; use evidence paths.

### memory/icp-leads.md

Stores lead records, ICP tier, public trigger URL, contact title, outreach status, replies, objections, and call outcomes.
Write when a lead is researched or contacted.
Update when a reply, objection, or discovery-call note appears.
Do not invent contact details or store non-public personal data.

## Format Requirements

Every durable entry should include date, agent, decision or fact, evidence reference, review date, and update or deletion rule.
Date uses YYYY-MM-DD.
Agent names use the active roster name.
Evidence reference may be a source spec, evidence_record_id, URL marked `VERIFY BEFORE PRODUCTION`, or memory cross-reference.
Review date is required when the entry may expire or depend on future source verification.
Deletion or update rule states when the entry should be replaced, archived, or removed.

## Memory vs Checklist vs Workflow

Use memory when the fact should persist across sessions.
Use a checklist when an artifact must pass a gate before moving forward.
Use a workflow when several agents must complete a sequence.
Do not use memory to replace a checklist.
Do not use a checklist to record a founder decision.
Do not use a workflow as a place to store raw evidence.

## What Never Goes in Memory

Secrets never go in memory.
API keys, tokens, cookies, passwords, private SSH keys, and credentials never go in memory.
Unverified legal claims never go in memory as facts.
Private customer information should not be stored unless necessary and approved.
Raw regulator snapshots stay in evidence storage, not memory files.
SAMPLE / FAKE artifacts must be labeled as such if referenced.

## Specific Memory Anti-Patterns

- Writing `talked to prospect` without company, date, source, and next action.
- Recording a source URL as verified when it is still a candidate.
- Storing a long brief in decisions.md instead of linking the artifact.
- Keeping stale open questions with no owner or review date.
- Using memory to justify work that was never founder-approved.
- Recording contact details that were guessed or inferred.
- Mixing weekly plan outcomes with unrelated project ideas.
