# Implementation Roadmap — First 30 Days

## Purpose

This roadmap converts the Agent OS from a document system into real StatuteProof MVP execution for a solo founder.
It assumes one founder, one priority project, no engineering team, and no room for speculative platform work.
The first 30 days are not about building a broad compliance product.
They are about proving that official-source monitoring can produce verified evidence records and human-reviewed compliance briefs.
The roadmap uses the 10 active agents as operating roles, not as a runtime swarm or automation framework.
Every week must leave behind auditable artifacts: source specs, evidence records, review notes, outreach drafts, and memory updates.
The founder is the final approval gate whenever legal-safe positioning, customer-facing output, or High-risk interpretation is involved.

## Operating Rule

One priority exists during this window: StatuteProof MVP.
Future projects remain parked until the Week 4 review.
A parked project may be recorded in memory/open-questions.md only if it affects StatuteProof sequencing.
No dashboard, broad automation, new agent, new framework, or unrelated freelance project enters the active plan.
If a new idea appears, the Chief of Staff Agent records it on the do-not-do list and returns to the current week outcome.

## Week 1 — Source Specs and Evidence Dry Run

Week 1 proves the evidence foundation before any client promise is made.
By the end of the week, the founder must choose the first 3 source candidates: VARA, CBUAE, DFSA or ADGM FSRA.
Each source candidate must be marked `VERIFY BEFORE PRODUCTION` until the founder manually confirms the official page.
No real regulator URL may be invented, guessed, or copied from memory without verification.
The Source Monitor Agent drafts source specs for 2 sources using docs/source-monitor-spec-guide.md.
Each source spec must include source_id, regulator_slug, content_type, selector plan, retry rule, timeout, and storage path convention.
The Source Monitor Agent runs manually on one source candidate using SAMPLE / FAKE or verified test content.
The Evidence Trail Agent creates the first SAMPLE / FAKE evidence record from that run.
The evidence record must be reviewed for complete metadata, not treated as a production update.
The raw snapshot must exist at the declared storage path.
The normalized text must exist separately from the raw snapshot.
The current_hash must be reproducible from the normalized text.
The storage path must follow `evidence/{regulator_slug}/{source_id}/{run_id}/`.
A diff file is required only when the SAMPLE / FAKE run status is CHANGED.
There is no dashboard in Week 1.
There is no n8n automation in Week 1.
There is no customer-facing brief in Week 1 unless it is clearly SAMPLE / FAKE.
Before Week 2 can start, the founder must have two draft source specs, one manual run log, one reviewed SAMPLE / FAKE evidence record, and a written list of unresolved source verification questions.

## Week 2 — Manual Monitoring Workflow

Week 2 proves that the monitoring loop can run twice without automation hiding errors.
The fetch, normalize, hash, compare, and diff cycle must be run manually at least two times.
Each run must record run_id, source_id, fetched_at, raw path, normalized path, hash, run status, and any quality warning.
The Source Monitor Agent must not treat a failed fetch as UNCHANGED.
The Evidence Trail Agent creates 2-3 evidence records with complete fields.
Every evidence record must identify whether it is SAMPLE / FAKE or production-ready test output.
One SAMPLE / FAKE change must be scored using docs/risk-scoring-guide.md.
The Risk + Brief Pipeline Agent must explain the score by component, not just provide a number.
The first SAMPLE / FAKE brief must be reviewed by the Legal Language Agent.
The same brief must be reviewed by the QA / Critic Agent.
The brief must include the required disclaimer and must not imply legal advice.
The founder must review any High-risk or confidence below 0.70 case.
Before Week 3 can start, at least two manual cycles must complete, evidence records must be complete, one scored SAMPLE / FAKE change must exist, and one reviewed SAMPLE / FAKE brief must receive a SHIP or SHIP AFTER FIXES decision for internal use.

## Week 3 — ICP Research and Outreach Drafts

Week 3 starts only after monitoring artifacts exist.
The ICP + Lead Research Agent researches 20 public-source leads.
Target lead pools are UAE VASPs, UAE fintechs, and compliance consultants serving regulated financial businesses.
Every lead must include a public-source reason for ICP fit.
No invented contact data is allowed.
If contact details are not public, the lead record says `contact details unknown`.
Lead scoring criteria must be defined before messages are drafted.
The scoring criteria must include regulatory exposure, UAE relevance, compliance capacity, visible buying trigger, and likely urgency.
Only Tier 1 and Tier 2 leads move into outreach drafting.
The Outreach Writer Agent drafts 10 outreach messages.
Each draft must have one call to action.
Each draft must stay within the target channel limit.
Each draft must cite a public buying trigger without overstating it.
The Legal Language Agent reviews every message.
The QA / Critic Agent reviews every message.
No message is sent in Week 3 unless the founder explicitly approves a pilot outreach test.

## Week 4 — Pilot Offer and First Outreach

