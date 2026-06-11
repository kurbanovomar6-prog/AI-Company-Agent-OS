# Operating Model

## Purpose

This operating model explains how a solo founder uses the 10-agent system day-to-day and week-to-week.
It is specific to one founder, one priority project, and exactly 10 active agents.
The system is document-first: agents are operating roles, prompts, checklists, workflows, and review gates.
It is not a runtime swarm, not a broad automation framework, and not a reason to avoid founder decisions.
The goal is to move StatuteProof from documented concept to MVP proof without adding avoidable complexity.

## Daily Rhythm

### Morning

- Chief of Staff Agent checks the current weekly plan and identifies the one outcome that matters today.
- Source Monitor Agent status is reviewed for source alerts, failed runs, quality drops, or missing manual-cycle evidence.
- Founder chooses exactly 3 actions for the day and removes every action that does not support StatuteProof MVP.
- Evidence Trail Agent queue is checked for pending records that block brief drafting.
- QA / Critic Agent open NO-SHIP items are reviewed before new work starts.

### Midday

- Founder runs one deep work block only; the block must map to a weekly outcome.
- Product Manager Agent scope rules are applied before any new feature decision.
- Code Architect / Dev Agent is used only for scoped implementation or validation work, not speculative builds.
- Legal Language Agent reviews external wording before it leaves draft status.
- New ideas are captured as parked items, not inserted into the execution block.

### Evening

- Chief of Staff Agent records what moved, what stalled, and what requires founder review.
- Memory updates are made only when the information is durable and useful later.
- Blockers are assigned an owner and next action.
- Tomorrow's first action is written as a concrete verb plus artifact.
- Any High-risk, low-confidence, or customer-facing item is left in review status until approved.

## Weekly Rhythm

### Monday

- Run the `#weekly-founder-plan` skill.
- Produce exactly 3 outcomes with explicit done-states.
- Confirm each outcome supports StatuteProof MVP or first revenue learning.
- Create a do-not-do list with at least 3 items and reasons.
- Founder approves or rejects the plan before execution starts.

### Tuesday

- Execute one outcome, not all three at once.
- Run no more than one deep work block.
- Review any monitoring evidence before drafting briefs.
- Do not add a new source unless the source spec process is already complete.

### Wednesday

- Continue the highest-blocked weekly outcome first.
- Use the relevant checklist before moving an artifact to review.
- Escalate missing evidence instead of writing around it.
- Keep customer-facing work behind Legal Language and QA gates.

### Thursday

- Finish artifacts that can be reviewed on Friday.
- Avoid starting large new work unless it unblocks Friday review.
- Make handoffs explicit: source artifact, current status, missing items, next agent.
- Park new feature ideas in memory/open-questions.md only if they need later review.

### Friday

- QA / Critic Agent reviews the week's deliverables.
- Chief of Staff Agent updates memory/weekly-plans.md and memory/decisions.md.
- Founder runs a do-not-do audit and removes drift from next week's candidate work.
- Product Manager Agent prepares next-week constraints, not a broad roadmap.
- No V4 planning occurs unless V3.1 validation passed and Week 4 review requires it.

## Default Priority Stack

1. Evidence integrity: source specs, raw snapshots, normalized text, hashes, diffs, and evidence records.
2. Legal-safe customer-facing language: disclaimers, forbidden-claim checks, and human review gates.
3. Manual monitoring proof: two successful manual cycles before automation.
4. Brief quality: risk score, affected entities, ambiguity notes, and disclaimer completeness.
5. ICP learning: public-source leads, discovery calls, objections, and buying signals.
6. Outreach: reviewed messages to qualified Tier 1 or Tier 2 prospects.
7. Tooling: validators, scripts, and small code changes that support the above.
8. Deferred ideas: future agents, dashboards, integrations, or broader projects.

A lower-priority item can be worked only when it directly unblocks a higher-priority artifact or the founder explicitly records the reason in memory/decisions.md.

## How To Choose An Agent

Use AGENT_ROUTER.md as the routing source.
If the task is planning, sequencing, or blocker removal, start with the Chief of Staff Agent.
If the task is source fetching, normalization, run status, or source drift, use the Source Monitor Agent.
If the task is disclaimer wording, legal-safe language, or forbidden claims, use the Legal Language Agent.
Example 1: A new official page candidate needs a source spec, so route to Source Monitor Agent, then Evidence Trail Agent.
Example 2: A draft landing page says the product prevents missed changes, so route to Legal Language Agent, then QA / Critic.
Example 3: A customer asks whether a change applies to their company, so route to Legal Language Agent for boundary language and require founder review.

## How To Avoid Distraction

- No new agents this month.
- No V4 planning until V3.1 passes validation.
- No dashboard before source monitoring is proven.
- No automation before the manual process runs twice.
- No new freelance projects during StatuteProof execution blocks.
- No broad jurisdiction expansion before 2-3 UAE sources have working specs.
- No CRM setup before the first 20 leads are researched.
- No production claim based on SAMPLE / FAKE evidence.

When a distraction appears anyway, write it as a parked item with date, owner, reason for deferral, and review date.
If the distraction looks urgent, the Chief of Staff Agent compares it against the current weekly outcomes and asks the founder to choose what gets removed.
Nothing enters the active plan without displacing another item.

## Memory Update Rules

- Update memory/weekly-plans.md when a Monday plan is approved, rejected, or materially revised.
- Update memory/decisions.md when the founder approves a High-risk brief, rejects a workflow, changes scope, or approves outreach.
- Update memory/open-questions.md when a source URL, product assumption, or ICP question cannot be answered yet.
- Update memory/evidence-audit-log.md when Evidence Trail Agent passes, blocks, or requests fixes for an evidence record.
- Update memory/icp-leads.md when a lead is researched, tiered, contacted, replies, objects, or schedules a call.
- Do not update memory with secrets, private credentials, or speculative legal claims.
- Do not use memory as a dumping ground for every transient thought.

## Human Review Gates

- Official source URL moves from candidate to production source.
- Evidence record is incomplete but someone wants to draft a brief.
- Risk score is 70 or higher.
- Confidence is below 0.70.
- Brief mentions enforcement, penalties, licensing, sanctions, or deadlines.
- Affected entities are ambiguous or inferred.
- Customer-facing brief is ready to send.
- Outreach batch is ready to send.
- Website copy makes a monitoring or compliance claim.
- Automation would run against live sources.
- Code change affects evidence storage, hashing, schemas, or validation.
- QA / Critic returns NO-SHIP or SHIP AFTER FIXES.

## Weekly Output Template

```markdown
# Weekly Founder Plan — YYYY-MM-DD

## Outcome 1
Done-state:
Owner agent:
Review gate:

## Outcome 2
Done-state:
Owner agent:
Review gate:

## Outcome 3
Done-state:
Owner agent:
Review gate:

## Do-Not-Do List
- Item:
  Reason:
- Item:
  Reason:
- Item:
  Reason:

## Daily Blocks
Monday:
Tuesday:
Wednesday:
Thursday:
Friday:

## Blockers
- Blocker:
  Owner:
  Next action:

## Founder Decision
Decision: PASS / REJECT
Notes:
```
