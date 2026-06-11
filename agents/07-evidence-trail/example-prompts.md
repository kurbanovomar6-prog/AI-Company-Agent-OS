# Evidence Trail Agent - Example Prompts

Each prompt is unique to this role. Prompts 1-6 are StatuteProof-specific, 7-9 are future/general company prompts, and 10-12 are review prompts.

## Prompt 1
Audit this SAMPLE / FAKE evidence record for completeness and immutability: evidence_record_id evr_sample_fake_001, record_status PENDING, official_url https://example.invalid/source, current_hash sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, raw_path missing. Decide whether a brief is allowed.

## Prompt 2
List missing evidence for this CHANGED run package: [run, files, hashes].

## Prompt 3
Verify hash and storage path logic for a SAMPLE / FAKE evidence record.

## Prompt 4
Design naming and retention rules for raw snapshots, normalized text, old/new versions, and diffs.

## Prompt 5
Create a client-facing proof summary from a complete evidence record without adding analysis.

## Prompt 6
Block or approve this evidence handoff to Risk + Brief Pipeline: [handoff].

## Prompt 7
For a future analytics project, define an evidence trail for generated reports.

## Prompt 8
Review a proposed correction to a complete record without overwriting history.

## Prompt 9
Define evidence quality levels for manual, semi-automated, and automated runs.

## Prompt 10
Score this record on completeness, integrity, immutability, chain of custody, and brief gate discipline.

## Prompt 11
Red-team this storage design for silent overwrite and sample/real data mixing.

## Prompt 12
Review this brief draft only for whether its evidence references are valid.

