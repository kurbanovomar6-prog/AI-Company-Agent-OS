# Before GitHub Commit Checklist

## Purpose

Prevents committing invalid structure, secrets, unsafe claims, or unintended files.
This gate must be completed before the artifact advances.
A failed item blocks the next step until fixed or explicitly reviewed by the founder.

## Owner Agent

03 Code Architect / Dev Agent

## Required Inputs

- Changed file list
- Validation outputs
- Staged files
- CHANGELOG.md entry
- Commit message

## Pass/Fail Checklist Items

- [ ] validate_agent_os.py passes
- [ ] scan_for_forbidden_claims.py passes
- [ ] scan_for_secrets.py passes
- [ ] scan_for_placeholder_content.py passes
- [ ] no .env file is staged
- [ ] no API key or token is staged
- [ ] CHANGELOG.md is updated
- [ ] no 11th agent exists
- [ ] no runtime framework was added
- [ ] commit message follows type(scope): description
- [ ] staged files are only intended scope
- [ ] protected files were not edited unless explicitly allowed

## Red Flags

- Unexpected protected file staged
- Validation output is old
- Commit includes backup folder

## Do-Not-Proceed Conditions

- Any validation script fails
- Secret found in staged files

## Human Review Trigger

Founder review is required for schema changes, agent roster changes, or any commit touching protected strong layers.

## Final Approval Field

Reviewer:
Date:
Decision: PASS / PASS AFTER FIXES / FAIL
Notes:

## Example Failure

The staged set includes docs changes plus a local .env file.

## Evidence To Attach For This Gate

- Artifact name for the before github commit review.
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
