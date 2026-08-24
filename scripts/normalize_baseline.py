#!/usr/bin/env python3
from pathlib import Path
import sys

path=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
if not path.exists():
    print(f'ERROR: file not found: {path}')
    sys.exit(2)
s=path.read_text(encoding='utf-8')
changes=[]
repls=[
    ('--progress-x:3;--progress-y:15;', '--progress-x:7;--progress-y:15;', 'keep floating info card inside viewport'),
    ('reflection:true,progressX:3,progressY:15,', 'reflection:true,progressX:7,progressY:15,', 'align persisted default progressX'),
    ('progressOpacity:v=>v/100};', 'progressOpacity:v=>v/100,breathAmount:v=>v/100};', 'fix breath percent mapping'),
]
for old,new,label in repls:
    if old in s:
        s=s.replace(old,new,1)
        changes.append(label)
if 'breathAmount:v=>v/100' not in s:
    print('ERROR: breathAmount percent conversion not found after normalization')
    sys.exit(1)
path.write_text(s,encoding='utf-8')
if changes:
    print('NORMALIZED')
    for c in changes: print(' -',c)
else:
    print('NORMALIZATION OK: no changes needed')
