from chapter import *
import csv,hashlib,json,re
def stamp(project):
    files=[]
    def record(f,tags=()):
        lines={}
        if tags:
            rows=f.read_text(encoding='utf-8-sig').splitlines()
            for tag in tags:lines[tag]=[i for i,x in enumerate(rows,1) if tag in x]
        files.append({'path':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'lines':lines})
    art=FIRST.parents[3];spec=art.parent/'Unity资深策划/spec/王都送葬/行军与归葬.md'
    record(spec,['## R8','摆渡人','无昼','黑海'])
    runtime=project/'Assets/Procession/Runtime'
    record(runtime/'Resonance.cs',['Resources.Load<AudioClip>','Omen','GateBreath','OathBorrow','EndStay','EndSea'])
    record(runtime/'Giant.cs',['Omen =','Cue.Quake','Cue.Parry'])
    record(project/'ProjectSettings/ProjectVersion.txt',['m_EditorVersion:'])
    for path in (FIRST/'源件').glob('*.py'):record(path)
    for path in sorted((ROOT/'源件').glob('*')):
        if path.is_file():record(path)
    for f in ('索引.json','LICENSE.txt','来源.md'):record(FIRST/'源件/乐器'/f)
    research=project.parent/'HD2DTest/Assets'
    for f,tags in [('Sound.cs',['finaleTrack','Solo(ending','ending.Stop']),('Letters.cs',['EndLanterns']),('TourCheck.cs',['closing song','postgame'])]:
        record(research/'River'/f,tags)
    for k in ('EndLetters','EndLanterns'):record(research/'Resources/RiverAudio'/(k+'.wav'))
    for path in (FIRST/'音频校验.csv',ROOT/'音频校验.csv',ROOT/'Unity回读.csv',ROOT/'对照/测量.json'):record(path)
    entries={}
    for d in (FIRST,ROOT):
        for r in csv.DictReader((d/'音频校验.csv').open(encoding='utf-8-sig')):
            k=r['key'];assert k not in entries
            sha=r['sha256'];entries[k]=r
            assert sha==publish.code(d/'母版'/(k+'.wav'))==publish.code(project/'Assets/Procession/Resources/Procession/Audio'/(k+'.wav'))
    assert len(entries)==149
    readback=list(csv.DictReader((ROOT/'Unity回读.csv').open(encoding='utf-8-sig')))
    assert {r['key'] for r in readback}==set(entries)
    for r in readback:
        assert all(r[k]==entries[r['key']][k] for k in ['guid','channels','frames'])
    for f in [ROOT/'接入.md',ROOT/'README.md',art/'spec/王都送葬/声音.md',art/'knowledge/王都送葬/墓河与双借步.md',art/'change/王都送葬/声音/2026-12-15-日棺与双结局.md']:
        if not f.exists():continue
        for p in re.findall(r'\]\(([^()]+)\)',f.read_text(encoding='utf8')):
            if p!='版本.json':assert (f.parent/p).exists(),(f,p)
    links=re.findall(r'<audio [^>]*src="([^"]+)"',(ROOT/'王陵试听.html').read_text(encoding='utf8'))
    assert len(links)==len(set(links))==49
    for link in links:assert sf.info(ROOT/link).samplerate==S
    print('Verified',len(entries),'masters + Unity readback, HTML links',len(links))
    (ROOT/'版本.json').write_text(json.dumps(files,indent=1,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':stamp(Path(sys.argv[1]))
