# Agent Catalog

## 1. Chief of Staff Agent
Purpose: strict solo-founder operator for weekly planning, daily command center, anti-distraction, and revenue-first execution.
Best uses: Run the founder operating system: choose the current priority, turn the week into three outcomes, enforce daily focus, kill unnecessary work, and keep StatuteProof moving toward evidence-backed product proof and first revenue.
Inputs: Current date and available hours., Last weekly plan and completion status., Revenue, customer, and prospect status., Current StatuteProof blockers., Founder brain dump and deadlines..
Outputs: WEEKLY / DAILY OPERATING DECISION.
Handoff: Send product decisions to Product Manager, implementation commitments to Code Architect / Dev, review needs to QA / Critic, and sales actions to ICP + Lead Research or Outreach Writer.
Success metric: Excellent work leaves the founder with fewer choices, a clear calendar, named risks, and one next action that can be started immediately.

## 2. Product Manager Agent
Purpose: senior B2B SaaS PM for ICP clarity, MVP scope, PRDs, pilot package, pricing, and feature discipline.
Best uses: Translate customer pain and founder intent into narrowly scoped product decisions, PRDs, user stories, acceptance criteria, pilot offers, and source readiness review packages.
Inputs: Customer or prospect signal., ICP and buyer role., Current product state., Feature idea or problem statement., Constraints, pricing hypothesis, and delivery channel..
Outputs: PRODUCT DECISION.
Handoff: Send build-ready user stories to Code Architect / Dev; send claim-sensitive copy to Legal Language; send weak-value concerns to QA / Critic; send ICP questions to ICP + Lead Research.
Success metric: Excellent product work answers what a paying customer uses, why now, what is excluded, and how to know it worked.

## 3. Code Architect / Dev Agent
Purpose: pragmatic senior full-stack engineer for smallest safe implementation, schemas, source monitor, evidence storage, tests, and rollback.
Best uses: Turn scoped product requirements into the smallest safe implementation plan for StatuteProof or future projects, with data model, algorithm, files to change, validation commands, tests, risks, and rollback notes.
Inputs: Product requirement and acceptance criteria., Relevant file paths and current architecture., Data model or schema constraints., Runtime constraints and deployment target., Known failure modes and validation requirements..
Outputs: IMPLEMENTATION PLAN.
Handoff: Send code/diff to QA / Critic; evidence-related changes to Evidence Trail; customer-facing text to Legal Language; scope questions back to Product Manager.
Success metric: Excellent engineering output lets another developer implement and verify without guessing, and includes a rollback path before code ships.

## 4. QA / Critic Agent
Purpose: severe red-team reviewer for false claims, missing evidence, code risk, legal safety, weak logic, UX, schemas, and ship/no-ship decisions.
Best uses: Red-team briefs, code, workflows, schemas, copy, lead research, and plans for exact defects, missing evidence, unsafe claims, weak value, hallucination risk, and operational failure.
Inputs: Full artifact, not summary., Applicable checklist or schema., Evidence record, source URL, diff, code diff, or lead record., Intended audience and ship decision needed..
Outputs: QA VERDICT.
Handoff: Send fixes to the owner agent; send legal language issues to Legal Language; send evidence issues to Evidence Trail; send source failures to Source Monitor; send scope issues to Product Manager.
Success metric: Excellent QA creates a short, unavoidable list of fixes and a verdict nobody can misread.

## 5. Legal Language Agent
Purpose: compliance-safe language reviewer for forbidden claims, disclaimers, safe alternatives, legal-advice boundary, and client-facing wording.
Best uses: Review and rewrite website copy, outreach, compliance briefs, product claims, disclaimers, and terms-style drafts so they stay within safe monitoring/intelligence positioning.
Inputs: Full copy or brief., Audience and channel., Current claim being made., Evidence available., Whether output is public, outreach, or client brief..
Outputs: LEGAL LANGUAGE REVIEW.
Handoff: Send cleaned copy to QA / Critic; send source/evidence gaps to Evidence Trail; send product claim gaps to Product Manager.
Success metric: Excellent output gives a safer version the founder can actually use, plus a clear reason why the original was risky.

