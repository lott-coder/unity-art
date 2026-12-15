"""续章交接姿态与首案场景比例复核。只写美术工作台。"""
from stage import *

def validate():
    assert len(spec['actors'])==10 and sum(len(k['actions']) for k in spec['actors'])==44
    old={f['name'] for a in before['actors'] for f in a['frames']}
    new={f['name'] for a in spec['actors'] for f in a['frames']}
    assert len(old)==2785 and len(new)==1770 and not old.intersection(new)
    assert len(idx)==4555
    for c in spec['actors']:
        for a in c['actions']:
            n=a['count']
            assert all(0<=mark<n for mark in a['accent'])
            for d in views:
                for i in range(n):
                    name=f"{c['id']}_{a['name']}_{d}_{i:02}"
                    r=idx[name]
                    x,y,w,h=r['rect']
                    assert x>=0 and x+w<=c['width'] and y>=0 and y+h<=c['height']
                    assert r['pivot'][0]<98 and max(w-r['pivot'][0],h-r['pivot'][1])<=80 and r['pivot'][1]<=35
    for d in views:
        for a in ('WindStep','WaterStep'):
            for i in (0,1,6,7):
                im,px,py=get('Hero',a,d,i,1)
                ref,ox,oy=get('Hero','Jump',d,i,1)
                assert (im.size,px,py,im.tobytes())==(ref.size,ox,oy,ref.tobytes()),(d,a,i)
        for i in range(8):
            letter=lambda c:'letter' in idx[f'{c}_{d}_{i:02}']['points']
            assert letter('Courier_Deliver')==(i<=3)
            assert letter('LuoYan_Receive')==(i>=4)
        assert all('lamp' in idx[f'Shen_TurnLamp_{d}_{i:02}']['points'] for i in range(12))
    print('4555 unique names, 40 equal Jump transitions, 40 letter handoffs, 60 lamp points')

def handover():
    p=Image.new('RGB',(1440,735),'#1a2c39')
    label(p,(44,50),'驿站递信',37,paper,'lm')
    label(p,(1396,50),'双人横向间距   /   同一组交接帧',22,gold,'rm','sans')
    for j,i in enumerate([2,3,4,5]):
        cx=370+290*j
        label(p,(cx,103),f'{i:02d}   ·   '+('送信人' if i<4 else '罗雁'),21,gold)
        for n,gap in enumerate((28,36)):
            y=376+n*294
            x=cx-gap*2+14
            pair=[(x,'Courier','Deliver',False),(x+gap*4,'LuoYan','Receive',True)]
            for xx,c,a,flip in (reversed(pair) if i<4 else pair):
                put(p,xx,y,c,a,'E',i,4,flip)
            if j==0:
                label(p,(130,y-118),str(gap)+' px',26,ice)
                label(p,(130,y-74),'试排' if n==0 else '走片选用',22,paper)
    ImageDraw.Draw(p).line((40,418,1400,418),fill='#675f50')
    p.save(directory/'递信对照.png')

def street():
    # 使用同项目环境岗首案底图。仅作人物站位试验，图中仍是首案灯面。
    pic=bg('Start').copy()
    mag=720/(7.75*2*28)
    people=[(442,297,'LuoYan','Wait','SE',2,False),
            (563,261,'Courier','Run','SE',2,True),
            (874,255,'QuYao','Idle','SE',1,True),
            (945,328,'Singer','Reunion','SE',5,False),
            (1017,328,'Kin','Reunion','SE',5,True),
            (512,457,'XiaoMan','Idle','NE',3,False),
            (580,482,'Hero','Idle','NE',3,False),
            (748,401,'Shen','TurnLamp','E',6,True),
            (364,385,'Vendor','Talk','SE',4,False),
            (811,539,'Lu','Idle','NE',6,True)]
    for x,y,c,a,d,i,flip in sorted(people,key=lambda e:e[1]):
        put(pic,x,y,c,a,d,i,mag,flip)
    pic.save(directory/'灯街试位.png')

if __name__=='__main__':
    validate()
    handover()
    street()
