"""Validate checked-in art ownership and copy the native City Press deliverables."""
from hashlib import sha256
from pathlib import Path
import json,re,sys,shutil
src,live,proof=(Path(x).resolve() for x in sys.argv[1:4]); before=src.parent/'公测/成品指纹.json'; v=lambda f:sha256(f.read_bytes()).hexdigest()
old=json.loads(before.read_text(encoding='utf-8-sig'))
collect=lambda root:{f.relative_to(root).as_posix():v(f) for f in sorted(root.rglob('*')) if f.is_file()}
seen=collect(live); expect=collect(proof)
changed={k for k in old if expect.get(k)!=old[k]}
allows={'BackbeatUI.prefab'}|{f'Motion/{n}.anim' for n in ['TourMapFocus','TourSignalTide','TourSignalSky','TourCastApai','TourCastMio','TourTitleMap','TourPauseMap','TourFightMap','TourResultMap','TourTitleCast','TourTitleCastMio','TourCastApaiDeal','TourCastMioDeal','TourTitleMoves','TourPauseMoves','TourPauseCrate','TourResultCrate','TourTitleConfirm']+[f'TourDraft{j}{way}' for j in range(1,4) for way in ['Tide','Sky']]}
assert changed==allows,(changed-allows,allows-changed)
new=set(expect)-set(old)
assert len(new)==28,len(new)
assert all(re.fullmatch(r'(Art/Reel\w+\.png|Motion/Reel\w+\.anim)(\.meta)?',n) for n in new),new
assert not set(seen)-set(expect),set(seen)-set(expect)
for k in old:assert k in seen and k in expect,k
previous=src/'成品指纹.json'
last=json.loads(previous.read_text(encoding='utf-8-sig')) if previous.exists() else {}
for k in seen:assert seen[k] in {old.get(k),last.get(k),expect[k]},('Parallel edit',k)
for k in new:
    if not k.endswith('.meta'):assert k+'.meta' in new,k
rollback=src/'返工前';rollback.mkdir(exist_ok=True)
for k in changed:
    b=rollback/k
    if b.exists(): assert v(b)==old[k],k
    else:
        assert seen[k]==old[k],k
        b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(live/k,b)
if '--send' in sys.argv:
    todo=sorted([k for k in expect if seen.get(k)!=expect[k]],key=lambda x:x=='BackbeatUI.prefab')
    for k in todo:
        dst=live/k
        assert (v(dst) if dst.exists() else None)==seen.get(k),('Parallel edit since verify',k)
        shutil.copy2(proof/k,dst)
    assert collect(live)==expect
    (src/'成品指纹.json').write_text(json.dumps(expect,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Published',len(todo),'files; target verified.',len(expect),'total.')
else:print('Validated',len(changed),'changed;',len(new),'new files; rollback preserved.')
