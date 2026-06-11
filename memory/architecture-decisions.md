# Architecture Decisions

## Purpose
Record durable operating memory for architecture decisions.

## Exact Entry Format
Date:
Project:
Entry type:
Evidence/source:
Decision or fact:
Assumptions:
Owner agent:
Review date:
Deletion/update rule:

## Sample Entry - SAMPLE / FAKE
Date: 2026-06-11
Project: StatuteProof
Entry type: SAMPLE / FAKE decision
Evidence/source: SAMPLE / FAKE local note
Decision or fact: Demonstrates the entry format only.
Assumptions: none
Owner agent: Chief of Staff Agent
Review date: 2026-07-11
Deletion/update rule: replace only when a confirmed newer decision exists.

## Update Cadence
Update after weekly review, customer call, source incident, evidence audit, outreach batch, product decision, or architecture decision.

## Owner Agent
Use `AGENT_ROUTER.md` to determine the owner; default owner is Chief of Staff for operating memory.

## Rules For Deleting/Updating Outdated Entries
Do not delete history silently. Add a dated superseded note unless the entry contains sensitive data that should not have been stored.