Week 4 converts validated artifacts into a narrow pilot offer.
The pilot offer is limited to 2 sources, 30 days, evidence records, and weekly briefs.
The offer must state that official source URLs require verification before production monitoring.
The offer must include a human review gate for High-risk or ambiguous updates.
Landing page copy must be reviewed by the Legal Language Agent.
Landing page copy must be reviewed by the QA / Critic Agent.
The first batch of 5-10 messages is sent only after a QA SHIP verdict.
Prospect replies must be logged in memory/icp-leads.md.
Objections must be recorded as product evidence, not treated as personal feedback.
Discovery call outcomes must feed the Week 4 review.
Future project review happens only after these StatuteProof outputs are complete.

## Week-to-Week Dependencies

Week 2 depends on Week 1 source spec drafts and the first reviewed SAMPLE / FAKE evidence record.
Week 3 depends on Week 2 manual monitoring proof and one reviewed SAMPLE / FAKE brief.
Week 4 depends on Week 3 lead scoring and reviewed outreach drafts.
The Week 4 review depends on replies, objections, and any discovery calls being logged in memory.
If a dependency is missing, the next week does not start; the founder finishes the missing deliverable first.

## Stop Conditions

- No verified official source URL or no `VERIFY BEFORE PRODUCTION` marker on unverified source candidates.
- Evidence record status is not complete.
- Missing source spec for a monitored source.
- Unsafe legal claim found in a brief, landing page, or outreach draft.
- High-risk brief prepared without human review.
- Outreach sent without Legal Language Agent and QA / Critic review.
- Automation started before the manual workflow has run successfully twice.
- Dashboard built before source monitoring works.
- Failed fetch treated as UNCHANGED.
- SAMPLE / FAKE artifact presented as a real regulatory update.
- Affected entities guessed instead of taken from source text.
- Confidence below 0.50 in a brief intended for external review.

## Agent-to-Task Map

| Agent | Primary task in first 30 days |
| --- | --- |
| 01 Chief of Staff Agent | Keeps the weekly plan to 3 outcomes, records blockers, and routes founder approvals. |
| 02 Product Manager Agent | Defines MVP scope, pilot offer, acceptance criteria, and discovery-call learning questions. |
| 03 Code Architect / Dev Agent | Supports scripts, validators, storage conventions, and safe code changes without new frameworks. |
| 04 QA / Critic Agent | Issues SHIP, SHIP AFTER FIXES, or NO-SHIP decisions for briefs, outreach, copy, and code changes. |
| 05 Legal Language Agent | Reviews disclaimers, forbidden claims, regulator-affiliation risk, and legal-safe wording. |
| 06 Source Monitor Agent | Drafts source specs, runs manual fetch/normalize/hash/compare cycles, and flags source failures. |
| 07 Evidence Trail Agent | Verifies evidence records, storage paths, hashes, timestamps, and brief eligibility. |
| 08 Risk + Brief Pipeline Agent | Scores SAMPLE / FAKE changes and drafts evidence-linked compliance briefs. |
| 09 ICP + Lead Research Agent | Builds public-source lead records, buying triggers, and ICP tiering. |
| 10 Outreach Writer Agent | Drafts short, sourced, one-CTA outreach messages for approved Tier 1 and Tier 2 leads. |

## End-of-30-Day Success Criteria

- Source specs completed: 2 verified drafts, with 1 additional candidate parked for verification.
- Evidence records created and verified: at least 3 complete records, clearly labeled SAMPLE / FAKE when applicable.
- SAMPLE / FAKE brief passed Legal Language Agent and QA / Critic review.
- Qualified leads researched: 20 public-source lead records.
- Outreach messages reviewed and sent: 5-10 founder-approved messages after Legal and QA review.
- Discovery calls scheduled: at least 1 qualified call, with objections and buying signals logged.
- Zero unsafe claims shipped.
- Zero evidence-less briefs created.
- Zero failed monitoring runs treated as unchanged.
- Zero unverified source URLs used as production facts.

## What NOT To Build This Month

- Dashboard: defer until manual monitoring creates useful evidence records.
- Multi-user app: defer because there is no pilot customer workflow yet.
- n8n production automation: defer until manual monitoring succeeds twice.
- Broad regulator coverage: defer because 2-3 source specs are enough for MVP proof.
- Legal advice chatbot: out of scope and unsafe for StatuteProof positioning.
- Paid ads: defer until ICP messaging has reply data from direct outreach.
- CRM implementation: defer; memory/icp-leads.md is sufficient for first 20 leads.
- Complex database: defer; file-based evidence records are enough for dry runs.
- Real-time alerting: defer until source cadence and customer need are confirmed.
- New active agents: defer until StatuteProof has a paying pilot customer.
- Competitor battlecards: defer until discovery calls show recurring comparison questions.
- Mobile UI: defer because the founder can operate from documents and scripts.
