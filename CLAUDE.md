# CLAUDE.md

This is the standalone AI Company Agent OS for a solo founder. Current priority: StatuteProof, an official-source regulatory monitoring and compliance intelligence product.

## Active Agents
Exactly 10 active agents exist under `agents/`: Chief of Staff, Product Manager, Code Architect / Dev, QA / Critic, Legal Language, Source Monitor, Evidence Trail, Risk + Brief Pipeline, ICP + Lead Research, Outreach Writer. Do not add an 11th active agent.

## Editing Rules
- Read relevant files before editing.
- Keep the system document-first and lightweight.
- Do not add runtime frameworks, CrewAI, AutoGen, LangChain, swarm logic, or dependencies.
- Do not create production infrastructure unless explicitly requested.
- Do not store secrets or create `.env` files.
- Preserve StatuteProof positioning: official-source regulatory monitoring with evidence-backed compliance briefs.
- Do not make fake legal claims, fake regulator claims, fake events, or fake personalization.

## Claude Code Subagents
Project-local exports live in `.claude/agents/`. They are not installed automatically. Review them before manually copying into a Claude Code agent directory.

## Validation
Run:
```bash
python3 tools/validate_agent_os.py
python3 tools/check_agent_uniqueness.py
python3 tools/validate_json_files.py
python3 tools/scan_for_forbidden_claims.py
python3 tools/scan_for_secrets.py
```

## Changelog
Update `CHANGELOG.md` for any structural, schema, agent, workflow, eval, or tool change.

## Avoiding Duplicate Templates
Agent files must keep role-specific judgment and examples. If two agents sound interchangeable, rewrite them.
