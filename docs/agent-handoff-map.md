# Agent Handoff Map

## Purpose

This map shows how work moves through the 10-agent StatuteProof system.
It is a routing document for human-operated workflows, not an automation graph.
Each pipeline names the trigger, agent order, input package, output package, and skip rules.
The founder uses this map when an artifact crosses from planning to execution, from monitoring to evidence, from evidence to brief, or from lead research to outreach.

## Pipeline A: Monitoring to Brief

Text diagram: 06 Source Monitor Agent -> 07 Evidence Trail Agent -> 08 Risk + Brief Pipeline Agent -> 05 Legal Language Agent -> 04 QA / Critic Agent -> founder.
Trigger: a verified or SAMPLE / FAKE source run returns FIRST_SEEN, CHANGED, QUALITY_DROP, SOURCE_STRUCTURE_CHANGED, FAILED, or UNCHANGED.
Source Monitor receives source spec, source candidate status, run configuration, and previous run pointer.
Source Monitor produces run log, raw snapshot path, normalized text path, current_hash, run_status, and quality notes.
Evidence Trail receives the Source Monitor package plus source spec and storage path.
Evidence Trail produces evidence_record_status, hash verification result, missing item list, and brief eligibility decision.
Risk + Brief Pipeline receives a complete evidence record and scoring context.
Risk + Brief Pipeline produces risk score, confidence, affected entity notes, ambiguity notes, JSON draft, and markdown draft.
Legal Language receives the draft brief and checks disclaimers, legal advice boundary, forbidden claims, and regulator-affiliation risk.
Legal Language produces PASS or required wording fixes.
QA / Critic receives the evidence-linked draft and Legal Language decision.
QA / Critic produces SHIP, SHIP AFTER FIXES, or NO-SHIP with specific reasons.
Founder receives the final reviewed package when risk >= 70, confidence < 0.70, or customer-facing use is intended.

## Pipeline B: Outreach

Text diagram: 09 ICP + Lead Research Agent -> 10 Outreach Writer Agent -> 05 Legal Language Agent -> 04 QA / Critic Agent -> founder.
Trigger: a weekly plan requires researched outreach to Tier 1 or Tier 2 prospects.
ICP + Lead Research receives ICP definition, target segment, public-source limits, and lead count.
ICP + Lead Research produces lead records with company, ICP tier, public trigger URL, contact title, and missing contact notes.
Outreach Writer receives only Tier 1 and Tier 2 records with public triggers.
Outreach Writer produces channel-specific messages with one CTA and source-tied personalization.
Legal Language reviews the message for guarantees, legal advice, affiliation, and unsafe urgency.
QA / Critic reviews brevity, CTA count, source support, tone, and send-readiness.
Founder approves or rejects the batch before sending.

## Pipeline C: Planning

Text diagram: 01 Chief of Staff Agent -> 02 Product Manager Agent -> founder.
Trigger: Monday planning, Friday review, or a major scope decision.
Chief of Staff receives founder brain dump, prior weekly plan, blockers, and open decisions.
Chief of Staff produces exactly 3 outcomes, done-states, do-not-do list, blockers, and proposed daily blocks.
Product Manager receives the plan and checks MVP scope, customer signal, and opportunity cost.
Product Manager produces scope comments, acceptance criteria, and recommended approval or revision.
Founder approves, rejects, or asks for a revision.

## Pipeline D: Code Review

Text diagram: 02 Product Manager Agent -> 03 Code Architect / Dev Agent -> 04 QA / Critic Agent -> 01 Chief of Staff Agent.
Trigger: a scoped code, validator, schema-adjacent, or tooling change is needed.
Product Manager receives the problem, user story, acceptance criteria, non-goals, and done-state.
Product Manager produces scoped requirements and must-not-change constraints.
Code Architect receives requirements, current file paths, validation commands, and rollback requirement.
Code Architect produces implementation plan, diff, validation result, and rollback note.
QA / Critic receives the changed files and checks silent failure risk, schema compatibility, secret handling, and evidence immutability.
QA / Critic produces SHIP or NO-SHIP.
Chief of Staff records the decision in memory/decisions.md when the change is approved.

## When To Skip An Agent

Skip an agent only when that agent's responsibility is genuinely not present in the artifact.
Skipping Legal Language requires confirming the artifact is internal-only, has no compliance claim, and will not be sent externally.
Skipping Evidence Trail requires confirming no evidence record, source run, brief, or monitored-source claim is involved.
Skipping QA / Critic requires founder approval and a reason recorded in memory/decisions.md.
Skipping Outreach Writer is allowed when there is no message draft.
Skipping Product Manager is allowed only for routine execution that does not change scope.
An agent may not be skipped to avoid a stop condition.

