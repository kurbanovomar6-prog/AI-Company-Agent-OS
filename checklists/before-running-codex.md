# Before Running Codex Checklist

## Purpose

Prevents starting a repair pass without backup, scope control, validation baseline, and rollback path.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

01 Chief of Staff Agent

## Required Inputs

- Target task prompt
- Do-not-edit list
- Backup path
- Validation baseline
- Target file list

## Pass/Fail Checklist Items

- [ ] backup created and verified
- [ ] CHANGELOG updated with what Codex will do or planned update noted
- [ ] do-not-edit list reviewed
- [ ] validate_agent_os.py passes before Codex starts
- [ ] no secrets in working directory
- [ ] all target paths verified to exist
- [ ] minimum line counts noted for each target
- [ ] scan_for_placeholder_content.py will run after Codex finishes
- [ ] rollback plan confirmed
- [ ] checklist filenames verified before editing
- [ ] protected agent files excluded from target list

## Red Flags

- Backup path not checked
- Target file name invented
- Minimum line count unknown

## Do-Not-Proceed Conditions

- No backup
- Validation scripts fail before run

## Human Review Trigger

Founder review is required when the prompt asks to edit protected files or add new agents, frameworks, or dependencies.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

Codex is asked to edit a checklist named client-brief-human-review.md, but that file does not exist.

## Evidence To Attach For This Gate

- Artifact name for the before running codex review.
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
