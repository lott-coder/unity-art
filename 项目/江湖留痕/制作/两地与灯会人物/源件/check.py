"""Unity Editor 退出后，只读核对本批角色导入件。使用 UnityPy 和 Pillow。"""
import subprocess,sys,hashlib,warnings
from pathlib import Path
from bundle import *
import UnityPy
UnityPy.config.FALLBACK_UNITY_VERSION='2021.3.53f1'
warnings.filterwarnings('ignore',message='No valid Unity version found.*')
def hashfile(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def inspect(project,clone,out):
    t=project/'Assets/Resources/QiduAfter'
    catalog=project/'ArtHandoff/QiduAfter.json'
    actors=json.loads(catalog.read_text(encoding='utf-8'))['actors']
    library=clone/'Library/Artifacts'
    local=clone/'Assets/Resources/QiduAfter'
    for item in t.glob('*'):
        assert hashfile(local/item.name)==hashfile(item),item.name
    assert '2021.3.53f1' in (clone/'ProjectSettings/ProjectVersion.txt').read_text()
    report=['id\tacts\tframes\twidth\theight\tRGBA32 bytes\tmax pivot error(px)\tmax changed visible channels\tmin edge clearance(px)\tartifact\tartifact SHA256\t PNG SHA256\tmeta SHA256']
    print('frame table sha256:',hashfile(catalog))
    all_ids=set()
    for actor in actors:
        c=actor['id']
        at=Image.open(t/(c+'.png')).convert('RGBA')
        meta=t/(c+'.png.meta')
        files=subprocess.check_output(['rg','-a','-l',actor['frames'][0]['name'],str(library)]).decode('utf8').splitlines()
        sources=sorted([Path(f) for f in files],key=lambda f:f.stat().st_mtime,reverse=True)
        env=UnityPy.load(str(sources[0]))
        sprites={};epsilon=0
        for obj in env.objects:
            if obj.type.name=='Sprite':
                data=obj.read_typetree();name=data['m_Name']
                assert data['m_PixelsToUnits']==28 and obj.path_id==fileid(name),(name,obj.path_id,fileid(name))
                assert obj.path_id not in all_ids
                all_ids.add(obj.path_id)
                sprites[name]=data
            elif obj.type.name=='Texture2D':
                tex=obj.read_typetree()
                assert tex['m_TextureFormat']==4 and tex['m_TextureSettings']['m_FilterMode']==0 and tex['m_MipCount']==1
                assert (tex['m_Width'],tex['m_Height'])==at.size
                pixel=Image.frombytes('RGBA',at.size,tex['image data']).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                diff=ImageChops.difference(at,pixel)
                assert diff.getchannel('A').getbbox()==None
                rgbdiff=Image.new('RGB',at.size)
                rgbdiff.paste(diff.convert('RGB'),mask=at.getchannel('A'))
                assert rgbdiff.getbbox() is None,(c,rgbdiff.getbbox())
        assert len(sprites)==len(actor['frames'])
        pad=100
        for fr in actor['frames']:
            name=fr['name'];s=sprites[name]
            x,y,w,h=fr['rect']
            assert list(s['m_Rect'].values())==[x,at.height-y-h,w,h]
            px,py=fr['pivot'];assert 0<px<w and 0<py<h
            epsilon=max(epsilon,abs(s['m_Pivot']['x']*w-px),abs(s['m_Pivot']['y']*h-py))
            crop=at.crop((x,y,x+w,y+h));l,b,r,v=crop.getbbox()
            pad=min(pad,l,b,w-r,h-v)
        assert pad>=2 and epsilon<.001
        line=[c,len(actor['actions']),len(sprites),at.width,at.height,at.width*at.height*4,round(epsilon,8),0,pad,sources[0].name,hashfile(sources[0]),hashfile(t/(c+'.png')),hashfile(meta)]
        report.append('\t'.join(map(str,line)))
        print(*line[:10])
    (out/'导入回查.tsv').write_text('\n'.join(report)+'\n',encoding='utf-8-sig')
if __name__=='__main__':inspect(*map(Path,sys.argv[1:]))
