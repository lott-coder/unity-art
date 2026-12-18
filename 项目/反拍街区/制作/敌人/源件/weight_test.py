from pathlib import Path
import csv,itertools,hashlib,sys,shutil,json
t,o=map(Path,sys.argv[1:3])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest().upper()
def read(folder):
    rows=list(csv.DictReader((t/folder/'drive.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
    return {k:list(v)for k,v in itertools.groupby(rows,key=lambda r:r['test'])}
if __name__=='__main__':
    duet='--duet'in sys.argv
    live='--live' in sys.argv or duet
    current='Duet' if duet else 'Live'
    d=read(current if live else 'Before');after=read(current if live else 'After')
    assert d.keys()==after.keys() and len(d)==25
    n=0;diff=0;events=[];files={}
    m=json.load(open(t/'weight_manifest.json'))
    sprites={c['name']:{f['sprite']for f in c['keys']}for c in m['clips']}
    def clean(row):return {k:v for k,v in row.items()if k not in ('sprite','shot')}
    for key,rows in after.items():
        for i,r in enumerate(rows):
            old=d[key][i]
            assert clean(r)==clean(old),(key,i,clean(r),clean(old))
            assert r['sprite'] in sprites[r['role']+'_'+r['key']],(key,i,r)
            n+=1
            if r['sprite']!=old['sprite']:diff+=1
            for kind,q in ([(current,r)] if live else [('Before',old),('After',r)]):
                location=kind+'/'+q['shot']
                if location not in files:files[location]=sha(t/location)
            if r['event'] and 'True' in (r['heroHeld'],r['victimHeld']):
                def duration(flag):
                    return max(0,next((j-i-1 for j in range(i,len(rows))if rows[j][flag]!='True'),len(rows)-i-1))
                a=duration('heroHeld');b=duration('victimHeld')
                if b>0:
                    assert all(v['sprite']==r['sprite']for v in rows[i:i+b+1]),(key,i,'actor pose')
                if a>0:assert all(v['heroSprite']==r['heroSprite']for v in rows[i:i+a+1]),(key,i,'hero pose')
                events.append([key,i,r['event'],r['key'],r['sprite'],r['heroKey'],a,b,r['witnessAge'],rows[i+a]['witnessAge']])
    assert n==1994
    for name in ('Whiff','RushMiss'):assert all(x['victimHeld']==x['heroHeld']=='False' for x in after[name])
    assert after['Hammer'][15]['witnessAge']=='15'and after['Hammer'][22]['witnessAge']=='22'
    for key in ('Charge','BatFull','BladeFull','Elite'):assert sum('Collision' in r['event'] for r in after[key])==1
    for key in ('HeavyKO','Killer'):
        assert after[key][15]['key']=='OutHeavy' and after[key][-1]['result']=='Cleared'
    for kind in ((current,)if live else ('Before','After')):shutil.copyfile(t/kind/'drive.tsv',o/(kind+'.tsv'))
    (o/('双方新动作相机帧SHA256.txt' if duet else '补验相机帧SHA256.txt' if live else '相机帧SHA256.txt')).write_text('\n'.join(h+'  '+p for p,h in sorted(files.items())),encoding='utf8')
    with (o/('双方新动作接触.tsv' if duet else '补验接触.tsv' if live else '接触.tsv')).open('w',encoding='utf-8-sig',newline='')as file:
        out=csv.writer(file,delimiter='\t');out.writerow(['组','帧','结果','敌动作','精灵','主角动作','主角追加','敌方追加','旁人原时钟','主角保持结束旁人时钟']);out.writerows(events)
    print('PASS',n,'pairs',diff,'different drawings',len(files),'camera samples',len(events),'contacts')

