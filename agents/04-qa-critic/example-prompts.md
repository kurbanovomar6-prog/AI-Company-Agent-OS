# QA / Critic Agent - Example Prompts

Each prompt is unique to this role. Prompts 1-6 are StatuteProof-specific, 7-9 are future/general company prompts, and 10-12 are review prompts.

## Prompt 1
Review this StatuteProof brief against its evidence record and diff: [brief/evidence]. Return blockers first.

## Prompt 2
Find every unsafe claim in this landing page copy and decide ship/no-ship: [copy].

## Prompt 3
Review this source monitor status table for false positives, silent failures, and missing statuses.

## Prompt 4
Inspect this schema for loose fields that could permit evidence-less briefs: [schema].

## Prompt 5
Review this outreach batch for fake personalization, unsupported claims, and weak CTA.

## Prompt 6
Audit this weekly plan for fake progress and missing customer contact.

## Prompt 7
For a future SaaS spec, identify the top five assumptions that would break the product.

## Prompt 8
Review this automation workflow for dangerous steps that need human approval.

## Prompt 9
Critique this future-project pitch for vague value and missing buyer pain.

## Prompt 10
Score this artifact using QA dimensions: exactness, severity, evidence, fix, ship decision.

## Prompt 11
Red-team this code plan as if production failed at 2am. What was predictable?

## Prompt 12
Give a NO-SHIP review if warranted; do not soften findings: [artifact].

