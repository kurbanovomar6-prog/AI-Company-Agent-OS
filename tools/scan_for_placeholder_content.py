#!/usr/bin/env python3
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path('.')
critical = []
warnings = []
critical_phrases = [
    'Define practical operating ' + 'guidance',
    'SAMPLE / FAKE ' + '[Agent Name]' + ' task with clear project',
    '[Specific criterion ' + '1]',
]
warning_phrases = ['lorem ipsum', 'TODO', 'TBD', 'placeholder']
clone_roots = {
    Path('docs'),
    Path('workflows'),
    Path('checklists'),
    Path('evals/expected-output-rubrics'),
    Path('.claude/skills'),
}
clone_fingerprints = defaultdict(list)


def should_skip(path):
    if any(part.startswith('.reference_') for part in path.parts):
        return True
    if '__pycache__' in path.parts or path.suffix in {'.pyc', '.pyo'}:
        return True
    if path.parts and path.parts[0] in {'dist'}:
        return True
    return False


def in_clone_scope(rel):
    for base in clone_roots:
        try:
            rel.relative_to(base)
            return True
        except ValueError:
            continue
    return False


def fingerprint(lines):
    body = lines[1:]
    kept = []
    for line in body:
        stripped = line.strip()
        if stripped.startswith('## Purpose'):
            continue
        kept.append(stripped)
    return '\n'.join(kept).strip()

for path in root.rglob('*'):
    if not path.is_file() or should_skip(path):
        continue
    try:
        lines = path.read_text(errors='ignore').splitlines()
    except Exception:
        continue
    rel = path.relative_to(root)
    for i, line in enumerate(lines, 1):
        for phrase in critical_phrases:
            if phrase in line:
                critical.append((rel, i, phrase))
        if re.search(r'(?<!\w)\[record\](?!\w)', line):
            critical.append((rel, i, '[' + 'record' + '] standalone token'))
        low = line.lower()
        for phrase in warning_phrases:
            if phrase.lower() in low:
                warnings.append((rel, i, phrase))
        if 'This file is SAMPLE / FAKE only.' in line and len(lines) - i <= 5:
            warnings.append((rel, i, 'thin SAMPLE / FAKE file ending near notice'))
    if rel.parts and rel.parts[0] in {'docs', 'evals'}:
        is_golden = rel.parts[0] == 'evals' and len(rel.parts) > 1 and rel.parts[1] == 'golden-tasks'
        is_docs = rel.parts[0] == 'docs'
        thin_exception = str(rel) == 'docs/tool-stack.md'
        if (is_docs or is_golden) and not thin_exception:
            if len(lines) <= 50:
                critical.append((rel, 1, 'file content <= 50 lines in docs/ or evals/golden-tasks/'))
    if rel.parts and rel.parts[0] == 'workflows':
        if 'Confirm objective and required evidence' in '\n'.join(lines):
            critical.append((rel, 1, 'contains generic workflow clone step'))
    if in_clone_scope(rel) and path.suffix == '.md':
        fp = fingerprint(lines)
        if fp:
            clone_fingerprints[fp].append(rel)

for paths in clone_fingerprints.values():
    unique = sorted(set(paths), key=str)
    if len(unique) >= 2:
        first = unique[0]
        for other in unique[1:]:
            critical.append((other, 1, f'cloned body matches {first}'))

score = root / 'AGENT_SCORECARDS.md'
if score.exists():
    txt = score.read_text(errors='ignore')
    examples = [m.strip() for m in re.findall(r'### Example Of Pass\n(.+?)(?=\n\n### Example Of Fail)', txt, flags=re.S)]
    counts = Counter(examples)
    for example, count in counts.items():
        if count > 3:
            warnings.append((Path('AGENT_SCORECARDS.md'), 1, 'Example of Pass text appearing identically in more than 3 sections'))

for rel, line, phrase in critical:
    print(f'[CRITICAL] {rel}:{line} - {phrase} detected')
for rel, line, phrase in warnings:
    print(f'[WARNING] {rel}:{line} - {phrase} detected')
if critical:
    sys.exit(1)
print('Placeholder content scan passed')
