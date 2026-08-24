#!/usr/bin/env python3
from pathlib import Path
import json
import sys
from playwright.sync_api import sync_playwright

src=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').resolve()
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

fail=[]
def check(name, cond, detail=''):
    if cond:
        print(f'PASS {name}')
    else:
        fail.append(f'{name}: {detail}')
        print(f'FAIL {name} {detail}')

with sync_playwright() as p:
    launch_args={'headless':True,'args':['--no-sandbox']}
    if Path(chromium).exists():
        launch_args['executable_path']=chromium
    browser=p.chromium.launch(**launch_args)
    page=browser.new_page(viewport={"width":1600,"height":1000}, device_scale_factor=1)
    console_errors=[]; page_errors=[]
    page.on('console', lambda msg: console_errors.append(msg.text) if msg.type=='error' else None)
    page.on('pageerror', lambda exc: page_errors.append(str(exc)))
    page.set_content(html, wait_until='load')
    page.wait_for_timeout(600)

    check('12 cards render', page.locator('.folder-card').count()==12, f"count={page.locator('.folder-card').count()}")
    check('one active card', page.locator('.folder-card.active').count()==1)
    check('vector text filter none', page.locator('.folder-text-layer').first.evaluate("e=>getComputedStyle(e).filter")=='none')
    backdrop=page.locator('.folder-text-layer').first.evaluate("e=>getComputedStyle(e).backdropFilter || getComputedStyle(e).webkitBackdropFilter || ''")
    check('vector text backdrop none', backdrop in ('none',''), f'value={backdrop}')

    cruise_before=page.locator('.folder-card').nth(1).get_attribute('style')
    page.wait_for_timeout(260)
    cruise_after=page.locator('.folder-card').nth(1).get_attribute('style')
    check('auto cruise moves orbit', cruise_before!=cruise_after)

    page.click('#autoBtn')
    box=page.locator('#folderStage').bounding_box()
    drag_before=page.locator('.folder-card').nth(1).get_attribute('style')
    if box:
        x=box['x']+box['width']*.55; y=box['y']+box['height']*.55
        page.mouse.move(x,y); page.mouse.down(); page.mouse.move(x+180,y,steps=8); page.mouse.up(); page.wait_for_timeout(120)
    drag_after=page.locator('.folder-card').nth(1).get_attribute('style')
    check('pointer drag rotates orbit', drag_before!=drag_after)

    page.click('#cardSettingsBtn')
    check('card panel opens', page.locator('#cardPanel').evaluate("e=>e.classList.contains('is-open')"))
    breath_value=page.input_value('#breathAmount')
    check('breath amount default maps to 100%', abs(float(breath_value)-100)<0.01, f'value={breath_value}')
    page.select_option('#activeBreathMode','jitter')
    check('jitter mode updates dataset', page.locator('#folderStage').get_attribute('data-active-breath')=='jitter')
    page.fill('#breathAmount','35'); page.dispatch_event('#breathAmount','input')
    cfg=page.evaluate('window.__orbitStandalone.getCardConfig()')
    check('breath amount transforms percent', abs(float(cfg['breathAmount'])-.35)<1e-6, f"cfg={cfg['breathAmount']}")

    page.click('#cardSave')
    stored=page.evaluate("JSON.parse(localStorage.getItem('ycs-3d-orbit-standalone-v1'))")
    check('settings persist to localStorage', abs(float(stored['breathAmount'])-.35)<1e-6)

    page.evaluate("document.querySelectorAll('.folder-card')[0].click()")
    page.wait_for_timeout(700)
    active_idx=page.locator('.folder-card.active').get_attribute('data-index')
    check('click card activates selection', active_idx=='0', f'active={active_idx}')

    before=page.evaluate('window.__orbitStandalone.getCardConfig().scale')
    page.locator('#folderStage').hover()
    page.mouse.wheel(0,-1200); page.wait_for_timeout(80)
    after=page.evaluate('window.__orbitStandalone.getCardConfig().scale')
    check('wheel zoom increases scale', after>before, f'before={before}, after={after}')

    page.click('#backgroundSettingsBtn')
    check('color panel opens', page.locator('#backgroundPanel').evaluate("e=>e.classList.contains('is-open')"))
    preset_count=page.locator('#cardPreset option').count()
    check('24 color presets present', preset_count==24, f'count={preset_count}')

    check('no console errors', not console_errors, json.dumps(console_errors,ensure_ascii=False))
    check('no page errors', not page_errors, json.dumps(page_errors,ensure_ascii=False))
    browser.close()

if fail:
    print('\nSMOKE TEST FAILED')
    for x in fail: print(' -',x)
    sys.exit(1)
print('\nSMOKE TEST OK')
