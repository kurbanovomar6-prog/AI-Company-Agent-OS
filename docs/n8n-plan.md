# n8n Plan

## Purpose

This plan defines when n8n may be introduced for StatuteProof and what must remain human-reviewed.
The first MVP is manual-first because automation can hide source failures, bad selectors, missing evidence, and unsafe briefs.

## Automation Gate

n8n must not start until the manual monitoring workflow runs successfully twice.
A successful manual run includes fetch, normalize, hash, compare, diff when changed, evidence record creation, and Evidence Trail review.
Both manual runs must have complete logs.
A failed run is useful evidence but does not count as a successful automation prerequisite.

## Candidate Automations

Scheduled fetches for verified source specs.
Run log creation after source fetch.
Notification when run_status is FAILED.
Notification when run_status is QUALITY_DROP.
Notification when run_status is SOURCE_STRUCTURE_CHANGED.
Creation of a draft evidence folder from a validated run.
Internal reminder when a weekly source check is overdue.
Copying reviewed artifacts into an archive folder.

## Processes Not To Automate Without Human Review

Customer-facing brief delivery.
High-risk risk score approval.
Low-confidence brief approval.
Legal-language approval.
Source URL verification.
Affected entity interpretation.
Outreach sending to important prospects.
Any decision that could be mistaken for legal advice.

## Recommended Sequence

First automation: run a scheduled SAMPLE / FAKE monitoring workflow against test content.
Second automation: run a verified source fetch and log status without customer-facing output.
Third automation: create internal alerts for FAILED, QUALITY_DROP, and SOURCE_STRUCTURE_CHANGED.
Fourth automation: prepare draft evidence folders for Evidence Trail review.
Only after those steps should brief drafting be queued automatically, and it must still stop for review.

## Failure Handling

Every automation failure must produce a FAILED status or explicit error log.
No failure may be silent.
Human alerting must include source_id, run_id, timestamp, failing step, and suggested next check.
A failed fetch must never be converted to UNCHANGED.
A selector quality drop must pause downstream brief creation.
Retry counts and timeouts must match the source spec.

## Credentials

Credentials must use environment variables only.
No credential may be hardcoded in a workflow export, documentation file, or script.
No `.env` file belongs in this Agent OS folder.
Production secrets must be stored outside the repository and injected by the deployment environment.
The founder must review credential handling before live sources are connected.

## When To Use Cron Instead

Use cron if the task is a simple scheduled Python command with file output.
Use cron if n8n adds more operational surface than value.
Use cron if there are no branching approvals, no integrations, and no visual workflow benefit.
Use n8n only when routing, alerting, or multi-step visibility materially improves operations.

## Testing Before Live Sources

Run against SAMPLE / FAKE HTML or PDF fixtures first.
Confirm the output folder uses the evidence path convention.
Confirm failure status is logged when the fixture is missing.
Confirm QUALITY_DROP is triggered when content is intentionally reduced.
Confirm human review gates still stop customer-facing outputs.
Confirm logs are readable by the founder without opening n8n internals.
