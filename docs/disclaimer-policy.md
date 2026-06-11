# Disclaimer Policy

## Purpose

StatuteProof requires strict, non-negotiable disclaimers in all external outputs because the product touches regulatory monitoring and compliance workflows.
A monitoring brief can be useful without becoming legal advice.
A disclaimer protects the boundary between evidence-backed monitoring support and professional legal or compliance judgment.
Disclaimers also prevent SAMPLE / FAKE examples from being mistaken for real regulatory updates.
The Legal Language Agent owns disclaimer adequacy, and the QA / Critic Agent confirms that the required disclaimer appears before shipping.

## Standard Full Disclaimer (7 Elements)

Element 1: This output is not legal advice.
Element 2: This output is not a substitute for qualified legal or compliance counsel.
Element 3: This output is based only on the official-source monitoring evidence provided in the linked evidence record.
Element 4: The user must verify the official source directly before relying on the output.
Element 5: Applicability depends on company-specific facts, license type, jurisdiction, products, controls, and regulatory status.
Element 6: Human review is required before relying on any High-risk, low-confidence, ambiguous, enforcement-related, or customer-facing update.
Element 7: SAMPLE / FAKE examples are training or QA artifacts and are not real regulatory updates.

## Short Outreach Disclaimer

StatuteProof provides official-source monitoring support and evidence-backed drafts, not legal advice.
Any regulatory update should be verified against the official source and reviewed by qualified counsel before reliance.

## Brief Footer Disclaimer

This brief is not legal advice and is not a substitute for qualified legal or compliance counsel.
It is based only on the linked official-source monitoring evidence record; verify the official source directly before relying on it.
Applicability depends on company-specific facts, license type, jurisdiction, and human review, especially for High-risk or ambiguous updates.

## Website Disclaimer

StatuteProof provides official-source regulatory monitoring support and evidence-backed compliance brief drafts for review.
It does not provide legal advice, certify compliance, imply regulator affiliation, or replace qualified legal or compliance counsel.
Unverified source candidates remain marked `VERIFY BEFORE PRODUCTION` until manually confirmed.

## Internal Draft Disclaimer

This artifact is SAMPLE / FAKE unless explicitly marked as production evidence.
It is used for workflow testing, QA, and training, and must not be sent to customers as a real regulatory update.

## When Disclaimer Is Mandatory

- Any customer-facing compliance brief.
- Any brief mentioning regulatory obligations, licensing, enforcement, penalties, deadlines, or affected entities.
- Any High-risk update.
- Any brief with confidence below 0.70.
- Any ambiguous update where applicability is unclear.
- Any website page describing monitoring, briefs, risk scoring, or compliance workflows.
- Any outreach message describing StatuteProof capabilities.
- Any pilot offer or proposal.
- Any SAMPLE / FAKE example shown outside internal testing.
- Any deck, one-pager, or sales document.
- Any report generated from an unverified source candidate.
- Any output where a reader could mistake monitoring support for legal advice.
- Any automation output before human review.
- Any prospect follow-up referencing a specific source or regulatory topic.

## Bad Disclaimer Examples

- "For information only." This is too vague and does not say the output is not legal advice.
- "Check with your lawyer if needed." This weakens the counsel boundary and makes review sound optional.
- "Based on AI analysis." This highlights the model instead of the official-source evidence and does not require source verification.
- "We are not responsible for errors." This is defensive and does not explain user verification duties or company-specific applicability.
- "This is not legal advice, but you should act immediately." This mixes a disclaimer with pressure and may imply a legal conclusion.

## Agent Responsibilities

| Agent | Disclaimer responsibility |
| --- | --- |
| Legal Language Agent | Drafts and approves disclaimer variants; checks legal-safe boundaries. |
| QA / Critic | Confirms the required variant appears in the artifact before SHIP. |
| Risk + Brief Pipeline | Inserts the full brief footer disclaimer and flags High-risk review needs. |
| Outreach Writer | Uses the short outreach disclaimer when capability claims could be misunderstood. |

## How To Add a New Disclaimer Variant

The Legal Language Agent drafts the new variant and states the exact use case.
The QA / Critic Agent reviews whether the variant preserves all required boundaries.
The founder approves the variant before it is used externally.
The approved variant is recorded in memory/decisions.md with date, owner, scope, and review date.
If the variant affects customer-facing briefs, docs/disclaimer-policy.md must be updated in the next documentation pass.
No agent may invent a shorter disclaimer during execution because it sounds cleaner.
