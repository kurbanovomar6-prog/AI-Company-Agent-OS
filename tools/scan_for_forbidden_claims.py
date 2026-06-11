#!/usr/bin/env python3
import sys
from pathlib import Path

phrases = [
    'AI lawyer','we guarantee compliance','guarantee compliance','we prevent all fines','prevent all fines',
    'we replace legal teams','replace legal teams','replace your legal team','automatic legal advice',
    'fully automated legal decisions','official partner of CBUAE / VARA / DFSA','official partner',
    'certified by regulators','100% accurate legal analysis','100% accurate','never miss an update',
    'never miss a change','our AI will catch every update'
]
safe_words = [
    'forbidden','do not','not claim','never claim','never describe','not as','unsafe','example','negative',
    'prohibited','must never','does not','not legal advice','risk','approved replacement','approved language',
    'what not to say','why unsafe','before/after','rewrite','fail if','automatic fail','sample / fake',
    'cannot','not a place','do not claim','no exact forbidden','flags','detect'
]
safe_paths = {
    'docs/forbidden-phrases-reference.md',
    'docs/legal-safety-system.md',
    '.github/copilot-instructions.md',
    '.github/instructions/statuteproof-compliance.instructions.md',
}
unsafe = []
for p in Path('.').rglob('*'):
    if not p.is_file():
        continue
    if any(part.startswith('.reference_') for part in p.parts) or p.parts[0] == 'tools':
        continue
    rel = str(p)
    try:
        lines = p.read_text(errors='ignore').splitlines()
    except Exception:
        continue
    for i, line in enumerate(lines, 1):
        low = line.lower()
        for phrase in phrases:
            if phrase.lower() not in low:
                continue
            context = ' '.join(lines[max(0, i-3):min(len(lines), i+2)]).lower()
            if rel in safe_paths or any(w in context for w in safe_words):
                continue
            unsafe.append(f'{p}:{i}: {line.strip()}')
if unsafe:
    print('\n'.join(unsafe))
    sys.exit(1)
print('Forbidden claim scan passed')
