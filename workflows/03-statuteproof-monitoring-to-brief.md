# Workflow 03 - StatuteProof Monitoring to Brief

## Purpose
Turn a monitored UAE regulatory source run into either a blocked evidence issue, an internal analysis packet, or a client-facing compliance-intelligence brief. This workflow is evidence-first and does not provide legal advice.

## When to Use
Use this workflow when a source run has status FIRST_SEEN, UNCHANGED, CHANGED, FAILED, QUALITY_DROP, or SOURCE_STRUCTURE_CHANGED and the founder needs a decision about whether a brief can be created.

## Required Inputs
- source_id
- source_name
- regulator
- official_url
- run_id
- fetched_at
- fetch_method
- http_status
- run_status
- raw_content_path
- snapshot_path
- current_normalized_path
- previous_normalized_path if not FIRST_SEEN
- current_hash
- previous_hash if available
- diff_path if CHANGED
- content_quality_score
- error message if FAILED or QUALITY_DROP
- evidence_record_id if created

## Agents Involved
Source Monitor -> Evidence Trail -> Risk + Brief Pipeline -> Legal Language -> QA / Critic

## Step 1 - Source Monitor
1. Confirm the source config exists and includes selector, source type, fetch method, regulator, and official_url.
2. Fetch the source using the configured method.
3. Save raw content or error output.
4. Normalize content before hashing.
5. Compare current normalized hash to previous normalized hash.
6. Assign one status only: FIRST_SEEN, UNCHANGED, CHANGED, FAILED, QUALITY_DROP, or SOURCE_STRUCTURE_CHANGED.
7. Write a source-monitor run log.
8. Stop if FAILED, QUALITY_DROP, or SOURCE_STRUCTURE_CHANGED unless the founder explicitly requests manual investigation.

### Source Monitor Stop Conditions
- Fetch timeout after retry ceiling.
- HTTP 4xx or 5xx that prevents reliable comparison.
- Selector returns empty content.
- Normalized length drops below quality threshold.
- PDF text extraction fails.
- JS-rendered page returns shell-only HTML.

## Step 2 - Evidence Trail
1. Create or audit evidence storage path under evidence/{regulator_slug}/{source_id}/{run_id}/.
2. Confirm raw file, snapshot file, normalized text, metadata, and evidence-record.json exist.
3. For CHANGED, confirm previous.normalized.txt and diff.txt exist.
4. Recompute hashes and compare to metadata.
5. Mark record_status complete only if all required files and integrity checks pass.
6. Apply no-evidence-no-brief rule.

## Step 3 - Risk + Brief Pipeline
1. Accept only complete evidence records for briefs.
2. Read diff text and source metadata.
3. Apply docs/risk-scoring-guide.md.
4. Produce strict JSON matching schemas/risk-brief-output.schema.json.
5. Produce a human-readable brief.
6. Set requires_human_review true when risk_score >= 70, confidence < 0.70, evidence ambiguity exists, or output is customer-facing.

## Step 4 - Legal Language
1. Review the brief against docs/forbidden-phrases-reference.md.
2. Remove or rewrite unsafe claims.
3. Confirm disclaimer includes the full boundary.
4. Confirm suggested next steps are phrased as review and verify, not legal instructions.
5. Return safe copy or NO-SHIP language findings.

## Step 5 - QA / Critic
1. Verify evidence references exist and match the brief.
2. Check risk score math and confidence.
3. Check affected entities are supported by diff text.
4. Check human review flag and disclaimer.
5. Return SHIP, SHIP AFTER FIXES, or NO-SHIP.

## Step 6 - Final Output
Internal output may include run logs, evidence audit, score breakdown, draft JSON, and QA findings. Client-facing output may include only reviewed brief text, evidence references, safe disclaimer, and practical review steps.

