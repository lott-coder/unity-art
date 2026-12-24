from pose import *
import city,lettering
class N:
 def __init__(self,p,id,x=0,y=0,im=None,a=0,k=1,wh=(0,0),label=None,cb=False,action=False,active=True):
  self.id,self.parent,self.im,self.children,self.cb,self.action,self.active,self.label=id,p,im,[],cb,action,active,label
  self.xy=(x,y,a,k,k); self.wh=wh
  if p:p.children.append(self)
  self.path=p.path+'/'+id if p and p.path else id if p else ''
  if self.path.startswith('Board/Stage/'): stageNodes[id]=self
  allnodes.append(self)
 def add(self,id,x=0,y=0,**kwargs):return N(self,id,x,y,**kwargs)
 def art(self,id,x=0,y=0,a=0,k=1,name=None,**kwargs):
  return N(self,name or id,x,y,id,a,k,**kwargs)
 def txt(self,id,s,x,y,size,c=W,w=260,a=0):
  return N(self,id,x,y,None,a,wh=(w,int(size*1.7)),label=(s,size,c))
stageNodes={};allnodes=[]
def init():
 global root,hint,board,stage
 cen.design();city.skyline();lettering.design();lettering.guide();lettering.clockart(); allnodes.clear();stageNodes.clear()
 root=N(None,'StationPause')
 clk=root.art('Watch',1398,31,name='Clock',active=False)
 clk.txt('Time','18:00',98,26,27,W,101)
 hint=root.art('Entry',1381,93,name='Hint',active=False)
 board=root.add('Board',wh=(1600,900))
 stage=board.add('Stage')
 scene=stage.add('Scene',cb=True)
 scene.art('Dusk');scene.art('LastSun');scene.art('Skyline');scene.art('Express');scene.art('Viaduct')
 scene.art('Pavement',0,600);scene.art('Signal');scene.art('Wind');scene.art('Switchback')
 for i in range(3):stage.art('Big'+str(i),cb=True)
 scene.art('Rush')
 a=stage.add('Roam',cb=True)
 a.art('StationTag',75,262,-9)
 a.add('RoamHeadline',67,334,a=-9,k=1.28).art('Title0')
 a.art('ResumeInk',118,636,-7,1.14,name='Resume',action=True)
 b=stage.add('District',cb=True)
 b.art('CutRight',664,58)
 b.add('DistrictHeadline',748,92,a=-8,k=.78).art('Title1')
 b.art('Marker',1130,156,-8,.82)
 b.art('DistrictLines',768,253)
 for name,s,x,y,size,c,w in [('Street','商店街',1196,305,29,Y,120),('Cross','斑马线',1213,526,25,W,120),('Bridge','步行天桥',1364,513,24,W,140),('Ramp','右侧缓坡',1366,654,24,Y,160),('Lane','左侧巷',924,439,27,M,134),('Back','绕回广场',931,476,22,W,154),('Plaza','钟塔广场',1125,696,32,W,196)]:
  b.txt(name,s,x,y,size,c,w)
 b.txt('Legend','过街去商店街，或上桥看街景。',959,768,22,W,370)
 b.art('SetTime',1185,735,-3,name='Adjust',action=True)
 c=stage.add('Controls',cb=True)
 c.art('CutLeft',0,43)
 c.add('ControlsHeadline',87,184,a=-9,k=.74).art('Title2')
 c.txt('Keyboard','PC   /   键盘与鼠标',590,250,25,M,270,-9)
 for i,(k,s,sub) in enumerate([('Walk','相对镜头方向行走','松开方向键停稳'),('Run','按住跑步','松开 Shift 改走'),('Camera','移动鼠标转动视角',''),('Jump','在地面起跳','可原地跳，也可带速度跑跳')]):
  v=370+i*93
  row=c.add('Line'+str(i),74,v)
  row.art('Key'+k,0,0)
  row.txt('Action'+str(i),s,402,8 if sub else 20,28,W,360)
  if sub:row.txt('Note'+str(i),sub,402,43,22,M,364)
  if i<3:row.art('Rule',0,64)
 time=stage.add('Time',cb=True)
 time.art('Rail',0,739)
 time.art('TimeDial',328,686)
 time.txt('Value','18:00',509,730,68,W,230)
 time.art('Less',267,700,name='Minus',action=True)
 time.art('More',666,700,name='Plus',action=True)
 for i,id in enumerate(['Morning','Noon','Dusk','Night']):
  pre=time.art('Mood'+str(i),775+i*182,708,name=id,action=True)
  pre.art('Check',name='Selected',active=i==2)
 time.art('Minutes',249,811)
 time.art('Commit',1031,802,name='Apply',action=True)
 time.art('Revert',1260,802,name='Cancel',action=True)
 actor=stage.add('CenYe')
 for name in buildpose(R0):
  if name!='CenYe':actor.art(mapping.get(name,name),name=name)
 tabs=board.add('Tabs')
 tabs.art('Track',0,6)
 for i,id in enumerate(names[:3]):
  tab=tabs.art('Tab'+str(i),53+186*i,54-i*7,-4,name=id,action=True)
  tab.art('Now'+str(i),-17,-11,-2,name='Selected',active=i==0)
 tabs.art('Logo',1296,39,-3)
 tabs.art('Tips',54,804,-1)
