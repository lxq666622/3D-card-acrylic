#!/usr/bin/env python3
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent.parent
asset=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'index.html'
preview=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root/'preview.png'
commands=[
    [sys.executable, str(root/'scripts/validate_asset.py'), str(asset)],
    [sys.executable, str(root/'scripts/smoke_test.py'), str(asset)],
    [sys.executable, str(root/'scripts/render_preview.py'), str(asset), str(preview)],
]
for cmd in commands:
    print('\n>>>',' '.join(cmd))
    r=subprocess.run(cmd,cwd=root)
    if r.returncode:
        print(f'CHECKS FAILED: exit={r.returncode}')
        sys.exit(r.returncode)
print(f'\nALL CHECKS OK\npreview={preview}')
