# Before n8n Automation Checklist

## Purpose

Prevents automation from hiding monitoring failures or bypassing human review.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

03 Code Architect / Dev Agent

## Required Inputs

- Manual run logs
- Source specs
- Failure handling plan
- Credential plan
- Rollback plan

## Pass/Fail Checklist Items

- [ ] manual workflow ran successfully at least twice
- [ ] source specs stable with no structure changes in 7 days
- [ ] failure handling for FAILED is defined
- [ ] failure handling for QUALITY_DROP is defined
- [ ] credentials plan uses environment variables only
- [ ] alert routing is defined
- [ ] human review gate preserved for customer-facing output
- [ ] n8n tested on SAMPLE / FAKE data first
- [ ] rollback plan exists if automation breaks evidence pipeline
- [ ] logs include run_id and source_id
- [ ] automation does not send briefs directly to clients

## Red Flags

- Automation treats errors as unchanged
- Credential appears in workflow export
- No alert owner named

## Do-Not-Proceed Conditions

- Manual workflow not proven
- No failure handling plan

## Human Review Trigger

Founder review is required before connecting n8n to live sources or any customer-facing workflow.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

The workflow is ready for live VARA monitoring, but only one manual run has ever completed.

## Evidence To Attach For This Gate

- Artifact name for the before n8n automation review.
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
