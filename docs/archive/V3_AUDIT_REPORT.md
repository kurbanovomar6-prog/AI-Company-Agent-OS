# V3 Audit Report

## 1. Folder Verification
- Target path verified: `/Users/kurbnovomar/AI-Company-Agent-OS`
- Standalone status: verified under `/Users/kurbnovomar`, not inside `polymarket-weather-bot` or another project repo.
- Active agent roster before V3: exactly 10 active folders under `agents/`.
- Reference archives found:
  - `/Users/kurbnovomar/Downloads/ruflo-main.zip`
  - `/Users/kurbnovomar/Downloads/agency-agents-main.zip`

## 2. Backup Path Confirmed
- Backup created before content edits: `/Users/kurbnovomar/AI-Company-Agent-OS_BACKUP_V3_2026-06-11_0329`
- Previous backups were not deleted.

## 3. Files Inspected With Actual Line Counts
| File | Current Lines | Template / Weakness | Planned Fix |
|---|---:|---|---|
| `docs/risk-scoring-guide.md` | 32 | Empty template | Rewrite to 150+ lines with 12-row scoring table, formula, human review logic, worked SAMPLE / FAKE example |
| `docs/evidence-record-spec.md` | 32 | Empty template | Rewrite to 120+ lines with storage path convention, field table, immutability, failure modes |
| `docs/source-monitor-spec-guide.md` | 32 | Empty template | Rewrite to 130+ lines with source types, decision tree, normalization, all 6 statuses |
| `docs/statuteproof-mvp-plan.md` | 32 | Empty template | Rewrite to 100+ lines with 4-week MVP breakdown |
| `docs/icp-definition.md` | 32 | Empty template | Rewrite to 80+ lines with ICPs, 10+ disqualifiers, score model |
| `docs/outreach-strategy.md` | 32 | Empty template | Rewrite to 80+ lines with 3 offers, channel limits, 6 angles, objections |
| `docs/legal-safety-system.md` | 32 | Empty template | Rewrite to 80+ lines with boundary, full disclaimer, examples, review triggers |
| `docs/forbidden-phrases-reference.md` | 32 | Empty template | Rewrite to 50+ lines with 17+ table rows and actual replacements |
| `docs/vara-regulatory-context.md` | 32 | Empty template | Rewrite to 60+ lines, no invented URLs, VERIFY BEFORE PRODUCTION |
| `docs/cbuae-regulatory-context.md` | 32 | Empty template | Rewrite to 60+ lines, no invented URLs, VERIFY BEFORE PRODUCTION |
| `docs/tech-stack.md` | 32 | Empty template | Rewrite to 60+ lines with known stack and exclusions |
| `docs/dfsa-regulatory-context.md` | missing | Missing | Create 30+ line cautious stub |
| `docs/adgm-fsra-regulatory-context.md` | missing | Missing | Create 30+ line cautious stub |
| `examples/sample-compliance-brief.md` | 3 | Placeholder | Rewrite to 100+ lines with full SAMPLE / FAKE brief |
| `examples/sample-outreach-messages.md` | 3 | Placeholder | Rewrite to 60+ lines with 4 complete messages |
| `AGENT_SCORECARDS.md` | 273 | Repeated pass/fail examples and generic checks | Replace with agent-specific pass/fail examples and StatuteProof checks |
| `evals/golden-tasks/*.md` | 36 each | Placeholder tasks | Rewrite all 10 to 80+ lines each with 5 complete adversarial tasks |
| `evals/expected-output-rubrics/*.md` | 3 each | 1-2 sentence rubrics | Rewrite all 5 to 60+ lines each |
| `workflows/03-statuteproof-monitoring-to-brief.md` | 83 | Structure present but operationally thin | Rewrite as full runbook with stop conditions, matrix, example run |
| `.github/copilot-instructions.md` | 12 | Too short | Rewrite to 50-80 lines with full rules |
| `.github/instructions/*.instructions.md` | 3 each | Too short | Expand each to 10-20 lines |
| `.claude/skills/` | missing | Missing | Create exactly 3 skill folders with complete `SKILL.md` files |
| `tools/build_claude_subagent_exports.py` | 2 | Placeholder | Replace with sync checker |
| `tools/validate_agent_os.py` | 34 | V2 date bug and missing V3 checks | Update changelog check and add content checks |
| `tools/scan_for_placeholder_content.py` | missing | Missing | Create placeholder detector |
| `README.md` | 26 | Needs V3 Quick Start | Light update only |
| `START_HERE.md` | 19 | Needs V3 Quick Start | Light update only |
| `CHANGELOG.md` | 17 | Needs V3 section | Add V3 section |
| `agents/08-risk-brief-pipeline/system-prompt.md` | 85 | Needs one targeted doc reference | Minimal addition only |
| `agents/07-evidence-trail/system-prompt.md` | 88 | Needs one targeted storage path line | Minimal addition only |
| `agents/06-source-monitor/system-prompt.md` | 91 | Needs one targeted source guide line | Minimal addition only |
| `agents/05-legal-language/system-prompt.md` | 85 | Needs one targeted forbidden phrase reference line | Minimal addition only |
| `agents/10-outreach-writer/system-prompt.md` | 88 | Needs one targeted outreach example line | Minimal addition only |
| `agents/*/operating-playbook.md` | 83-86 each | Good/bad examples still boilerplate | Replace good/bad examples with role-specific SAMPLE / FAKE output |

