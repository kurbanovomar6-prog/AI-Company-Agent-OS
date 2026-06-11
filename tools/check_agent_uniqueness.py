#!/usr/bin/env python3
from pathlib import Path
from difflib import SequenceMatcher
import sys, re
root=Path('agents')
fail=[]
for kind in ['system-prompt.md','operating-playbook.md']:
    files=sorted(root.glob(f'*/{kind}'))
    for i,a in enumerate(files):
        for b in files[i+1:]:
            r=SequenceMatcher(None,a.read_text(),b.read_text()).ratio()
            if r>0.82: fail.append(f'{kind} too similar {r:.3f}: {a} {b}')
# duplicate prompt lines
prompt_files=sorted(root.glob('*/example-prompts.md'))
for i,a in enumerate(prompt_files):
    pa=[ln.strip() for ln in a.read_text().splitlines() if ln.startswith('Act as')]
    for b in prompt_files[i+1:]:
        pb=[ln.strip() for ln in b.read_text().splitlines() if ln.startswith('Act as')]
        near=0
        for x in pa:
            for y in pb:
                if SequenceMatcher(None,x,y).ratio()>0.90: near+=1
        if near>3: fail.append(f'example prompts too similar ({near}): {a} {b}')
if fail:
    print('\n'.join(fail)); sys.exit(1)
print('Agent uniqueness passed')
