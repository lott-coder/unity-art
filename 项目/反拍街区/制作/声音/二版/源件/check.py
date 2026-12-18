"""Headless local playback tests for the preview only. Requires playwright."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,sys
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True,**({'executable_path':sys.argv[1]} if len(sys.argv)>1 else {}))
    page=b.new_page(viewport={'width':1280,'height':970})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((base/'落槌试听台.html').as_uri())
    page.wait_for_function("document.getElementById('player').readyState>=1")
    page.click('#play');page.wait_for_function('music.length===3')
    page.click('[data-lv="2"]')
    page.wait_for_function('values()[2]>.999')
    report=dict(engine=b.version,street=page.evaluate('music.map(t=>t.src.buffer.length)'),full=page.evaluate('values()'))
    assert len(set(report['street']))==1
    page.click('#combo')
    report['warns']=page.evaluate('voices.size')
    page.screenshot(path=str(base/'试听'/'试听台.png'),full_page=True)
    page.click('[data-lv="-1"]');page.wait_for_function('values()[2]===0')
    report['cool']=page.evaluate('values()')
    page.click('[data-sc="1"]');page.wait_for_function('music.length===3')
    report['boss']=page.evaluate('music.map(t=>t.src.buffer.length)')
    assert len(set(report['boss']))==1
    page.click('#duo');page.click('#play');page.click('#play');page.wait_for_function('music.length===3')
    page.click('#stop');assert page.evaluate('!active&&!voices.size')
    report['all']=page.evaluate('''async()=>{const report={};for(const k of Object.keys(bank)){let b=await decode(k);report[k]=b.length}return report}''')
    assert len(report['all'])==122 and min(report['all'].values())>0
    page.click('#risk')
    for key in ['miss','strike','pursuit','scoop']:
        page.click('#'+key)
        page.wait_for_function("voices.size>=2")
        page.click('#stop')
    for i in range(3):
        page.locator('[data-group]').nth(i).click()
        page.wait_for_function("voices.size===6")
        page.click('#stop')
    page.select_option('#song','3');page.wait_for_function("document.getElementById('player').currentTime>.08")
    page.click('#stop')
    for i in range(8):
        page.locator('#categories button').nth(i).click()
        page.locator('#rack button').first.click()
        page.click('#stop')
    page.set_viewport_size({'width':390,'height':844})
    report['width']=page.evaluate('document.documentElement.scrollWidth')
    assert report['width']<=390
    page.screenshot(path=str(base/'试听'/'窄屏.png'),full_page=True)
    print(report['street'],report['boss'],len(report['all']),report['width'],errors)
    assert not errors
    (base/'试听'/'播放核查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    b.close()
