#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
import re
import subprocess
import sys
import tempfile

path = Path(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
if not path.exists():
    print(f'ERROR: file not found: {path}')
    sys.exit(2)
text = path.read_text(encoding='utf-8')

class IdParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
    def handle_starttag(self, tag, attrs):
        for k,v in attrs:
            if k == 'id' and v:
                self.ids.append(v)

parser=IdParser(); parser.feed(text)
errors=[]
seen=set()
for i in parser.ids:
    if i in seen:
        errors.append(f'duplicate id: {i}')
    seen.add(i)

required_ids = [
    'folderStage','folderDeck','cardPanel','backgroundPanel','stackProgress',
    'cardSettingsBtn','backgroundSettingsBtn','breathEnabled','breathStage',
    'breathAmbient','breathDeck','activeBreathMode','breathSpeed','breathAmount',
    'lookBrightness','lookSaturation','lookGlow','cardPreset'
]
required_tokens = [
    'folder-text-layer','filter:none!important','backdrop-filter:none!important',
    'CARD_PRESETS','activeBreath','activeJitter',"stage.addEventListener('wheel'",
    'localStorage','breathAmount:v=>v/100'
]
for item in required_ids:
    if item not in seen:
        errors.append(f'missing id: {item}')
for token in required_tokens:
    if token not in text:
        errors.append(f'missing token: {token}')

cards = len(re.findall(r"\{name:'[^']+',count:", text))
if cards != 12:
    errors.append(f'expected 12 seed cards, got {cards}')

card_template = re.search(r"card\.innerHTML=`([^`]+)`", text, re.S)
if not card_template:
    errors.append('card template not found')
else:
    tpl=card_template.group(1)
    art=tpl.find('class="folder-card-art"')
    txt=tpl.find('class="folder-text-layer"')
    if art < 0 or txt < 0 or txt < art:
        errors.append('card material/text layer ordering is invalid')
    if 'folder-text-layer' in tpl[art:tpl.find('</div><div class="folder-text-layer"') if '</div><div class="folder-text-layer"' in tpl else txt]:
        errors.append('text layer appears nested in material layer')

m = re.search(r'<script>\s*(\(\(\)=>\{.*?\}\)\(\);)\s*</script>', text, re.S)
if not m:
    errors.append('main script block not found')
else:
    try:
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
            f.write(m.group(1)); tmp=f.name
        r=subprocess.run(['node','--check',tmp],capture_output=True,text=True,timeout=20)
        if r.returncode != 0:
            errors.append('node syntax error: '+(r.stderr.strip() or r.stdout.strip()))
    except FileNotFoundError:
        print('WARN: node not found, skipped JS syntax check')

if errors:
    print('VALIDATION FAILED')
    for e in errors:
        print(' -',e)
    sys.exit(1)
print('VALIDATION OK')
print(f'file={path}')
print(f'bytes={path.stat().st_size}')
print(f'card_seed_count={cards}')
print(f'unique_ids={len(seen)}')
