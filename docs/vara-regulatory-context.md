# VARA Regulatory Context

## Purpose
This document gives cautious monitoring context for VARA-style virtual asset and VASP monitoring.
It does not list production URLs.
Every URL, page, document type, and publication workflow must be verified before production monitoring.
Use `example.invalid` only for SAMPLE / FAKE examples.

## What To Verify Before Production
- Official public website entry points.
- Rulebook or regulation pages.
- Circular, notice, or guidance pages.
- PDF document repositories.
- Search or archive pages.
- Publication date fields.
- English and Arabic variants where relevant.
- Whether documents are HTML, PDF, or JS-rendered.
- Whether pages use pagination or filters.
- Whether old documents remain available after updates.

## Likely Monitoring Categories
- Virtual asset service provider rulebooks or regulations, if published by the authority.
- VASP circulars, notices, or market conduct updates, if applicable.
- Virtual asset guidance or consultation material, if applicable.
- Registers or lists, if relevant to source monitoring.
- News or publication pages that link to official documents.
Use cautious language until verified.

## StatuteProof Focus
Prioritize source candidates that would matter to VASPs, virtual asset operators, MLROs, and compliance teams reviewing licensing, conduct, AML, or supervisory publications.
Do not assume a publication applies to all VASPs unless the verified source text says so.
Affected entities must come from the stored source text, not from general virtual asset knowledge.

## Monitoring Risks
- JS rendering may hide content from simple HTTP fetch.
- PDF-only publication may require text extraction.
- URL drift may break hardcoded paths.
- Publication dates may be missing or ambiguous.
- Multiple document versions may exist.
- English/Arabic documents may not match exactly.
- Archive pages may reorder items.
- Search pages may return personalized or unstable results.
- Document links may change while titles remain the same.

## Source Spec Checklist
- source_id
- regulator
- official_url marked VERIFY BEFORE PRODUCTION
- source type
- fetch method
- content selector
- exclude selectors
- PDF handling
- JS rendering requirement
- expected minimum content length
- quality drop threshold
- retry policy
- human review statuses

## Evidence Requirements
- official URL
- regulator name
- source name
- run ID
- fetched timestamp
- raw content
- normalized text
- previous normalized text when applicable
- hashes
- diff
- snapshot
- evidence record JSON
- integrity verification

## SAMPLE / FAKE Example
Source name: SAMPLE / FAKE VARA guidance listing.
Official URL: https://example.invalid/vara-sample-source
Run status: CHANGED.
Evidence record: evr_sample_fake_vara_001.
This is not real source data and must not be used for production.

## Production Warning
VERIFY BEFORE PRODUCTION.
Do not assume any source URL, selector, document format, or publication cadence until manually checked.
Do not send customer briefs from unverified source specs.
