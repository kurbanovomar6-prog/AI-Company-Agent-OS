# AI Company Agent OS V3.1

A standalone, document-first operating system for running a solo AI company with 10 specialist AI agents. It is designed for Claude, ChatGPT, Claude Code, Cursor, Codex, GitHub Copilot, and later n8n orchestration without becoming a heavy runtime framework.

Current priority: StatuteProof, positioned as official-source regulatory monitoring with evidence-backed compliance briefs. It supports compliance review and is not legal advice.

## Start
1. Read `START_HERE.md`.
2. Use `AGENT_ROUTER.md` to select agent/workflow.
3. Use canonical workflows in `workflows/`.
4. Validate with `tools/validate_agent_os.py`.

## Core Rule
No evidence, no brief. No unsafe claims. No 11th active agent.

## Active Agents
See `AGENT_CATALOG.md` and `.claude/agents/` exports for the exact 10-agent roster.

## Current Capabilities
- Role-specific agent prompts and SOPs.
- Agent router and scorecards.
- Claude Code subagent exports.
- GitHub/Copilot instructions.
- Golden-task evals and rubrics.
- Python standard-library validation tools.
- Strict JSON schemas and SAMPLE / FAKE examples.
## V3.1 Quick Start
- Start with `docs/statuteproof-mvp-plan.md` to understand the current StatuteProof execution plan.
- Use `workflows/03-statuteproof-monitoring-to-brief.md` for the evidence-first monitoring-to-brief runbook.
- Use `docs/risk-scoring-guide.md` before drafting or reviewing any risk brief.
- Use `.claude/skills/` for the three project-local skills: evidence-audit, risk-brief-review, and weekly-founder-plan.
- Run `python3 tools/validate_agent_os.py` and `python3 tools/scan_for_placeholder_content.py` after structural or content changes.
