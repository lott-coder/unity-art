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
    page.goto((base/'母带进阶试听台.html').as_uri())
    page.wait_for_function("document.getElementById('rack').childElementCount>0")
    page.screenshot(path=str(base/'试听/桌面.png'),full_page=True)
    page.click('#mono')
    assert page.evaluate('master.channelCount===1')
    page.click('#mono')
    assert page.evaluate('master.channelCount===2')
    page.click('#demo');page.wait_for_function("playing&&playing.duration>75.9")
    report=dict(chromium=b.version,show=page.evaluate('playing.duration'),layers={},moves={})
    report['markers']=[]
    for i in range(page.locator('#marks button').count()):
        page.locator('#marks button').nth(i).click();page.wait_for_function('playing?.title==="母带进阶"')
        report['markers'].append(page.evaluate('playing.offset'))
    assert report['markers']==[0,6,14,22,32,40,48,57,64,68]
    page.click('#stop')
    page.click('#start');page.wait_for_function('playing?.items.length===3')
    for k in page.evaluate("Object.keys(sets)"):
        if k!='Lyra':page.select_option('#zone',k)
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
    report['stops']={}
    for title in ['鲸跃中破势','掠空中破势']:
        page.locator('#actions button').filter(has_text=title).click()
        page.wait_for_function("fx.length===5")
        page.evaluate("()=>{window.stoppedAt=null;const t=ctx.currentTime;fx[3].s.onended=()=>window.stoppedAt=ctx.currentTime-t}")
        page.wait_for_function('!!window.stoppedAt')
        report['stops'][title]=page.evaluate("[window.stoppedAt,fx[3].g.gain.value]")
        assert 1.57<report['stops'][title][0]<1.97 and report['stops'][title][1]==0
    report['records']=page.evaluate("""async()=>{const out=[];for(const [i,d] of discs.entries()){
    await listenDisc(i)
    if(fx.length!==2||fx[0].s.buffer!==await sound(d.normal)||fx[1].s.buffer!==await sound(d.tier3))throw Error(d.name)
    mode=3;await listenDisc(i);if(fx.length!==1||fx[0].s.buffer!==await sound(d.compact))throw Error(d.compact);mode=1;out.push([d.normal,d.tier3,d.compact])}return out}""")
    assert len(report['records'])==43
    for i in [0,2,3,1]:
        page.locator('#mode button').nth(i).click()
        page.wait_for_function('fx.length==='+('2' if i==1 else '1'))
        assert page.evaluate("async()=>fx[0].s.buffer===await sound(mode===3?discs[42].compact:mode===2?discs[42].tier3:discs[42].normal)")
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
    page.locator('#cats button').first.click()
    page.wait_for_timeout(220)
    page.set_viewport_size({'width':390,'height':844})
    report['width']=page.evaluate('document.documentElement.scrollWidth')
    assert report['width']<=390
    page.screenshot(path=str(base/'试听/窄屏.png'),full_page=True)
    report['decode']=page.evaluate("""async()=>{let r={};for(const key of Object.keys(bank)){let buf=await unpack(key);r[key]=buf.length}return r}""")
    assert len(report['layers'])==2
    assert len(report['moves'])==30
    assert page.evaluate("moves") == json.loads((base/'动作试听.json').read_text('utf8'))
    assert page.locator("#press button").count()==43
    assert '14–30' in page.locator('body').inner_text() and '13–28' in page.locator('body').inner_text()
    assert min(report['decode'].values())>0

    import csv
    for file in csv.DictReader((base/'工程回读.csv').open(encoding='utf-8-sig')):
        assert report['decode'][file['key']]==int(file['frames']),file
    assert report['decode']['母带进阶']==3648000
    assert len(report['decode'])==255
    print(report['layers'],report['width'],report['full'],report['cool'],len(report['decode']),errors)
    assert not errors
    (base/'试听/播放核查.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    b.close()
