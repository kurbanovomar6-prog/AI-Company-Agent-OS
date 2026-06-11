# Before Sending Client Brief Checklist

## Purpose

Prevents unsafe, unsupported, or unreviewed compliance briefs from being sent to a client.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

04 QA / Critic Agent

## Required Inputs

- Final brief draft
- Evidence record
- Risk score and confidence
- Legal Language decision
- Founder review note if required

## Pass/Fail Checklist Items

- [ ] evidence_record_status is complete
- [ ] risk score >= 70 has human review
- [ ] confidence < 0.70 has human review
- [ ] Legal Language Agent approved
- [ ] QA returned SHIP
- [ ] all 7 disclaimer elements are present
- [ ] no forbidden phrases appear as product claims
- [ ] no regulator affiliation is implied
- [ ] no compliance guarantee appears
- [ ] affected entities come from source text
- [ ] diff excerpt is stored and not retyped from memory
- [ ] SAMPLE / FAKE label removed only for verified production evidence

## Red Flags

- High-risk brief lacks founder approval
- Disclaimer footer is shortened
- Affected entities are broader than source text

## Do-Not-Proceed Conditions

- No human review on High-risk
- QA returned NO-SHIP

## Human Review Trigger

Founder review is required for High-risk, low-confidence, ambiguous, enforcement-related, or first client delivery briefs.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

A brief with risk score 76 is ready to send, but the founder review field is blank.

## Evidence To Attach For This Gate

- Artifact name for the before sending client brief review.
- Artifact path, lead ID, evidence_record_id, or source_id as applicable.
- Owner agent name.
- Review date.
- Prior reviewer decision if one exists.
- Link or path to the source material used by the reviewer.
- List of fixes already completed before this checklist.
- List of unresolved items after this checklist.
- Human review note if the trigger fired.
- Final next action and next owner.

## Reviewer Notes

The reviewer should mark each item deliberately rather than treating the checklist as a formality.
If a required input is unavailable, the decision should be FAIL unless the checklist explicitly allows a PASS AFTER FIXES decision.
If an item is not applicable, the reviewer must write why it is not applicable in Notes.
The final approval field is invalid without reviewer name and date.
