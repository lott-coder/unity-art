"""Test packaged local page via its own playback UI in a private headless browser."""
from playwright.sync_api import sync_playwright
import json,sys
from pathlib import Path
base=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True,**({'executable_path':sys.argv[1]} if len(sys.argv)>1 else {}))
    page=b.new_page(viewport={'width':1280,'height':950})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('console',lambda e:errors.append(e.text) if e.type=='error' else None)
    page.goto((base/'零号天井试听台.html').as_uri())
    page.wait_for_function("document.getElementById('rack').childElementCount>0")
    page.screenshot(path=str(base/'试听/桌面.png'),full_page=True)
    page.click('#demo');page.wait_for_function("playing&&playing.duration>74.9")
    report=dict(chromium=b.version,show=page.evaluate('playing.duration'),layers={},moves={})
    report['markers']=[]
    for i in range(page.locator('#markers button').count()):
        page.locator('#markers button').nth(i).click();page.wait_for_function('playing?.title==="天井夺台"')
        report['markers'].append(page.evaluate('playing.offset'))
    assert report['markers']==[0,10,24.6,26.7,37.61,45.6]
    page.click('#stop')
    page.click('#start');page.wait_for_function('playing?.items.length===3')
    for k in page.evaluate("Object.keys(sets)"):
        if k!='Ascent':page.select_option('#zone',k)
        page.wait_for_function("playing?.loop&&playing.title===sets[zone.value][0]")
        report['layers'][k]=page.evaluate('playing.buffers.map(b=>b.length)')
        assert len(set(report['layers'][k]))==1
    page.click('[data-level="2"]');page.wait_for_function('playing.items.every(item=>Math.abs(item.g.gain.value-.54)<.002)')
    report['full']=page.evaluate('playing.items.map(t=>t.g.gain.value)')
    page.click('[data-level="-1"]');page.wait_for_function('playing.items[1].g.gain.value<.001&&playing.items[2].g.gain.value<.001&&Math.abs(playing.items[0].g.gain.value-.54)<.001')
    report['cool']=page.evaluate('playing.items.map(t=>t.g.gain.value)')
    for i,title in enumerate(page.evaluate('Object.keys(moves)')):
        page.locator('#actions button').nth(i).click()
        page.wait_for_function('fx.length>0')
        report['moves'][title]=page.evaluate('fx.length')
        assert report['moves'][title]==page.evaluate('k=>moves[k].length',title)
    page.evaluate("bar.value=500;bar.dispatchEvent(new Event('change'))")
    assert page.evaluate('playing.offset>52')
    page.keyboard.press('Escape');assert page.evaluate('playing===null && !fx.length')
    page.click('#start');page.click('#stop');page.wait_for_timeout(620)
    assert page.evaluate('playing===null')
    for i in range(page.locator('#cats button').count()):
        page.locator('#cats button').nth(i).click()
        page.locator('#rack button').first.click()
        page.wait_for_function('!!playing')
        page.click('#stop')
    page.set_viewport_size({'width':390,'height':844})
    report['width']=page.evaluate('document.documentElement.scrollWidth')
    assert report['width']<=390
    page.screenshot(path=str(base/'试听/窄屏.png'),full_page=True)
    report['decode']=page.evaluate("""async()=>{let r={};for(const key of Object.keys(bank)){let buf=await unpack(key);r[key]=buf.length}return r}""")
    assert report['layers']=={'Ascent':[4800000]*3,'Zero':[5898240]*3,'Crown':[5760000]*3}
    assert len(report['moves'])==15
    assert min(report['decode'].values())>0
    print('decoded',report['decode'])
    import csv
    for file in csv.DictReader((base/'工程回读.csv').open(encoding='utf-8-sig')):
        assert report['decode'][file['key']]==int(file['frames']),file
    assert report['decode']['ZeroMorph']==62400
    assert report['decode']['WarnZeroMute']==54400 and report['decode']['WarnZeroCrash']==35200
    assert report['decode']['天井夺台']==3600000
    print(report['layers'],report['width'],report['full'],report['cool'],len(report['decode']),errors)
    assert not errors
    (base/'试听/播放核查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    b.close()