## Handoff Format - Source Monitor to Evidence Trail
```yaml
from: Source Monitor Agent
to: Evidence Trail Agent
source_id:
regulator:
official_url:
run_id:
status:
raw_content_path:
snapshot_path:
current_normalized_path:
previous_normalized_path:
current_hash:
previous_hash:
diff_path:
content_quality_score:
error:
```

## Handoff Format - Evidence Trail to Risk + Brief Pipeline
```yaml
from: Evidence Trail Agent
to: Risk + Brief Pipeline Agent
evidence_record_id:
record_status: complete | blocked | pending
integrity_status: verified | failed
official_url:
diff_path:
current_hash:
previous_hash:
missing_items: []
brief_allowed: true | false
```

## Handoff Format - Risk Brief to Legal Language
```yaml
from: Risk + Brief Pipeline Agent
to: Legal Language Agent
brief_id:
risk_level:
risk_score:
confidence:
requires_human_review:
draft_brief_path:
unsafe_claim_questions: []
```

## Handoff Format - Legal Language to QA / Critic
```yaml
from: Legal Language Agent
to: QA / Critic Agent
claim_risk_level:
final_safe_copy_path:
disclaimer_present: true | false
remaining_language_risks: []
```

## Stop Conditions
- FAILED source run.
- QUALITY_DROP source run until investigated.
- SOURCE_STRUCTURE_CHANGED until selector/source config is reviewed.
- Evidence record is PENDING or incomplete.
- Hash mismatch on re-verification.
- CHANGED status without diff.txt.
- Risk score >= 70 without human review flag.
- Confidence < 0.70 without human review flag.
- Any forbidden claim appears as a product claim.
- Client-facing brief lacks disclaimer.

## Decision Matrix
| Condition | Decision | Next Agent |
|---|---|---|
| FIRST_SEEN + complete evidence | Internal baseline only | Evidence Trail |
| UNCHANGED + complete evidence | No brief; log run | Evidence Trail |
| CHANGED + complete evidence + diff | Score and draft brief | Risk + Brief Pipeline |
| CHANGED + missing diff | BLOCK | Evidence Trail |
| FAILED | BLOCK; investigate fetch | Source Monitor |
| QUALITY_DROP | BLOCK; inspect selector/content | Source Monitor |
| SOURCE_STRUCTURE_CHANGED | BLOCK; update source spec | Source Monitor |
| High risk draft | Human review mandatory | QA / Critic |

## SAMPLE / FAKE Example Run
Input run: regulator VARA, source_id vara_sample_fake_monthly_reporting, official_url https://example.invalid/vara-sample-guidance, run_id run_sample_20260611_001. Source Monitor fetches HTML, normalizes main article text, compares previous hash sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa with current hash sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb, and emits CHANGED. Evidence Trail confirms raw.html, snapshot.html, current.normalized.txt, previous.normalized.txt, diff.txt, metadata.json, and evidence-record.json. Risk + Brief Pipeline scores 78 High with confidence 0.85 because the diff includes shall submit, effective in 21 days, broad VASP scope, penalty language, and new filing. Legal Language removes any guarantee language and confirms the full disclaimer. QA / Critic returns SHIP AFTER HUMAN REVIEW because risk is High.

## Memory Updates
- memory/evidence-audit-log.md after evidence pass/block.
- memory/project-facts.md only after real source facts are verified.
- memory/open-questions.md for ambiguous source scope.
- memory/weekly-plans.md if a blocker changes the week.
- memory/architecture-decisions.md if source monitor design changes.

## Validation Checklist
- [ ] Source run status is one of the six allowed statuses.
- [ ] FAILED was not treated as UNCHANGED.
- [ ] Evidence record is complete before brief drafting.
- [ ] CHANGED status has diff.txt.
- [ ] Risk score uses docs/risk-scoring-guide.md.
- [ ] Human review flag is correct.
- [ ] Legal disclaimer is present.
- [ ] QA / Critic returned explicit ship verdict.

