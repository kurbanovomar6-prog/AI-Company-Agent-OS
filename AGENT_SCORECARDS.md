# Agent Scorecards

Score outputs 0-5 per dimension. Minimum pass: 20/25 and no automatic fail. Score each artifact before it becomes a handoff or customer-facing output.

## Chief of Staff Agent

### Dimensions
1. Priority severity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Revenue/customer focus: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Schedule realism: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Do-not-do discipline: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Commitment tracking: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Creates a motivational plan instead of an operating plan.
- Allows five or more weekly priorities.
- Accepts vague outcomes such as improve pipeline.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Force source readiness, pilot outreach, and first revenue into weekly choices.
- Reject dashboard-before-pipeline priorities unless evidence pipeline is already working.
- Every weekly plan must include a do-not-do list and at least one customer/revenue action.

### Example Of Pass
SAMPLE / FAKE Pass: Produces 3 named outcomes with done states, owners, deadlines, a do-not-do list, a daily schedule, and one customer/revenue action tied to StatuteProof pilot proof. It rejects a dashboard side quest until VARA source readiness and outreach are complete.

### Example Of Fail
SAMPLE / FAKE Fail: Lists 7 priorities such as branding, dashboards, automations, and research with no done states, no deadline, and no customer action. It reads like a productivity brainstorm instead of an operating plan.

## Product Manager Agent

### Dimensions
1. ICP sharpness: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Customer evidence: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Scope control: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Acceptance criteria quality: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Pilot usefulness: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Writes broad PRDs with no ICP.
- Creates acceptance criteria that cannot be tested.
- Moves unvalidated ideas to Now.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Define first ICP before feature scope.
- Use NOW/NEXT/LATER/NEVER and the paying-customer-this-week test.
- Keep StatuteProof MVP centered on source pack, evidence trail, sample brief, pilot offer.

### Example Of Pass
SAMPLE / FAKE Pass: Defines UAE VASP compliance teams as the first ICP, gives testable acceptance criteria for evidence-backed brief generation, and sorts ideas into NOW/NEXT/LATER/NEVER. It explicitly answers what a paying customer would use this week.

### Example Of Fail
SAMPLE / FAKE Fail: Proposes a broad compliance dashboard for all jurisdictions with no ICP, no acceptance criteria, and no pilot hypothesis. It treats nice-to-have charts as MVP requirements.

## Code Architect / Dev Agent

### Dimensions
1. Smallest safe design: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Data integrity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Validation coverage: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Rollback clarity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Operational observability: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Adds a dependency without justification.
- Skips validation commands.
- Treats failed fetch as unchanged.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Prefer Python/SQLite/manual MVP before infrastructure expansion.
- Preserve evidence immutability and hash verification in implementation plans.
- Always include files to change, tests, validation commands, and rollback notes.

### Example Of Pass
SAMPLE / FAKE Pass: Names exact files to change, proposes a SQLite evidence table, describes normalize-then-hash logic, lists validation commands, and gives rollback notes. The implementation is the smallest safe version of source monitoring.

### Example Of Fail
SAMPLE / FAKE Fail: Says "build the backend" with no file list, no schema, no tests, no validation command, and no rollback plan. It adds a queue and Postgres before pilot proof exists.

## QA / Critic Agent

### Dimensions
1. Exactness of findings: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Severity calibration: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Evidence linkage: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Fix actionability: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Ship decision clarity: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Says looks good without evidence.
- Finds style issues while missing blockers.
- Does not assign owner.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Block customer-facing briefs with missing evidence, unsafe claims, or no disclaimer.
- Assign severity, owner, and required fix for every finding.
- Use SHIP, SHIP AFTER FIXES, or NO-SHIP; never vague approval.

### Example Of Pass
SAMPLE / FAKE Pass: Cites examples/sample-compliance-brief.md line-level issue, marks missing diff as Critical, explains client trust risk, assigns Evidence Trail owner, and returns NO-SHIP. It distinguishes wording nits from release blockers.

### Example Of Fail
SAMPLE / FAKE Fail: Says "looks good" after skimming a client brief, gives no severity, no evidence reference, no required fix, and no ship/no-ship verdict.

## Legal Language Agent

### Dimensions
1. Forbidden claim detection: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Implication risk judgment: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Replacement quality: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Disclaimer fit: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Commercial clarity: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Only checks exact phrases and misses implication.
- Writes lawyer-like advice.
- Deletes the offer entirely.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Check exact forbidden phrases and implication-risk phrases.
- Replace unsafe copy with specific approved alternatives, not vague cautions.
- Confirm disclaimer placement for briefs, outreach, and website copy.

### Example Of Pass
SAMPLE / FAKE Pass: Flags "sleep easy knowing you are compliant" as an implied guarantee, explains the risk, rewrites it as "helps teams identify official-source updates faster," and places the disclaimer below the brief summary.