## SAMPLE / FAKE Run Through Pipeline A

From agent: 06 Source Monitor Agent.
To agent: 07 Evidence Trail Agent.
Pipeline: Monitoring to Brief.
Artifact name: SAMPLE / FAKE VARA fee schedule page run.
Artifact path or ID: evidence/vara/sample-fee-schedule/run-2026-06-11-sample-001/.
Current status: CHANGED.
Evidence references: raw.html, current.normalized.txt, previous.normalized.txt, diff.txt, metadata.json.
Fields already checked: source_id, regulator_slug, fetched_at, content selector, retry_count, timeout.
Missing or disputed fields: none at Source Monitor stage.
Risk score, if any: not scored yet.
Confidence, if any: not assigned yet.
Stop conditions triggered: none.
Required next action: verify evidence record fields and reproduce current_hash.
Human review required: no at this step.
Memory update made: memory/evidence-audit-log.md pending Evidence Trail decision.

From agent: 07 Evidence Trail Agent.
To agent: 08 Risk + Brief Pipeline Agent.
Pipeline: Monitoring to Brief.
Artifact name: SAMPLE / FAKE evidence record ER-SAMPLE-2026-06-11-001.
Artifact path or ID: evidence/vara/sample-fee-schedule/run-2026-06-11-sample-001/evidence_record.json.
Current status: PASS.
Evidence references: evidence_record_id ER-SAMPLE-2026-06-11-001; current_hash reproduced from current.normalized.txt.
Fields already checked: raw snapshot, normalized text, diff, metadata, path convention, status complete.
Missing or disputed fields: none.
Risk score, if any: not scored yet.
Confidence, if any: not assigned yet.
Stop conditions triggered: none.
Required next action: score SAMPLE / FAKE diff and draft brief with ambiguity notes.
Human review required: yes if score >= 70 or confidence < 0.70.
Memory update made: memory/evidence-audit-log.md entry added with PASS.

From agent: 08 Risk + Brief Pipeline Agent.
To agent: 05 Legal Language Agent.
Pipeline: Monitoring to Brief.
Artifact name: SAMPLE / FAKE brief draft for ER-SAMPLE-2026-06-11-001.
Artifact path or ID: drafts/briefs/sample-vara-fee-schedule-2026-06-11.md.
Current status: NEEDS REVIEW.
Evidence references: diff.txt lines 4-18 and evidence_record.json.
Fields already checked: risk score 72, confidence 0.65, affected entity notes, ambiguity notes.
Missing or disputed fields: affected entities may be broader than source excerpt.
Risk score, if any: 72.
Confidence, if any: 0.65.
Stop conditions triggered: human review required for High-risk and low confidence.
Required next action: review disclaimer and wording for legal-safe boundaries.
Human review required: yes.
Memory update made: not yet; wait for QA and founder decision.

From agent: 05 Legal Language Agent.
To agent: 04 QA / Critic Agent.
Pipeline: Monitoring to Brief.
Artifact name: SAMPLE / FAKE brief after legal-language review.
Artifact path or ID: drafts/briefs/sample-vara-fee-schedule-2026-06-11.md.
Current status: PASS AFTER WORDING FIX.
Evidence references: full disclaimer inserted; affected entity sentence narrowed.
Fields already checked: no advice language, no guarantee, no affiliation, disclaimer present.
Missing or disputed fields: founder must confirm whether to share externally.
Risk score, if any: 72.
Confidence, if any: 0.65.
Stop conditions triggered: founder review required.
Required next action: QA / Critic decides SHIP, SHIP AFTER FIXES, or NO-SHIP.
Human review required: yes.
Memory update made: legal review note attached to draft.

From agent: 04 QA / Critic Agent.
To agent: founder.
Pipeline: Monitoring to Brief.
Artifact name: SAMPLE / FAKE reviewed brief package.
Artifact path or ID: drafts/briefs/sample-vara-fee-schedule-2026-06-11.md.
Current status: SHIP AFTER FIXES.
Evidence references: evidence folder and diff excerpt references checked.
Fields already checked: schema shape, disclaimer, evidence linkage, ambiguity, risk basis.
Missing or disputed fields: add explicit SAMPLE / FAKE label to top of markdown before any external demo.
Risk score, if any: 72.
Confidence, if any: 0.65.
Stop conditions triggered: High-risk and confidence < 0.70 require founder decision.
Required next action: founder approves internal demo after label fix or rejects external use.
Human review required: yes.
Memory update made: memory/decisions.md pending founder decision.
