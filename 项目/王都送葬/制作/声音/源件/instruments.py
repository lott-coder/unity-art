"""Build the offline sampler. Frozen CC0 release, SHA checks before decoding."""
from pathlib import Path
import concurrent.futures as futures, json, hashlib, urllib.request, urllib.parse, re, sys, time, shutil
import soundfile as sf
import numpy as np
BASE=Path(__file__).resolve().parent
KIT=BASE/'乐器'
REV='440300901dfe9275fd84e0b7763af1f8443ae62e'
URL="https://raw.githubusercontent.com/sgossner/VSCO-2-CE/"+REV+"/"
rules={
'vc':r'Strings/Cello Section/susvib/susvib_(C1|G1|B1|D2|F2|A2|C3|E3)_v[13]_1',
'vc_sp':r'Strings/Cello Section/spic/spic_(C1|E1|G1|B1|D2|F2|A2|C3)_v2_RR[12]',
'vc_tr':r'Strings/Cello Section/trem/trem_(C1|G1|D2|A2|E3)_v2_1',
'cb':r'Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_(G0|A#0|D1|F#1)_v[13]_rr1',
'cb_sp':r'Strings/Solo Contrabass/Spic/BKCtbss_Spic_(G0|A#0|D1)_v3_rr[12]',
'va':r'Strings/Viola Section/susvib/ViolaEns_susvib_(C2|G2|D3|F3|A3|C4|E4)_v[12]_1',
'va_sp':r'Strings/Viola Section/spic/Violas_spic_(C2|G2|D3|F3|A3|C4)_v2_rr[12]',
'vn':r'Strings/Violin Section/susVib/VlnEns_susVib_(G2|B2|D3|F#3|A3|C4|E4|G4|B4)_v[12]',
'vn_tr':r'Strings/Violin Section/Trem/VlnEns_Trem_(B2|D3|A3|E4|B4)_v2',
'horn':r'Brass/F Horn/sus/MOHorn_sus_(G1|A#1|D2|F2|A2|C3)_v[23]_1',
'tbn':r'Brass/Tenor Trombone/sus/tenortbn_sus_(A#0|D#1|A#1|D2|F2)_v[23]_1',
'tuba':r'Brass/Tuba/sus/Tuba3_sus_(A#0|D#1|F1|A#1)_v[23]_rr1_Mid',
'harp':r'Strings/Harp/KSHarp_(D2|A2|E3|B3|D4|A4|E5|G5)_mf',
'oboe':r'Woodwinds/Oboe/Vib/Oboe_Vib_(A#2|D3|F3|A#3|D4)_v1_Main',
'drum':r'VSCO 1 Percussion/drums/bass/bdrum_(mp_1|f_[12]|fff_1|muted_ff_1)',
'cymbal':r'VSCO 1 Percussion/varMetal/Cymbals/susp/susp_hit_softmall_(roll2_cresc|mp|f)',
'timp':r'Percussion/Timpani/Timpani[123]_Hit_v3_rr[12]_Sum',
}
def build(item):
    group,path,h=item
    f=cache/Path(path).name
    for attempt in range(5):
        try:
            raw=f.read_bytes() if f.exists() else urllib.request.urlopen(URL+urllib.parse.quote(path),timeout=22).read()
            assert hashlib.sha1(('blob %d\0'%len(raw)).encode()+raw).hexdigest()==h
            f.write_bytes(raw)
            break
        except Exception as exc:
            if attempt==4: print('FAILED',path,repr(exc),flush=True); return
            time.sleep(1+attempt)
    x,sr=sf.read(f,always_2d=True)
    point=re.search(r'_([A-G]#?\d)_',path)
    def pitch(a):return 12*(int(a[-1])+2)+['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'].index(a[:-1])
    m=pitch(point[1]) if point else 0
    v=re.search(r'_v(\d)',path)
    v=int(v[1]) if v else 1
    fn=group+'-'+f.stem+'.flac'
    sf.write(KIT/fn,x,sr,subtype='PCM_24')
    return [group,m,v,fn,path,h,hashlib.sha256(raw).hexdigest()]
if __name__=='__main__':
    cache=Path(sys.argv[1])
    KIT.mkdir(exist_ok=True)
    tree=json.loads((cache/'tree.json').read_bytes())['tree']
    assert (cache/'LICENSE').read_text().startswith('CC0 1.0')
    shutil.copyfile(cache/'LICENSE',KIT/'LICENSE.txt')
    shutil.copyfile(cache/'README.md',KIT/'来源.md')
    items=[(g,file['path'],file['sha']) for g,rule in rules.items() for file in tree if re.fullmatch(rule+r'\.wav',file['path'])]
    print(len(items),flush=True)
    with futures.ThreadPoolExecutor(7) as pool: data=[d for d in pool.map(build,items) if d]
    print('success',len(data),flush=True)
    (KIT/'索引.json').write_text(json.dumps(data,indent=1),encoding='utf8')