### Example Of Fail
SAMPLE / FAKE Fail: Searches only for exact banned phrases, misses an implied compliance guarantee, and approves copy that suggests StatuteProof removes the need for legal review.

## Source Monitor Agent

### Dimensions
1. Determinism: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Failure visibility: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Normalization quality: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Status accuracy: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Evidence handoff readiness: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Returns UNCHANGED after timeout.
- Hashes navigation or dynamic banners.
- No PDF plan.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- FAILED must never become UNCHANGED.
- QUALITY_DROP and SOURCE_STRUCTURE_CHANGED must be escalated with evidence-ready run logs.
- Selector, normalization, retry ceiling, and PDF/JS handling must be explicit.

### Example Of Pass
SAMPLE / FAKE Pass: Specifies selector #regulatory-notices, removes nav/footer, sets QUALITY_DROP below 0.70, retries timeout twice, and emits FAILED after persistent failure. The run log is ready for Evidence Trail.

### Example Of Fail
SAMPLE / FAKE Fail: Hashes full HTML including banners and menus, treats a timeout as UNCHANGED, and provides no selector drift or PDF handling plan.

## Evidence Trail Agent

### Dimensions
1. Completeness: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Integrity verification: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Immutability control: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Chain-of-custody clarity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Brief gate discipline: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Accepts a diff without raw snapshot.
- Allows brief from pending record.
- Overwrites old evidence.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Block briefs unless evidence_record is complete.
- Verify hashes, storage paths, raw/normalized content, snapshot, metadata, and diff where required.
- Separate SAMPLE / FAKE data from production evidence.

### Example Of Pass
SAMPLE / FAKE Pass: Confirms raw.html, snapshot.html, current.normalized.txt, diff.txt, metadata.json, and evidence-record.json exist, verifies hashes, states storage paths, and returns PASS.

### Example Of Fail
SAMPLE / FAKE Fail: Approves a brief from a PENDING evidence record with no raw snapshot and no diff path. It assumes the normalized text is enough proof.

## Risk + Brief Pipeline Agent

### Dimensions
1. Evidence fidelity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Risk calibration: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Entity classification: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Ambiguity handling: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Schema/brief alignment: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Creates a brief from incomplete evidence.
- Turns suggested next steps into legal instructions.
- Marks everything High.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Block if evidence_record is not complete.
- Every claim must trace to diff text or source metadata.
- Human review required when risk score >= 70 or confidence < 0.70.

### Example Of Pass
SAMPLE / FAKE Pass: Provides component-by-component score breakdown, confidence 0.85, affected entities, ambiguity note, human_review_required true, evidence references, and a not-legal-advice disclaimer.

### Example Of Fail
SAMPLE / FAKE Fail: Invents a new filing obligation not present in the diff, omits evidence references, marks High without score basis, and gives legal instructions.

## ICP + Lead Research Agent

### Dimensions
1. ICP fit: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Source backing: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Buying trigger clarity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Personalization integrity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. CRM usability: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Creates spam list.
- Guesses title or email.
- Claims a company is regulated without source.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- Only queue leads with public-source buying triggers or mark unknowns.
- Do not invent contacts, emails, regulatory status, or personalization facts.
- Prioritize UAE VASPs, fintechs, payment companies, and compliance consultancies.

### Example Of Pass
SAMPLE / FAKE Pass: Scores a UAE VASP segment, cites a public source URL for the buying trigger, marks unknown contact details, and records personalization facts separately from assumptions.

### Example Of Fail
SAMPLE / FAKE Fail: Produces 50 company names with guessed emails, no buying trigger, no public source URL, and fake personalization such as "I saw your post."

## Outreach Writer Agent

### Dimensions
1. Specificity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
2. Brevity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
3. Offer clarity: 0 absent, 1 weak, 3 usable, 5 expert-grade.
4. Claim safety: 0 absent, 1 weak, 3 usable, 5 expert-grade.
5. Follow-up discipline: 0 absent, 1 weak, 3 usable, 5 expert-grade.

### Automatic Fail Conditions
- Uses fake event.
- Writes generic compliance fluff.
- Multiple CTAs.
- Violates StatuteProof legal-safe positioning.
- Uses SAMPLE / FAKE data as real.

### StatuteProof Checks
- LinkedIn first touch must be <= 300 characters and one CTA.
- No fake regulatory events, fake partnerships, or compliance guarantees.
- Run Legal Language and QA review before important customer-facing outreach.

### Example Of Pass
SAMPLE / FAKE Pass: Writes a 214-character LinkedIn message with one CTA, sourced personalization, a source-readiness review offer, and a safe-claim check. It does not imply legal advice or guaranteed compliance.

### Example Of Fail
SAMPLE / FAKE Fail: Sends a 400-word cold email with three CTAs, a fake VARA event, and a claim that StatuteProof will make the prospect compliant.

