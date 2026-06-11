#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

root = Path('.')
results = []

def text(path):
    return (root / path).read_text(errors='ignore')

def exists(path):
    return (root / path).exists()

def add(label, ok, detail=''):
    results.append((label, ok, detail))

def length_gt(path, chars):
    return exists(path) and len(text(path)) > chars

required = [
    'README.md','START_HERE.md','AGENTS.md','CLAUDE.md','COMPANY_CONTEXT.md','AGENT_RULES.md',
    'AGENT_CATALOG.md','AGENT_ROUTER.md','AGENT_SCORECARDS.md','REFERENCE_AUDIT.md',
    'ERRORS_TO_AVOID.md','THIRD_PARTY_INSPIRATION.md','CHANGELOG.md'
]
add('required root files exist', all(exists(f) for f in required), ', '.join(f for f in required if not exists(f)))

agents_dir = root / 'agents'
agents = sorted([p for p in agents_dir.iterdir() if p.is_dir()]) if agents_dir.exists() else []
add('exactly 10 active agent folders under agents/', len(agents) == 10, f'found {len(agents)}')
add('no 11th agent folder exists', len(agents) <= 10, f'found {len(agents)}')
core = {'system-prompt.md','operating-playbook.md','example-prompts.md','quality-checklist.md'}
core_ok = True
core_details = []
sections = ['Identity','Mission','Professional Standard','Operating Principles','Core Responsibilities','Required Inputs','Standard Output','Decision Rules','Guardrails','StatuteProof Priority Mode','Future Project Mode','Handoff Rules','Quality Bar','Failure Modes','Anti-Patterns','Copy-Paste Starter Prompt']
for d in agents:
    files = {p.name for p in d.iterdir() if p.is_file()}
    if files != core:
        core_ok = False
        core_details.append(f'{d} core files mismatch')
    prompt = (d / 'system-prompt.md').read_text(errors='ignore') if (d / 'system-prompt.md').exists() else ''
    for s in sections:
        if f'## {s}' not in prompt:
            core_ok = False
            core_details.append(f'{d} missing {s}')
add('each active agent has exactly four core files and required prompt sections', core_ok, '; '.join(core_details[:5]))

claude_agents = list((root / '.claude' / 'agents').glob('*.md')) if (root / '.claude' / 'agents').exists() else []
add('.claude/agents/ contains exactly 10 .md files', len(claude_agents) == 10, f'found {len(claude_agents)}')
skills_dir = root / '.claude' / 'skills'
skill_folders = sorted([p for p in skills_dir.iterdir() if p.is_dir()]) if skills_dir.exists() else []
add('.claude/skills/ contains exactly 3 subdirectories', len(skill_folders) == 3, f'found {len(skill_folders)}')
add('each .claude skill folder has SKILL.md', all((d / 'SKILL.md').exists() for d in skill_folders), ', '.join(str(d) for d in skill_folders if not (d / 'SKILL.md').exists()))

copilot = root / '.github' / 'copilot-instructions.md'
add('.github/copilot-instructions.md exists and is substantial', copilot.exists() and len(copilot.read_text(errors='ignore')) > 2000 if copilot.exists() else False, 'missing or <=2000 chars')

json_ok = True
json_details = []
for p in root.rglob('*.json'):
    if any(part.startswith('.reference_') for part in p.parts):
        continue
    try:
        json.loads(p.read_text(errors='ignore'))
    except Exception as exc:
        json_ok = False
        json_details.append(f'{p}: {exc}')
add('all JSON files parse', json_ok, '; '.join(json_details[:3]))

legacy = [p for p in (root / 'workflows').glob('*.md') if not p.name[:2].isdigit() and p.name != 'README.md'] if (root / 'workflows').exists() else []
add('no legacy active workflow files', not legacy, ', '.join(map(str, legacy)))

changelog = text('CHANGELOG.md') if exists('CHANGELOG.md') else ''
add('CHANGELOG.md contains V3.1', 'V3.1' in changelog, 'missing V3.1')
add('CHANGELOG.md still contains V3 history', 'V3' in changelog or '## V3' in changelog, 'missing V3')
add('validate_agent_os.py has no hardcoded V2 date string', ('2026-06-11 - ' + 'V2') not in Path('tools/validate_agent_os.py').read_text(errors='ignore'), 'hardcoded V2 string found')

add('docs/risk-scoring-guide.md length > 5000 chars', length_gt('docs/risk-scoring-guide.md', 5000), 'too short or missing')
add('docs/evidence-record-spec.md contains evidence/ storage path', exists('docs/evidence-record-spec.md') and 'evidence/' in text('docs/evidence-record-spec.md'), 'missing evidence/')
if exists('docs/forbidden-phrases-reference.md'):
    rows = [ln for ln in text('docs/forbidden-phrases-reference.md').splitlines() if ln.strip().startswith('|') and ln.count('|') >= 4]
    data_rows = [r for r in rows if '---' not in r and 'Unsafe Phrase' not in r]
    add('forbidden phrases reference has at least 12 rows', len(data_rows) >= 12, f'found {len(data_rows)}')
else:
    add('forbidden phrases reference has at least 12 rows', False, 'missing file')
