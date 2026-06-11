# Evidence Record Audit Checklist

## Purpose

Prevents incomplete or non-reproducible evidence records from supporting briefs.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

07 Evidence Trail Agent

## Required Inputs

- Declared storage path
- run_id and source_id
- raw and normalized files
- metadata.json
- evidence_record.json

## Pass/Fail Checklist Items

- [ ] raw.html is present at declared path
- [ ] current.normalized.txt is present
- [ ] current_hash is correct for normalized text
- [ ] diff.txt is present if run_status is CHANGED
- [ ] previous.normalized.txt is present if CHANGED
- [ ] metadata.json is present
- [ ] evidence_record.json validates against schema
- [ ] storage path matches evidence/{regulator_slug}/{source_id}/{run_id}/
- [ ] evidence_record_status is complete, not pending
- [ ] run_id is unique
- [ ] official_url is present or source candidate is marked VERIFY BEFORE PRODUCTION

## Red Flags

- Hash mismatch
- Declared path differs from actual folder
- CHANGED record has no diff file

## Do-Not-Proceed Conditions

- evidence_record_status is pending
- raw snapshot missing

## Human Review Trigger

Founder review is required if the record supports a High-risk brief, uses an unverified source candidate, or requires a storage exception.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

SAMPLE / FAKE ER-014 is marked complete, but raw.html is missing from the declared evidence folder.

## Evidence To Attach For This Gate

- Artifact name for the evidence record audit review.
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
