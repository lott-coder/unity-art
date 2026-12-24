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
 actors();city.skyline();lettering.design();lettering.guide();lettering.clockart(); allnodes.clear();stageNodes.clear()
 root=N(None,'StationPause')
 clk=root.art('Watch',1398,31,name='Clock',active=False)
 clk.txt('Time','18:00',98,26,27,W,101)
 hint=root.art('Entry',1381,93,name='Hint',active=False)
 board=root.add('Board',wh=(1600,900))
 stage=board.add('Stage')
 scene=stage.add('Scene',cb=True)
 scene.art('Dusk')
 scene.art('Veil',cb=True)
 sky=scene.add('Surface')
 for name in ['LastSun','Skyline','Signal','Express','Viaduct','Switchback','Rush','Pavement']:sky.art(name)
 scene.art('Wind')
 for i in range(3):scene.art('Air'+str(i))
 a=stage.add('Roam',cb=True)
 a.art('StationTag',139,267,-7)
 a.add('RoamHeadline',78,345,a=-7,k=1.08).art('Title0')
 a.art('ResumeInk',128,645,-6,1.05,name='Resume',action=True)
 b=stage.add('District',cb=True)
 b.art('CutRight',686,70)
 b.add('DistrictHeadline',786,100,a=-7,k=.67).art('Title1')
 b.art('Marker',1188,164,-7,.71)
 b.art('DistrictLines',768,253)
 for name,s,x,y,size,c,w in [('Street','商店街',1196,305,29,Y,120),('Cross','斑马线',1213,526,25,W,120),('Bridge','步行天桥',1364,513,24,W,140),('Ramp','右侧缓坡',1366,654,24,Y,160),('Lane','左侧巷',924,439,27,M,134),('Back','绕回广场',931,476,22,W,154),('Plaza','钟塔广场',1125,696,32,W,196)]:
  b.txt(name,s,x,y,size,c,w)
 b.txt('Legend','过街去商店街，或上桥看街景。',977,785,22,W,370)
 b.art('SetTime',1185,735,-3,name='Adjust',action=True)
 c=stage.add('Controls',cb=True)
 c.art('CutLeft',0,43)
 c.add('ControlsHeadline',72,162,a=-8,k=.68).art('Title2')
 c.txt('Keyboard','PC   /   键盘与鼠标',622,256,25,M,270,-9)
 for i,(k,s,sub) in enumerate([('Walk','相对镜头方向行走','松开方向键停稳'),('Run','按住跑步','松开 Shift 改走'),('Camera','移动鼠标转动视角',''),('Jump','在地面起跳','可原地跳，也可带速度跑跳')]):
  v=370+i*93
  row=c.add('Line'+str(i),91,v)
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
 stage.art('Ripple',cb=True)
 stage.art('Flare',cb=True)
 actor=stage.add('CenYe')
 actor.art('Splinter',name='NearCargo',cb=True)
 actor.art('FlashInk',name='NearSleeve',cb=True)
 track=actor.add('Nape',cb=True)
 for f in keyframes:
  if not f.startswith('In'):track.art(f,name='Cel_'+f,cb=True)
 for id in stills:
  gr=actor.add(id,cb=True)
  gr.art(id,name='Portrait'+id,cb=id=='Dive')
  if id=='Dive':
   dive=gr.add('Descent',cb=True)
   for f in keyframes:
    if f.startswith('In'):dive.art(f,name='Cel_'+f,cb=True)
   gr.art('Ripple',name='Break',cb=True)
   gr.art('Air1',name='Foam',cb=True)
 actor.art('Spark',name='Glance',cb=True)
 actor.art('Air2',name='Spray',cb=True)
 tabs=board.add('Tabs')
 tabs.art('Track',0,22)
 for i,id in enumerate(names[:3]):
  tab=tabs.art('Tab'+str(i),45+148*i,38,-3,name=id,action=True)
  tab.art('Now'+str(i),-17,-5,-1,name='Selected',active=i==0)
 tabs.art('Logo',1304,33,-2)
 tabs.art('Tips',74,808,-1)
def compose(i,d,onlyhint=False):
 def walk(n):
  if n.id.startswith('Cel_') and n.im!=d.get('_frame'):return ''
  v=d.get(n.id,n.xy) if n.path.startswith('Board/Stage/') and not n.path.startswith('Board/Stage/Time/') else n.xy
  x,y,r,k,h=v[:5]; alpha=v[5] if len(v)>5 else 1.
  if (n.id in ('Descent','Break','Foam') and n.id not in d) or n.id=='Tabs' and i==3 or n.id=='Selected' and n.parent.id!=('Dusk' if i==3 else names[i]) or not k or alpha<.001:return ''
  s=''
  if n.label:
   t,size,c=n.label
   s=typeart(t,0,0,size,c,800,anchor=.5)
  if n.im:s=form(d.get('_frame',n.im) if n.id=='Nape' else n.im)
  s+=''.join(walk(z) for z in n.children)
  if alpha!=1:s=group(s,'',f'opacity="{alpha}"')
  return at(s,x,y,r,k,h)
 return svg(1600,900,(box(0,0,1600,900,B)+walk(hint)+walk(root.children[0])) if onlyhint else walk(board))
