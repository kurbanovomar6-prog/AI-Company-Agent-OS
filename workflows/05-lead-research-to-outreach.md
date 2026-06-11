# Workflow 05 — Lead Research to Outreach

## Purpose

Move public-source ICP research into reviewed, safe, one-CTA outreach without invented personalization.
This workflow is operated by the founder through the named agents.
It is not an automation runtime and does not create new active agents.
Every output must preserve StatuteProof as official-source monitoring with evidence-backed compliance briefs.
SAMPLE / FAKE data must remain clearly labeled when used.

## When To Use

Use when the weekly plan includes prospect research or first outreach for StatuteProof.
Use this only when the required inputs are available or the first step is to identify missing inputs.
Do not use it for unrelated projects during StatuteProof execution blocks.

## Required Inputs

- ICP definition
- Target segment
- Lead count 5-20
- Allowed public sources
- Channel limit
- Approved positioning lines

## Agents Involved

- 09 ICP + Lead Research Agent
- 10 Outreach Writer Agent
- 05 Legal Language Agent
- 04 QA / Critic Agent
- Founder approval

## Step-by-Step Procedure

1. ICP + Lead Research researches 5-20 prospects from public sources only.
2. Each lead record includes company name.
3. Each lead record includes ICP fit score.
4. Each lead record includes buying trigger from public source URL.
5. Each lead record lists contact titles found.
6. If contact details are not public, record contact details unknown.
7. Lead scoring assigns Tier 1, Tier 2, or Tier 3.
8. Tiering considers regulatory exposure and compliance capacity.
9. Only Tier 1 and Tier 2 proceed to Outreach Writer.
10. Outreach Writer drafts one message per approved lead.
11. Each message includes exactly one CTA.
12. Each message stays within channel limit.
13. Each message ties personalization to the sourced trigger.
14. Legal Language reviews every message.
15. QA / Critic reviews every message.
16. Founder approves the batch before sending.

## Handoff Format

```markdown
From agent: 09 ICP + Lead Research Agent
To agent: 10 Outreach Writer Agent
Lead: SAMPLE / FAKE GulfPay FZ-LLC
Tier: 1
Trigger URL: VERIFY BEFORE PRODUCTION public licensing announcement
Contact title: Head of Compliance
Restriction: no invented email address
Required next action: draft one LinkedIn message under channel limit
```

## Stop Conditions

- No verifiable buying trigger.
- Message exceeds character limit.
- Message has more than one CTA.
- Forbidden claim appears.
- Regulatory event is invented.
- Founder has not approved batch.

## Output Format

Lead records, outreach drafts, Legal Language decisions, QA decisions, and founder batch approval field.

## Example Run using SAMPLE / FAKE Data

SAMPLE / FAKE lead has a public source showing UAE expansion. Outreach draft asks for a 15-minute review of monitoring workflow pain. Legal Language removes a strong claim. QA approves after CTA count is one.

## Memory Updates

Update memory/icp-leads.md with lead tier, trigger URL, message status, review status, sent date, reply, and objection. Update memory/decisions.md if founder changes ICP scope.

## Validation Checklist

- Lead has public trigger URL.
- Only Tier 1 or 2 proceed.
- No invented contact data.
- One CTA only.
- Channel limit met.
- Legal Language reviewed.
- QA reviewed.
- Founder approved batch.

## Lead Record Evidence Detail

- Store the public trigger URL in the lead record before drafting a message.
- Store the ICP tier and the reason for that tier separately.
- Store contact title as a role category, not an invented personal detail.
- Mark missing contact details as unknown instead of filling gaps from assumption.
- Record why a Tier 3 lead was stopped so it is not reintroduced later.
- Keep the reviewed message attached to the lead record for reply tracking.
- If the trigger URL later fails, pause follow-up until the trigger is reverified.
- If a prospect replies with a new pain point, update memory/icp-leads.md before drafting follow-up.
