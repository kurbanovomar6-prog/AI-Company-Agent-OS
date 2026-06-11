# MVP Scope

## MVP Definition

The MVP is the smallest system that produces verified evidence records and human-reviewed briefs for 2-3 UAE official sources.
It proves that StatuteProof can monitor selected sources, preserve evidence, identify changes, score risk, and prepare legal-safe briefs for review.
It does not prove a full SaaS platform, broad jurisdictional coverage, or automated legal interpretation.

## In Scope

- Verify 2-3 official UAE source candidates before production use.
- Draft source specs using docs/source-monitor-spec-guide.md.
- Run manual fetch, normalize, hash, compare, and diff cycles.
- Store raw snapshots and normalized text in evidence folders.
- Create complete evidence_record.json files.
- Reproduce current_hash from normalized text.
- Score SAMPLE / FAKE or verified changes using docs/risk-scoring-guide.md.
- Draft human-readable briefs tied to evidence records.
- Review briefs with Legal Language Agent and QA / Critic.
- Research 20 public-source ICP leads.
- Draft reviewed outreach for Tier 1 and Tier 2 leads.
- Log discovery call outcomes and objections.
- Maintain validators that catch secrets, unsafe claims, structural drift, and placeholder content.

## Out of Scope

- Dashboard: deferred until manual evidence and briefs are useful.
- Multi-user authentication: deferred until external users need access.
- Broad regulator library: deferred until 2-3 sources work reliably.
- Real-time alerting: deferred until source cadence and customer need are proven.
- Automated brief sending: deferred because human review is required.
- Legal advice chatbot: excluded because StatuteProof is monitoring support, not counsel.
- Payment processing: deferred until a pilot offer is accepted.
- CRM setup: deferred because memory/icp-leads.md is enough for first outreach.
- Mobile app: deferred because first users need evidence and briefs, not mobile UX.
- Generic compliance framework: excluded because MVP is UAE official-source monitoring.
- New active agents: deferred until a paying pilot customer proves the need.
- n8n production automation: deferred until manual workflow succeeds twice.

## MVP Acceptance Criteria

At least 2 source specs are complete and reviewed.
At least 3 evidence records are complete and auditable.
At least one SAMPLE / FAKE or verified change is scored with component rationale.
At least one brief passes Legal Language and QA review.
No customer-facing output contains unsafe claims.
No production source URL remains unverified.
No evidence-less brief is created.
At least 20 qualified public-source leads are logged.
At least 5 reviewed outreach messages are approved for sending.
At least one discovery call is scheduled or a clear objection pattern is captured.

## Scope Change Rule

Only the founder can add MVP scope.
A scope addition must be supported by customer signal, evidence integrity need, legal-safe requirement, or validation failure.
The Product Manager Agent writes the proposed change.
QA / Critic reviews whether it adds avoidable complexity.
Chief of Staff records the decision in memory/decisions.md.
One feature added requires one feature confirmed necessary by customer signal or evidence workflow need.

## Feature Parking

Park feature ideas in memory/open-questions.md.
Each parked idea needs date, source, reason for deferral, owner, and review date.
Retrieve parked ideas only during Friday review or Week 4 review.
Do not retrieve parked ideas during execution blocks unless they unblock current MVP acceptance criteria.

## Anti-Bloat Rule

One feature added means one feature must be confirmed necessary by customer signal.
Internal excitement is not customer signal.
Tool availability is not customer signal.
A competitor feature is not customer signal unless prospects ask for it.
A validation failure can justify scope only when the fix protects evidence, safety, or operation.

## First Customer Test

In a 20-minute discovery call, the MVP must demonstrate the monitored source candidate, evidence record structure, stored diff or unchanged proof, risk scoring logic, and a human-reviewed brief example.
The founder must explain what StatuteProof does not do.
The prospect must be able to say whether the evidence trail would improve their current monitoring process.
The call should produce one next step, one objection, or one disqualifying signal.
