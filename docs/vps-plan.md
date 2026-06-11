# VPS Plan

## Purpose

The VPS is a deployment target for scheduled monitoring after manual proof.
It is not needed for Week 1 if local manual runs are still being validated.
The VPS becomes useful when verified source specs need scheduled checks, durable logs, and evidence storage outside a laptop.

## Minimum Requirements

Linux server with a maintained LTS distribution.
Python 3.11 or newer unless project scripts specify otherwise.
At least 20 GB disk for early evidence snapshots and logs.
Cron installed and enabled.
SSH key access for the founder.
Basic firewall allowing SSH and only required services.
No web dashboard exposed until authentication and user need are proven.

## Deployment Steps

Provision VPS from a trusted provider.
Create a non-root deployment user.
Install Python and system packages required by current scripts.
Copy the Agent OS or monitoring project files without secrets.
Configure environment variables outside the repository.
Create evidence and log directories.
Run validation scripts locally before copying.
Run a SAMPLE / FAKE monitoring test on the VPS.
Run one verified-source dry run only after source URLs are manually confirmed.
Document the deployment decision in memory/decisions.md.

## Scheduled Monitoring

Cron format example:

```cron
15 6 * * * cd /opt/statuteproof && /usr/bin/python3 run.py monitor --source SOURCE_ID >> /var/log/statuteproof/monitor.log 2>&1
```

Each job must name the working directory, Python binary, command, source_id, and log path.
Cron jobs must not write secrets into command strings.
Cron output must go to a reviewed log file.

## Log Management

Primary log path: `/var/log/statuteproof/`.
Run-specific logs may also be stored under the evidence run folder.
Rotate logs using logrotate or a simple retention rule approved by the founder.
Review FAILED, QUALITY_DROP, SOURCE_STRUCTURE_CHANGED, and traceback lines daily during pilot.
Never delete logs needed to explain an evidence record.

## Evidence Storage

VPS evidence path convention mirrors the Agent OS spec:

`/opt/statuteproof/evidence/{regulator_slug}/{source_id}/{run_id}/`

Each run folder should contain raw snapshot, normalized text, metadata, diff when changed, and evidence record JSON.
Evidence records should be append-only once marked complete.
Corrections should create a new record or correction note, not silently mutate history.

## What Goes on VPS

Verified source specs.
Monitoring scripts.
Scheduled run configuration.
Evidence output folders.
Operational logs.
Validator scripts needed for deployment confidence.

## What Stays Local

Draft strategy documents.
Unapproved outreach drafts.
Private prospect notes unless explicitly needed.
Backups of the whole Agent OS.
Experimental source candidates not ready for scheduled checks.
Any credentials file.

## Upgrade Trigger

Replace the VPS approach when source count, runtime, concurrent jobs, storage volume, or customer access requirements exceed cron simplicity.
Move to managed storage when evidence volume or backup requirements become material.
Move to a proper application host only after a customer-facing dashboard is validated.
Do not upgrade infrastructure to avoid proving the manual monitoring workflow.

## Security Rules

No secrets in code.
Use SSH keys, not passwords.
Disable root SSH login where possible.
Use a firewall with only required ports open.
Patch the OS regularly.
Use environment variables or a managed secret store for credentials.
Keep backups separate from the live VPS.
Review logs for accidental secret exposure after new scripts are deployed.
