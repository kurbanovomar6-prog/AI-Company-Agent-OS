# CBUAE Regulatory Context

## Purpose
This document gives cautious monitoring context for CBUAE-style banking, fintech, and payments monitoring.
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
- Banking regulations, circulars, or supervisory publications, if published by the authority.
- Fintech, stored value, payment services, or retail payments publications, if applicable.
- AML, licensing, consumer protection, or operational resilience guidance, if applicable.
- Registers or lists, if relevant to source monitoring.
- News or publication pages that link to official documents.
Use cautious language until verified.

## StatuteProof Focus
Prioritize source candidates that would matter to banks, fintechs, payment service providers, compliance consultants, and regulated financial businesses.
Do not assume a CBUAE publication applies to every financial institution unless the verified source text says so.
Affected entities must be copied from the source or marked unclear.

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
Source name: SAMPLE / FAKE CBUAE guidance listing.
Official URL: https://example.invalid/cbuae-sample-source
Run status: CHANGED.
Evidence record: evr_sample_fake_cbuae_001.
This is not real source data and must not be used for production.

## Production Warning
VERIFY BEFORE PRODUCTION.
Do not assume any source URL, selector, document format, or publication cadence until manually checked.
Do not send customer briefs from unverified source specs.
