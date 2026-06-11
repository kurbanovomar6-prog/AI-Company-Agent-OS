# V2 Audit Report

## Folder Verification
- Target folder exists: `/Users/kurbnovomar/AI-Company-Agent-OS`
- Standalone status: verified directly under `/Users/kurbnovomar`, not inside `polymarket-weather-bot`, StatuteProof, or another project repo.
- Backup created before edits: `/Users/kurbnovomar/AI-Company-Agent-OS_BACKUP_V2_2026-06-11_0217`

## Reference Archives
- `ruflo-main.zip` found at `/Users/kurbnovomar/Downloads/ruflo-main.zip`
- `agency-agents-main.zip` found at `/Users/kurbnovomar/Downloads/agency-agents-main.zip`
- Extracted copies created under `.reference_v2_extracts/`
- Initial inspection included Ruflo `AGENTS.md`, Ruflo README/workflow inventory, Agency Agents README, handoff templates, strategy/runbook inventory, and minimal-change engineering agent sample.

## Initial Structure
- Active file count before V2 edits, excluding reference extract directories: 143.
- Active agent folders: exactly 10.
- Each active agent currently has the required 4 core files.
- Root `CLAUDE.md`, `AGENT_ROUTER.md`, `AGENT_SCORECARDS.md`, evals, tools, Claude subagent exports, and GitHub instruction pack are missing.
- Numbered workflows and unnumbered legacy workflows both exist in `workflows/`, creating competing active paths.

## Issues Found
1. Agent system prompts are highly templated. A SequenceMatcher scan found many pairs above 0.92 similarity; V2 target is below 0.82.
2. Operating playbooks are too uniform and read like generalized process templates rather than role-specific SOPs.
3. Example prompts repeat the same sentence structure across agents and are not sufficiently role-specific.
4. Quality checklists share generic pass/fail language and lack role-specific scorecards.
5. Schemas parse as JSON but are too loose for professional structured outputs.
6. There is no eval system with golden tasks, expected output criteria, regression checks, or rubrics.
7. There are no Claude Code subagent export files.
8. There is no root `CLAUDE.md`.
9. There is no GitHub/Copilot customization pack.
10. There are no validation scripts in `tools/`.
11. Reference audit is V1-quality and must be expanded for V2 inspection and attribution.

## Templating / Duplication Analysis
- Current system prompts share the same section text, same guardrail paragraph, same StatuteProof mode paragraph, and similar failure modes.
- The highest detected similarities exceed 0.94.
- Strict gate: rewrite every agent prompt with different professional identity, tradeoff logic, outputs, failure modes, and examples.

## Workflow Duplication Analysis
- Canonical numbered files exist: `01-` through `09-`.
- Legacy duplicates remain active: `weekly-planning.md`, `daily-command-center.md`, `monitoring-to-brief.md`, `evidence-first-brief.md`, `lead-to-outreach.md`, `code-review.md`, `landing-page-review.md`, `discovery-call.md`, `human-review-gate.md`.
- Strict fix: merge useful content into numbered workflows and move legacy workflows into `workflows/archive/legacy-workflows/`.

## Schema Weakness Analysis
- Schemas need `title`, `description`, stricter `required`, `additionalProperties: false`, `format: date-time`, `format: uri`, SHA-256 patterns, enums, review/human-gate fields, and nested integrity structures.
- Examples must be updated to match the stricter schemas and remain explicitly `SAMPLE / FAKE`.

## Prompt Quality Analysis
- Prompt files are structured but still rely on broad placeholders.
- V2 requires exact prompt blocks with real input templates: Project, Objective, Audience, Evidence available, Constraints, Deadline, Output needed, Review gate.
- Each prompt file needs a good example, bad example, quality checks, and handoff target.

## Missing Claude Code / GitHub Readiness
- Missing `.claude/agents/*.md` exports.
- Missing `.claude/README.md`.
- Missing root `CLAUDE.md`.
- Missing `.github/copilot-instructions.md` and path-specific `.github/instructions/*.instructions.md`.

## Planned Fixes
- Rewrite all 40 active agent core files with role-specific system prompts, SOPs, examples, and scored quality checklists.
- Add `CLAUDE.md`, `AGENT_ROUTER.md`, and `AGENT_SCORECARDS.md`.
- Add `.claude/agents/` exports for exactly the same 10 active agents.
- Add GitHub/Copilot instruction files.
- Archive legacy unnumbered workflows and make numbered workflows canonical.
- Strengthen all schemas and matching examples.
- Add `evals/` golden tasks, rubrics, and regression checklist.
- Add `tools/` Python standard-library validation and packaging scripts.
- Improve docs, prompts, checklists, and memory files to meet V2 operational standards.
- Update `REFERENCE_AUDIT.md`, `THIRD_PARTY_INSPIRATION.md`, and `CHANGELOG.md`.
- Run all requested validation commands and create `V2_FINAL_REPORT.md`.
