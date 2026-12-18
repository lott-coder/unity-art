"""Read only. Re-check Unity import evidence and document the exact source revision."""
from publish import *
import json
def save_evidence(game,cache):
    clips={r['key']:r['guid'] for r in csv.DictReader((ROOT/'音频校验.csv').open(encoding='utf-8-sig'))}
    history={}
    owners=[game]+list(game.parent.glob(game.name+'_clone_*'))
    logs=sorted((l for p in owners for l in (p/'Logs').rglob('*.log')),key=lambda f:f.stat().st_mtime)
    for log in logs:
        raw=log.read_bytes()
        if b'Procession/Audio/' not in raw:continue
        sig=hashlib.sha256(raw).hexdigest()
        for i,line in enumerate(raw.decode('utf-8','replace').splitlines(),1):
            m=re.search(r"Start importing Assets/Procession/Resources/Procession/Audio/(\w+)\.wav using Guid\((\w+)\).*artifact id: '(\w+)'",line)
            if m and m[1] in clips and clips[m[1]]==m[2]:
                history[m[1]]=(str(log),i,sig,m[3])
    with (ROOT/'Unity导入.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['key','guid','log','line','sha256','artifact_id'])
        for k,g in clips.items():w.writerow([k,g,*history.get(k,['','','',''])])
    print(len(history),'missing',set(clips)-set(history))
    files=[]
    def src(f,tags=(),ref=None):
        if not f.exists():return
        pos={}
        if tags:
            lines=f.read_text(encoding='utf-8-sig').splitlines()
            for tag in tags:pos[tag]=[i for i,line in enumerate(lines,1) if tag in line]
        files.append(dict(path=ref or str(f),sha256=code(f),lines=pos))
    art=ROOT.parents[3];scope=game/'Assets/Procession/Runtime'
    src(game/'ProjectSettings/ProjectVersion.txt',['m_EditorVersion:'])
    src(scope/'Giant.cs',['Omen =','Cue.Chain','Cue.Quake','Cue.Parry','Move.Follow,.99f','Move.Heavy,2.06f'])
    src(scope/'Campaign.cs',['public enum Cue','float Fall','Cue.Quake','Cue.Bell','Cue.Chain','float StepPeriod'])
    src(scope/'Combat.cs',['.145f','Move.Heavy,.87f','Cue.Magic','Cue.Glance','Cue.Break','Cue.Parry','Move.Execute:'])
    src(scope/'Resonance.cs',['Resources.Load<AudioClip>', 'PlayOneShot','Cue.Parry','Cue.Magic','Cue.Quake','One('+chr(34)+'Kneel','Move.Execute','src.loop','g.phase==Phase.Coffin','One('+chr(34)+'Victory','One((h.sprint'])
    src(scope/'Parish.cs',['Sheltered','Hinge ='])
    src(art.parent/'Unity资深策划/spec/王都送葬/行军与归葬.md',['## R','借步','执绳人'])
    other=game.parent/'驮春记/Assets'
    src(other/'Scripts/Combat/CombatSound.cs',['warningUntil','PlayOneShot','StopWarnings'])
    src(other/'Scripts/Combat/CombatEnemy.cs',['internal void Hit','bool cracked','Cue.Break','Cue.Contact'])
    src(other/'Tests/Combat/PlayMode/CombatPresentationTests.cs',['StagPartialPeelKeepsSecondLockThenBreakClearsAllBeats'])
    for key in ['Break','Lock','Contact','Peel']:src(other/('Resources/CombatAudio/'+key+'.wav'))
    src(other/'Resources/CombatAudio/Contact.wav.meta',['loadType:','compressionFormat:'])
    src(other/'Resources/Ambience/KiteShop.wav.meta',['loadType:','compressionFormat:'])
    title='https://raw.githubusercontent.com/0ad/0ad/0562a8c13982ee979f852004756dd3f16453acc7/binaries/data/mods/public/'
    src(cache/'honor.ogg',ref=title+'audio/music/Honor_Bound.ogg')
    src(cache/'music.js',['Honor_Bound','prototype.setState','case this.states.MENU','Engine.StartPlaylist','Engine.ClearPlaylist'],title+'gui/common/music.js')
    lib=Path(__file__).resolve().parent/'乐器'
    src(lib/'索引.json');src(lib/'LICENSE.txt',['CC0 1.0']);src(lib/'来源.md',['Recorded by'])
    for x in sorted((ROOT/'源件').glob('*.py')):src(x)
    (ROOT/'版本.json').write_text(json.dumps(files,ensure_ascii=False,indent=1),encoding='utf8')
if __name__=='__main__':save_evidence(Path(sys.argv[1]),Path(sys.argv[2]))
