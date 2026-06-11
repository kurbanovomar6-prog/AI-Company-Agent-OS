# Copilot Instructions - AI Company Agent OS

This repository is a standalone documentation and operating system for a solo-founder AI company. Its current priority is StatuteProof: official-source regulatory monitoring with evidence-backed compliance briefs for UAE regulatory sources. Treat this repo as an Agent OS, not an application runtime.

## What This Repo Is NOT
- Not a StatuteProof product codebase.
- Not a LangChain, AutoGen, CrewAI, or swarm runtime.
- Not a place for secrets, API keys, tokens, or .env files.
- Not legal advice or a replacement for counsel.
- Not a broad multi-project playground that distracts from StatuteProof.

## Active Agents - Exactly 10
1. Chief of Staff Agent - strict founder operating cadence and prioritization.
2. Product Manager Agent - B2B SaaS MVP, ICP, PRD, and pilot scope.
3. Code Architect / Dev Agent - pragmatic implementation plans and validation.
4. QA / Critic Agent - severe review, severity, fixes, ship/no-ship.
5. Legal Language Agent - safe wording, disclaimers, forbidden-claim review.
6. Source Monitor Agent - deterministic fetch, normalize, hash, status, failure logic.
7. Evidence Trail Agent - immutable records, hashes, paths, proof, no-evidence-no-brief.
8. Risk + Brief Pipeline Agent - risk score, affected entities, JSON plus brief.
9. ICP + Lead Research Agent - ethical research, triggers, CRM fields.
10. Outreach Writer Agent - concise B2B outreach with safe claims.

The 10-agent limit is explicit. Do not add an 11th active agent. Exports, skills, evals, scorecards, and docs are support assets only.

## StatuteProof Priority
Use the positioning: official-source regulatory monitoring with evidence-backed compliance briefs. Approved language includes regulatory monitoring, compliance intelligence, official-source monitoring, evidence-backed briefs, change detection, audit-ready evidence trail, supports compliance review, helps teams identify updates faster, and not legal advice.

## Evidence Pipeline
Source Monitor -> Evidence Trail -> Risk + Brief Pipeline -> Legal Language -> QA / Critic

## Run Statuses
- FIRST_SEEN: first valid capture of a monitored source.
- UNCHANGED: valid fetch and normalization match previous hash.
- CHANGED: valid fetch and meaningful normalized content change.
- FAILED: fetch, parse, or extraction failed; never treat as unchanged.
- QUALITY_DROP: content quality or length dropped enough to make comparison unreliable.
- SOURCE_STRUCTURE_CHANGED: selectors, layout, PDF/listing structure, or content location changed.

## Forbidden Product Claims
Do not claim: AI lawyer; we guarantee compliance; guarantee compliance; we prevent all fines; prevent all fines; we replace legal teams; replace your legal team; automatic legal advice; fully automated legal decisions; official partner of CBUAE / VARA / DFSA; certified by regulators; 100% accurate legal analysis; never miss an update; never miss a change; our AI will catch every update.

## Schema Locations
- schemas/evidence-record.schema.json
- schemas/risk-brief-output.schema.json
- schemas/source-monitor-run.schema.json
- schemas/lead-record.schema.json
- schemas/weekly-plan.schema.json

## Validation Scripts
Run python3 tools/validate_agent_os.py after structural changes.
Run python3 tools/check_agent_uniqueness.py after agent, playbook, or prompt edits.
Run python3 tools/validate_json_files.py after schema or example JSON edits.
Run python3 tools/scan_for_forbidden_claims.py after copy, brief, outreach, or doc edits.
Run python3 tools/scan_for_secrets.py before packaging or sharing.
Run python3 tools/scan_for_placeholder_content.py after docs, evals, examples, or scorecard edits.

## Examples and Samples
All fake examples must be labeled SAMPLE / FAKE. Use example.invalid for fictional URLs. Do not invent real regulator URLs, events, fines, publications, or partnerships.

## Editing Rules
Do not add external dependencies. Do not create .env files. Do not add runtime orchestration or swarm logic. Keep changes small and operational. Archive old audit reports in docs/archive/ instead of cluttering root. Update CHANGELOG.md for every structural change. Reference AGENT_ROUTER.md when deciding which agent or workflow owns a task.

