#!/usr/bin/env python3
import json, sys
from pathlib import Path
bad=[]
for p in Path('.').rglob('*.json'):
    if any(part.startswith('.reference_') for part in p.parts):
        continue
    try:
        json.loads(p.read_text())
    except Exception as e:
        bad.append(f'{p}: {e}')
if bad:
    print('\n'.join(bad)); sys.exit(1)
print('JSON validation passed')
