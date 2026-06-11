# SAMPLE / FAKE User Story

This file is SAMPLE / FAKE only. It is not a real regulatory update, real lead, real customer message, or verified source result.

## Persona

As a solo StatuteProof founder operating the Source Monitor and Evidence Trail workflow.

## Problem

I need a manually verifiable way to test whether a SAMPLE / FAKE official-source page can be fetched, normalized, hashed, compared, and converted into a complete evidence record without creating legal advice or production claims.

## User Story

As the founder, I want to run one SAMPLE / FAKE monitoring dry run against `example.invalid` fixture content so that I can confirm the evidence pipeline works before using any real regulator source.

## Acceptance Criteria

- The source spec is marked SAMPLE / FAKE and VERIFY BEFORE PRODUCTION.
- The run produces raw.html.
- The run produces current.normalized.txt.
- The run records current_hash.
- The current_hash can be reproduced from current.normalized.txt.
- The run produces metadata.json.
- The evidence_record.json validates against the schema.
- CHANGED status includes diff.txt.
- FAILED status is never treated as UNCHANGED.
- Evidence Trail Agent returns PASS or BLOCK with a specific reason.

## Non-Goals

- Do not verify any real regulator URL.
- Do not send any customer-facing brief.
- Do not automate with n8n.
- Do not build a dashboard.
- Do not add a new dependency.
- Do not create an 11th agent.

## Evidence Requirement

The completed dry run must include a storage path, run_id, source_id, raw snapshot, normalized text, metadata, hash, evidence record, and diff when applicable.

## Legal Safety Requirement

All outputs must state SAMPLE / FAKE.
No output may claim to provide legal advice, certify compliance, imply regulator affiliation, or guarantee that a regulatory change was found.

## QA Checklist

- [ ] SAMPLE / FAKE label is visible.
- [ ] VERIFY BEFORE PRODUCTION appears on the source candidate.
- [ ] Evidence files exist at the declared path.
- [ ] Hash is reproducible.
- [ ] Status mapping is correct.
- [ ] No customer-facing claim was produced.
- [ ] Legal Language review is requested before any external demo.
