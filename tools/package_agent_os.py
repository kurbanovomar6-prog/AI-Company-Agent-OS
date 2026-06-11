#!/usr/bin/env python3
from pathlib import Path
import datetime
import zipfile

root = Path.cwd()
dist = root / 'dist'
dist.mkdir(exist_ok=True)
out = dist / f'AI-Company-Agent-OS-{datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")}.zip'

excluded_dirs = {
    '.git',
    '.reference_extracts',
    '.reference_review_extracts',
    '.reference_v2_extracts',
    '.reference_v3_extracts',
    '__MACOSX',
    'dist',
}


def excluded(path):
    if path.name == '.DS_Store':
        return True
    if path.name == '.env' or path.name.startswith('.env.'):
        return True
    for part in path.parts:
        if part in excluded_dirs:
            return True
        if part.startswith('AI-Company-Agent-OS_BACKUP'):
            return True
        if part.endswith('_BACKUP') or '_BACKUP_' in part:
            return True
    return False


with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in root.rglob('*'):
        if p.is_dir() or excluded(p):
            continue
        z.write(p, Path('AI-Company-Agent-OS') / p.relative_to(root))
print(out)
