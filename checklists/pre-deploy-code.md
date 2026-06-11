# Pre-Deploy Code Checklist

## Purpose

Prevents code deployment that breaks evidence integrity, leaks secrets, or lacks rollback.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

03 Code Architect / Dev Agent

## Required Inputs

- Test results
- Validation outputs
- Changed files
- Rollback procedure
- Logging plan

## Pass/Fail Checklist Items

- [ ] tests exist and pass
- [ ] validate_agent_os.py passes
- [ ] scan_for_secrets.py passes
- [ ] no hardcoded credentials
- [ ] schema-breaking changes reviewed by Code Architect and QA
- [ ] rollback procedure documented and tested
- [ ] CHANGELOG updated
- [ ] evidence records will not be mutated
- [ ] logging added for new operations
- [ ] monitoring alert for new failure modes
- [ ] deployment target documented
- [ ] secret handling reviewed

## Red Flags

- New operation has no logs
- Rollback only says revert later
- Migration mutates old evidence

## Do-Not-Proceed Conditions

- Tests fail
- Secret found in code

## Human Review Trigger

Founder review is required for evidence storage changes, schema changes, live monitoring changes, or deployment credential changes.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

A new monitoring script writes over evidence_record.json in place and has no rollback procedure.

## Evidence To Attach For This Gate

- Artifact name for the pre deploy code review.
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
