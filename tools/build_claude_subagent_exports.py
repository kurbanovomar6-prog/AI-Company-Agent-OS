#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path('.')
MAPPING = {
    '01-chief-of-staff': 'chief-of-staff.md',
    '02-product-manager': 'product-manager.md',
    '03-code-architect-dev': 'code-architect-dev.md',
    '04-qa-critic': 'qa-critic.md',
    '05-legal-language': 'legal-language.md',
    '06-source-monitor': 'source-monitor.md',
    '07-evidence-trail': 'evidence-trail.md',
    '08-risk-brief-pipeline': 'risk-brief-pipeline.md',
    '09-icp-lead-research': 'icp-lead-research.md',
    '10-outreach-writer': 'outreach-writer.md',
}
SECTIONS = ['Identity','Mission','Required Inputs','Standard Output','Guardrails','StatuteProof Priority Mode','Handoff Rules']

def section_text(body, name):
    pattern = rf'^## {re.escape(name)}\n(.*?)(?=^## |\Z)'
    match = re.search(pattern, body, flags=re.S | re.M)
    return re.sub(r'\s+', ' ', match.group(1)).strip() if match else ''

errors = []
print('Claude subagent export sync report')
for agent_dir, export_file in MAPPING.items():
    source = ROOT / 'agents' / agent_dir / 'system-prompt.md'
    export = ROOT / '.claude' / 'agents' / export_file
    if not source.exists() or not export.exists():
        errors.append(f'missing source/export for {agent_dir}')
        continue
    source_body = source.read_text(errors='ignore')
    export_body = export.read_text(errors='ignore')
    missing_sections = []
    weak_matches = []
    for sec in SECTIONS:
        src = section_text(source_body, sec)
        if not src:
            missing_sections.append(sec)
            continue
        keywords = [w.strip('.,:;()').lower() for w in src.split() if len(w.strip('.,:;()')) > 8][:8]
        found = sum(1 for w in keywords if w in export_body.lower())
        if keywords and found < max(1, min(3, len(keywords)//2)):
            weak_matches.append(sec)
    status = 'OK' if not missing_sections and len(weak_matches) <= 2 else 'REVIEW'
    print(f'- {agent_dir} -> .claude/agents/{export_file}: {status}')
    if missing_sections:
        print(f'  missing source sections: {", ".join(missing_sections)}')
    if weak_matches:
        print(f'  weak export coverage: {", ".join(weak_matches)}')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print('Sync check complete; no files overwritten')