add('examples/sample-compliance-brief.md length > 3000 chars', length_gt('examples/sample-compliance-brief.md', 3000), 'too short or missing')
add('examples/sample-outreach-messages.md length > 1500 chars', length_gt('examples/sample-outreach-messages.md', 1500), 'too short or missing')
add('examples/sample-compliance-brief.md contains SAMPLE / FAKE', exists('examples/sample-compliance-brief.md') and 'SAMPLE / FAKE' in text('examples/sample-compliance-brief.md'), 'missing SAMPLE / FAKE')
add('examples/sample-outreach-messages.md contains SAMPLE / FAKE', exists('examples/sample-outreach-messages.md') and 'SAMPLE / FAKE' in text('examples/sample-outreach-messages.md'), 'missing SAMPLE / FAKE')

golden_ok = True
golden_details = []
for p in (root / 'evals' / 'golden-tasks').glob('*.md') if (root / 'evals' / 'golden-tasks').exists() else []:
    txt = p.read_text(errors='ignore')
    if 'SAMPLE / FAKE ' + '[Agent Name]' + ' task with clear project' in txt:
        golden_ok = False
        golden_details.append(f'placeholder in {p}')
    if len(txt.splitlines()) < 80:
        golden_ok = False
        golden_details.append(f'too short {p}')
add('golden tasks have no placeholder and are >=80 lines', golden_ok, '; '.join(golden_details[:3]))

score = text('AGENT_SCORECARDS.md') if exists('AGENT_SCORECARDS.md') else ''
pass_examples = re.findall(r'### Example Of Pass\n(.+?)(?=\n\n### Example Of Fail)', score, flags=re.S)
add('AGENT_SCORECARDS pass examples not cloned across agents', not (len(pass_examples) >= 10 and len(set(x.strip() for x in pass_examples)) <= 3), 'pass examples appear cloned')

wf3 = text('workflows/03-statuteproof-monitoring-to-brief.md') if exists('workflows/03-statuteproof-monitoring-to-brief.md') else ''
for status in ['FIRST_SEEN','UNCHANGED','CHANGED','FAILED','QUALITY_DROP','SOURCE_STRUCTURE_CHANGED']:
    add(f'workflow 03 contains run status {status}', status in wf3, 'missing')

examples_ok = True
examples_details = []
for p in (root / 'examples').glob('*') if (root / 'examples').exists() else []:
    if p.is_file() and 'SAMPLE / FAKE' not in p.read_text(errors='ignore'):
        examples_ok = False
        examples_details.append(str(p))
add('all example files contain SAMPLE / FAKE label', examples_ok, ', '.join(examples_details))

# V3.1 content checks
for path, chars in [
    ('docs/implementation-roadmap-30-days.md', 4000),('docs/statuteproof-positioning.md', 4000),
    ('docs/operating-model.md', 3000),('docs/disclaimer-policy.md', 3000),('docs/quality-system.md', 2500),
    ('docs/handoff-system.md', 2500),('docs/memory-system.md', 2500),('docs/agent-handoff-map.md', 2500),
    ('docs/n8n-plan.md', 2500),('docs/vps-plan.md', 2500),('docs/github-workflow.md', 2500),
    ('docs/future-agent-roadmap.md', 2500),('docs/mvp-scope.md', 2500)]:
    add(f'{path} length > {chars} chars', length_gt(path, chars), f'length {len(text(path)) if exists(path) else 0}')

workflow_targets = ['01-weekly-planning.md','02-daily-founder-command-center.md','04-evidence-first-compliance-brief.md','05-lead-research-to-outreach.md','06-code-change-review.md','07-landing-page-review.md','08-client-discovery-call.md','09-human-review-gate.md']
for name in workflow_targets:
    path = f'workflows/{name}'
    add(f'{path} length > 3500 chars', length_gt(path, 3500), f'length {len(text(path)) if exists(path) else 0}')
    add(f'{path} does not contain generic clone step', exists(path) and 'Confirm objective and required evidence' not in text(path), 'generic clone step found')

for p in sorted((root / 'evals' / 'expected-output-rubrics').glob('*.md')) if (root / 'evals' / 'expected-output-rubrics').exists() else []:
    add(f'{p} length > 3000 chars', len(p.read_text(errors='ignore')) > 3000, f'length {len(p.read_text(errors="ignore"))}')

for p in sorted((root / 'checklists').glob('*.md')) if (root / 'checklists').exists() else []:
    add(f'{p} length > 1800 chars', len(p.read_text(errors='ignore')) > 1800, f'length {len(p.read_text(errors="ignore"))}')

add('tools/scan_for_placeholder_content.py exists', exists('tools/scan_for_placeholder_content.py'), 'missing')

skill_phrase_ok = True
skill_phrase_details = []
for p in sorted((root / '.claude' / 'skills').glob('*/SKILL.md')) if (root / '.claude' / 'skills').exists() else []:
    txt = p.read_text(errors='ignore')
    if 'Review the attached SAMPLE / FAKE artifact' in txt:
        skill_phrase_ok = False
        skill_phrase_details.append(str(p))
add('skills do not contain old generic example invocation', skill_phrase_ok, ', '.join(skill_phrase_details))

found_env = [str(p) for p in root.rglob('.env') if not any(part.startswith('.reference_') for part in p.parts)]
add('no .env files exist anywhere in project', not found_env, ', '.join(found_env[:5]))

for label, ok, detail in results:
    if ok:
        print(f'PASS: {label}')
    else:
        print(f'FAIL: {label}' + (f' — {detail}' if detail else ''))

if not all(ok for _, ok, _ in results):
    sys.exit(1)
print('Agent OS V3.1 validation passed')
