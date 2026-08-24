#!/usr/bin/env python3
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').resolve()
out=Path(sys.argv[2] if len(sys.argv)>2 else 'preview.png').resolve()
chromium='/usr/lib/chromium/chromium'
if not src.exists():
    print(f'ERROR: file not found: {src}'); sys.exit(2)
html=src.read_text(encoding='utf-8')

storage_polyfill="""
(() => {
  const store = new Map();
  const api = {
    getItem: k => store.has(String(k)) ? store.get(String(k)) : null,
    setItem: (k,v) => store.set(String(k), String(v)),
    removeItem: k => store.delete(String(k)),
    clear: () => store.clear(),
    key: i => Array.from(store.keys())[i] ?? null,
    get length(){ return store.size; }
  };
  Object.defineProperty(window, 'localStorage', {value: api, configurable: true});
})();
"""
html=html.replace('<head>', '<head><script>'+storage_polyfill+'</script>', 1)
errors=[]
with sync_playwright() as p:
    launch_args={'headless':True,'args':['--no-sandbox']}
    if Path(chromium).exists():
        launch_args['executable_path']=chromium
    browser=p.chromium.launch(**launch_args)
    page=browser.new_page(viewport={"width":1600,"height":1000}, device_scale_factor=1)
    page.on('console', lambda msg: errors.append(f'console:{msg.type}:{msg.text}') if msg.type=='error' else None)
    page.on('pageerror', lambda exc: errors.append(f'pageerror:{exc}'))
    page.set_content(html, wait_until='load')
    page.wait_for_timeout(1200)
    page.screenshot(path=str(out), full_page=True)
    browser.close()
if errors:
    print('BROWSER ERRORS')
    for e in errors: print(' -',e)
    sys.exit(4)
print(f'OK: {out}')
