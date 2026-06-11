# AGENTS.md

Tool-agnostic instruction file for Codex, Cursor, GitHub Copilot, Claude Code, and other coding assistants.

## What This Folder Is
A standalone document-first Agent OS, not a runtime framework. Keep it separate from project repos.

## Non-Negotiables
- Exactly 10 active agents under `agents/`.
- Each active agent folder has exactly four core files.
- No extra active agents.
- No secrets, `.env`, API keys, tokens, or credentials.
- No broad framework, swarm runtime, CrewAI, AutoGen, LangChain, or new dependencies.
- StatuteProof positioning must remain legal-safe.

## Before Editing
Read the relevant agent, workflow, schema, and checklist. For large changes, write an audit note first. Keep changes scoped and update `CHANGELOG.md`.

## Validation Commands
```bash
python3 tools/validate_agent_os.py
python3 tools/check_agent_uniqueness.py
python3 tools/validate_json_files.py
python3 tools/scan_for_forbidden_claims.py
python3 tools/scan_for_secrets.py
```
