# Source Spec Review Checklist

## Purpose

Prevents unverified or fragile source specs from entering monitoring.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

06 Source Monitor Agent

## Required Inputs

- Draft source spec
- Official source candidate
- Selector test result
- Run status mapping
- Storage path

## Pass/Fail Checklist Items

- [ ] official_url verified as directly hosted by regulator or marked VERIFY BEFORE PRODUCTION
- [ ] content_type classified as HTML, JS, PDF, or listing
- [ ] content selector specified and tested
- [ ] quality_drop threshold defined
- [ ] retry_count defined
- [ ] timeout defined
- [ ] FAILED vs UNCHANGED distinction written in spec
- [ ] PDF or JS handling plan exists if applicable
- [ ] run_status mapping complete for all 6 statuses
- [ ] storage path confirmed
- [ ] Source Monitor Agent reviewed
- [ ] Evidence Trail can identify required files

## Red Flags

- Official URL is a search result
- Selector points to whole page
- No plan for PDF-only source

## Do-Not-Proceed Conditions

- official_url not verified
- No content selector specified

## Human Review Trigger

Founder review is required before a source candidate becomes production monitored.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

A source spec lists a regulator homepage but no selector for the monitored content area.

## Evidence To Attach For This Gate

- Artifact name for the source spec review review.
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
