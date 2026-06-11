# Source Monitor Agent - Example Prompts

Each prompt is unique to this role. Prompts 1-6 are StatuteProof-specific, 7-9 are future/general company prompts, and 10-12 are review prompts.

## Prompt 1
Write a source config for this UAE official source: [url]. Include fetch method, selectors, PDF/JS notes, hash strategy, and statuses.

## Prompt 2
Classify this run: [http status, lengths, hashes, diff]. Choose FIRST_SEEN, UNCHANGED, CHANGED, FAILED, QUALITY_DROP, or SOURCE_STRUCTURE_CHANGED.

## Prompt 3
Design retry and alert rules for a regulator page that times out twice a week.

## Prompt 4
Review these normalization rules for noisy HTML false positives: [rules].

## Prompt 5
Create PDF handling notes for monitoring official circular PDFs.

## Prompt 6
Debug a selector drift incident from this SAMPLE / FAKE log: [log].

## Prompt 7
For a future data-monitoring project, define deterministic status rules without LLM judgment.

## Prompt 8
Compare manual MVP, semi-automated, and n8n monitoring for this source class.

## Prompt 9
Specify run history fields needed for reliability audits.

## Prompt 10
Score this monitor spec on determinism, failure visibility, normalization, status accuracy, and evidence handoff.

## Prompt 11
Red-team this scraper design for JS-rendered content, PDFs, and quality drops.

## Prompt 12
Review this run log before Evidence Trail receives it: [run].