def baseposes(i):
 if i==3:
  d=baseposes(1); d.update(buildpose(ends[3]));d['Scene']=(0,0,0,1,1,0);d['District']=d['Big1']=d['Time'];d['Time']=(0,0,0,1,1,1);return d
 d=buildpose(ends[i]);d['Time']=(0,184,0,1,1,0);d.update({
 'LastSun':[(641,27,0,1.12,1.12),(-60,5,0,1.05,1.05),(744,-4,0,1.09,1.09)][i],
 'Viaduct':[(-17,121,0,1,1),(-184,17,0,1,1),(-60,-109,0,1,1)][i],
 'Skyline':[(-99,329,0,1,1),(-230,309,0,1,1),(-40,342,0,1,1)][i],
 'Signal':[(-363,57,0,.88,.88),(-484,28,0,.97,.97),(1137,92,0,1,1)][i],
 'Wind':(0,27,0,1,1),'Express':(1020,[411,236,146][i],-20,1,1),
 'Switchback':[(-212,207,-5,1.03,1.06),(-35,94,6,.94,.93),(759,-57,-3,1,1)][i],
 'Rush':[(202,872,-9,.98,1.05),(-190,690,-8,.84,.78),(570,880,-12,.85,1.06)][i]})
 for j,n in enumerate(names[:3]):
  d[n]=(0,0,0,1,1,float(i==j))
  d['Big'+str(j)]=(*[(-85,470,-14,1.54,1.23),(-102,618,-14,1.26,1.22),(343,255,-12,1.17,1.10)][j],float(i==j)*[.60,.39,.23][j])
 return d
def compose(i,d=None,onlyhint=False):
 if d is None:d=baseposes(i)
 def walk(n):
  v=d.get(n.id,n.xy) if n.path.startswith('Board/Stage/') and not n.path.startswith('Board/Stage/Time/') else n.xy
  x,y,r,k,h=v[:5]; alpha=v[5] if len(v)>5 else 1.
  if n.id=='Tabs' and i==3 or n.id=='Selected' and n.parent.id!=('Dusk' if i==3 else names[i]) or not k or alpha<.001:return ''
  s=''
  if n.label:
   t,size,c=n.label
   s=typeart(t,0,0,size,c,800,anchor=.5)
  if n.im:
   w,H,x0,y0,b,_=parts[n.im];s=b[b.index('>')+1:-6]
  s+=''.join(walk(z) for z in n.children)
  if alpha!=1:s=group(s,'',f'opacity="{alpha}"')
  return at(s,x,y,r,k,h)
 return svg(1600,900,(box(0,0,1600,900,B)+walk(hint)+walk(root.children[0])) if onlyhint else walk(board))
def still():
 init()
 for i,n in enumerate(names[:3]):
  f=compose(i)
  (here/(n+'.svg')).write_text(f,encoding='utf8')
  render(f,1.2).save(preview/(n+'.png'))
  render(f,.70).save(checks/(n+'.png'))
if __name__=='__main__':still()
