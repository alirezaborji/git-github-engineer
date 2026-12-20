#!/usr/bin/env python3
"""Export reviewed files from a tagged source checkout, never the working tree."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
if len(sys.argv) != 3 or not re.fullmatch(r'v\d+\.\d+\.\d+', sys.argv[1]):
    sys.exit('Usage: python3 scripts/export.py v1.0.1 OUTPUT_DIRECTORY')
version = sys.argv[1]
out = Path(sys.argv[2]).resolve()
if root in (out, *out.parents):
    sys.exit('Choose an output directory outside the source tree')
out.mkdir(parents=True, exist_ok=True)
archive = out / f'git-github-engineer-{version}.zip'
checksum = archive.with_suffix('.zip.sha256')
if checksum.exists() or archive.exists():
    sys.exit('Refusing to replace an existing export')
files = ['SKILL.md', 'README.md', 'LICENSE', 'agents', 'config', 'hooks', 'references',
         'scripts', 'templates', 'tests']
if Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'],
                                cwd=root, text=True).strip()) != root:
    sys.exit('Run from a dedicated source clone')
data = subprocess.check_output(['git', 'archive', '--format=zip',
                                '--prefix=git-github-engineer/',
                                f'refs/tags/{version}^{{commit}}', '--', *files], cwd=root)
with archive.open('xb') as stream:
    stream.write(data)
with checksum.open('x') as stream:
    stream.write(f'{hashlib.sha256(data).hexdigest()}  {archive.name}\n')
print(archive)