## 4. Do-Not-Touch List — Already Strong
- Do not rewrite the 10 agent system prompts except for the 5 targeted additions listed above.
- Do not change the active agent roster or folder names.
- Do not create runtime orchestration.
- Do not install dependencies.
- Do not weaken `AGENT_ROUTER.md`, which is already structurally useful.
- Do not delete prior backups or reference archives.

## 5. Priority Fix List
1. Replace empty template docs with complete StatuteProof operating content.
2. Replace placeholder examples with complete SAMPLE / FAKE brief and outreach messages.
3. Replace placeholder evals and rubrics with adversarial tests and scoring anchors.
4. Repair `AGENT_SCORECARDS.md` so each agent has distinct examples and checks.
5. Add `.claude/skills/` with exactly 3 complete skills.
6. Expand GitHub/Copilot instructions.
7. Rewrite workflow 03 as an operational runbook.
8. Add placeholder-content scanner and strengthen validation.
9. Archive root audit reports into `docs/archive/`.
10. Update CHANGELOG, README, START_HERE, and V3 final report.

## 6. Minimum Content Checklist
- `docs/risk-scoring-guide.md`: will exceed 150 lines and include 12+ row scoring table.
- `docs/evidence-record-spec.md`: will exceed 120 lines and include canonical `evidence/` storage path section.
- `docs/source-monitor-spec-guide.md`: will exceed 130 lines and define all 6 run statuses.
- `docs/statuteproof-mvp-plan.md`: will exceed 100 lines and include 4-week breakdown.
- `docs/icp-definition.md`: will exceed 80 lines and include 10+ disqualifiers.
- `docs/outreach-strategy.md`: will exceed 80 lines and include 6 outreach angles.
- `docs/legal-safety-system.md`: will exceed 80 lines with boundary and disclaimer sections.
- `docs/forbidden-phrases-reference.md`: will exceed 50 lines and include 17+ table rows.
- `docs/vara-regulatory-context.md`: will exceed 60 lines.
- `docs/cbuae-regulatory-context.md`: will exceed 60 lines.
- `docs/tech-stack.md`: will exceed 60 lines.
- `examples/sample-compliance-brief.md`: will exceed 100 lines with full brief.
- `examples/sample-outreach-messages.md`: will exceed 60 lines with 4 full messages.
- Each `evals/golden-tasks/*.md`: will exceed 80 lines and include 5 real tasks.
- Each `evals/expected-output-rubrics/*.md`: will exceed 60 lines.
