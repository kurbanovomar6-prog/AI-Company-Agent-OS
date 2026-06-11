# Agent Router

## Purpose
Use this router to choose the right agent, workflow, files, inputs, output, review gate, and human escalation path. Workflows define predictable paths; agents handle dynamic judgment inside those paths.

## Routing Table
| Task | Agent | Workflow | Files To Open | Required Inputs | Output | Reviewer |
|---|---|---|---|---|---|---|
| I do not know what to do today | Chief of Staff Agent | `workflows/02-daily-founder-command-center.md` | `memory/weekly-plans.md`, `memory/open-questions.md` | date, available hours, blockers | daily command plan | founder |
| I need MVP/feature decision | Product Manager Agent | `workflows/06-code-change-review.md` if build-bound | `docs/statuteproof-mvp-plan.md`, `memory/product-backlog.md` | ICP, customer signal, feature idea | product decision / user story | QA / Critic |
| I need code implementation | Code Architect / Dev Agent | `workflows/06-code-change-review.md` | relevant code/docs/schemas | user story, acceptance criteria | implementation plan | QA / Critic |
| I need to find weaknesses | QA / Critic Agent | any workflow final gate | full artifact + checklist | artifact, evidence, standard | ship/no-ship review | founder if blocked |
| I need safe wording | Legal Language Agent | `workflows/07-landing-page-review.md` or brief/outreach workflow | copy, claims, disclaimer docs | full text, audience, channel | legal-safe rewrite | QA / Critic |
| I need source monitoring | Source Monitor Agent | `workflows/03-statuteproof-monitoring-to-brief.md` | source specs, run logs | official URL, regulator, previous run | source monitor spec/run verdict | Evidence Trail |
| I need evidence/proof | Evidence Trail Agent | `workflows/04-evidence-first-compliance-brief.md` | evidence files/schemas | run log, paths, hashes | evidence verdict | QA / Critic |
| I need risk brief | Risk + Brief Pipeline Agent | `workflows/03-statuteproof-monitoring-to-brief.md` | evidence record, diff, schema | complete evidence, diff | JSON + brief | Legal Language + QA |
| I need clients/leads | ICP + Lead Research Agent | `workflows/05-lead-research-to-outreach.md` | ICP docs, outreach log | segment, public sources | lead record | Outreach Writer |
| I need messages | Outreach Writer Agent | `workflows/05-lead-research-to-outreach.md` | lead record, offer | qualified lead, hook, CTA | outreach pack | Legal Language + QA |

## Escalation Rules
- Missing evidence -> Evidence Trail.
- Customer-facing output -> Legal Language + QA / Critic.
- High risk or ambiguity -> human review.
- Code change -> QA / Critic + validation script.
- Source failure -> Source Monitor + Evidence Trail.
- Strategic uncertainty -> Chief of Staff.

## Human Review Mandatory
High-risk regulatory update, ambiguous source, missing evidence, legal-sensitive copy, client-facing brief, website claims, important prospect outreach, or any output that could be interpreted as legal advice.
