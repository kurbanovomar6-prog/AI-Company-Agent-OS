# START HERE

## First Move
Open `AGENT_ROUTER.md`. Pick the task type, then run the matching canonical workflow in `workflows/`.

## Today If You Are Unsure
Run `workflows/02-daily-founder-command-center.md` with the Chief of Staff Agent.

## StatuteProof Default Pipeline
Source Monitor -> Evidence Trail -> Risk + Brief Pipeline -> Legal Language -> QA / Critic -> human review if needed.

## Code Work
Product Manager defines the user story. Code Architect / Dev writes the smallest safe implementation plan. QA / Critic reviews. Run validation scripts.

## Sales Work
ICP + Lead Research qualifies leads. Outreach Writer writes messages. Legal Language reviews claims. QA / Critic makes the batch decision.

## Do Not Automate Yet
Do not auto-send legal-sensitive briefs, high-risk updates, or important-prospect outreach. Do not add frameworks or dependencies.
## V3.1 Quick Start
- Start with `docs/statuteproof-mvp-plan.md` to understand the current StatuteProof execution plan.
- Use `workflows/03-statuteproof-monitoring-to-brief.md` for the evidence-first monitoring-to-brief runbook.
- Use `docs/risk-scoring-guide.md` before drafting or reviewing any risk brief.
- Use `.claude/skills/` for the three project-local skills: evidence-audit, risk-brief-review, and weekly-founder-plan.
- Run `python3 tools/validate_agent_os.py` and `python3 tools/scan_for_placeholder_content.py` after structural or content changes.
After V3.1, stop improving Agent OS and start StatuteProof Week 1 unless validation fails.
