#!/usr/bin/env python3
import re, sys
from pathlib import Path
# Keyword hits in policy docs are reported as safe; only real token-shaped values or .env files fail.
token_patterns=[r'sk-[A-Za-z0-9_-]{20,}',r'ghp_[A-Za-z0-9_]{20,}',r'anthropic_[A-Za-z0-9_]{12,}',r'openai[A-Za-z0-9_-]{16,}',r'xoxb-[A-Za-z0-9-]{20,}',r'PRIVATE_KEY\s*=\s*[-A-Za-z0-9_/+]{20,}',r'PASSWORD\s*=\s*\S{8,}',r'TOKEN\s*=\s*[-A-Za-z0-9_.]{16,}',r'API_KEY\s*=\s*[-A-Za-z0-9_.]{16,}',r'SECRET\s*=\s*[-A-Za-z0-9_.]{16,}']
unsafe=[]; safe_hits=[]
for p in Path('.').rglob('*'):
    if any(part.startswith('.reference_') for part in p.parts) or '__pycache__' in p.parts or p.suffix in {'.pyc','.pyo'}: continue
    if p.name=='.env': unsafe.append(f'{p}: .env file present'); continue
    if not p.is_file(): continue
    try: lines=p.read_text(errors='ignore').splitlines()
    except Exception: continue
    for i,line in enumerate(lines,1):
        if any(re.search(pt,line,re.I) for pt in token_patterns):
            unsafe.append(f'{p}:{i}: {line.strip()}')
        elif re.search(r'API_KEY|SECRET|TOKEN|PASSWORD|PRIVATE_KEY|sk-|ghp_|anthropic_|openai|xoxb-', line, re.I):
            safe_hits.append(f'{p}:{i}: {line.strip()}')
for h in safe_hits: print(h)
if unsafe:
    print('\n'.join(unsafe)); print('REAL_SECRET_CANDIDATE_FOUND'); sys.exit(1)
print('Secret scan passed: no real token-shaped secrets found')