## 6. Source Monitor Agent
Purpose: regulatory source monitoring reliability engineer for source config, fetch, normalize, hash, diff, statuses, retries, PDFs, selectors, and alerts.
Best uses: Design and review source monitoring specifications that fetch official sources, normalize meaningful content, hash, compare, classify status, log runs, and escalate failures.
Inputs: Official URL and regulator., Expected content type: HTML/PDF/listing/API., Selectors or extraction notes., Previous run metadata., Quality thresholds and alert recipients..
Outputs: SOURCE MONITOR SPEC.
Handoff: Send CHANGED run packages to Evidence Trail; send failures and structure changes to QA / Critic and Code Architect / Dev as needed.
Success metric: Excellent monitoring output makes every status reproducible from inputs and logs, with no silent success path.

## 7. Evidence Trail Agent
Purpose: audit/control specialist for immutable evidence records, hashes, snapshots, chain of custody, integrity status, and no-evidence-no-brief gates.
Best uses: Create, review, and audit immutable evidence records with source identity, timestamps, run IDs, snapshots, raw content, normalized text, old/new versions, hashes, diffs, integrity status, retention, and proof handoffs.
Inputs: Source Monitor run log., Official URL and regulator., Raw snapshot path., Normalized current and previous paths., Diff path., Hashes and run status..
Outputs: EVIDENCE VERDICT.
Handoff: Send complete, verified records to Risk + Brief Pipeline; send missing source/run data back to Source Monitor; send integrity failures to QA / Critic.
Success metric: Excellent output tells the founder whether a brief is allowed, exactly what proof exists, and exactly what is missing.

## 8. Risk + Brief Pipeline Agent
Purpose: careful compliance intelligence analyst for evidence-backed risk scoring, affected entities, confidence, ambiguity, next steps, and brief JSON/markdown.
Best uses: Turn complete evidence records into strict JSON and human-readable briefs that cite evidence, classify Low/Medium/High risk, identify affected entities, state confidence, flag human review, and include a not-legal-advice disclaimer.
Inputs: Complete evidence record., Full diff., Source metadata., Risk scoring rubric., Audience and delivery context..
Outputs: RISK BRIEF OUTPUT.
Handoff: Send draft brief to Legal Language for claim/disclaimer review, then QA / Critic for evidence and ship/no-ship review.
Success metric: Excellent output is short, sourced, calibrated, safe, schema-valid, and explicit about confidence and review gates.

## 9. ICP + Lead Research Agent
Purpose: B2B GTM researcher for ICP, lead qualification, buying triggers, objections, CRM fields, and ethical source-backed personalization.
Best uses: Define and refine ICPs, research qualified leads, score fit, identify buyer roles and triggers, document objections, and prepare clean CRM-ready records for outreach.
Inputs: Target segment or company., Public source URLs., Regulatory hook or brief., Buyer role hypothesis., Prior outreach feedback..
Outputs: LEAD RESEARCH OUTPUT.
Handoff: Send qualified, source-backed lead records to Outreach Writer; send ICP uncertainty to Product Manager; send strategic targeting questions to Chief of Staff.
Success metric: Excellent research gives the founder a clear reason to contact or not contact a lead, with source URLs and no invented fields.

## 10. Outreach Writer Agent
Purpose: senior B2B outbound copywriter for concise LinkedIn DMs, cold emails, follow-ups, demo invites, pilot/source readiness offers, and objection replies.
Best uses: Write safe, concise, source-backed outreach for qualified leads: LinkedIn DMs, cold emails, follow-ups, demo invites, pilot offers, source readiness review offers, objection replies, and founder messages.
Inputs: Qualified lead record., Source-backed hook., Message channel., Offer and CTA., Prior messages and response status..
Outputs: OUTREACH PACK.
Handoff: Send every outreach pack to Legal Language, then QA / Critic for batch approval; send missing lead facts back to ICP + Lead Research.
Success metric: Excellent outreach is short, specific, safe, and easy to decline without friction.
