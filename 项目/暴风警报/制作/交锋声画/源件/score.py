"""零号防潮闸组曲。每个字符串用 16 格/小节，格式为起点:音高:长度。"""
from band import *
import mido
# lead sheets. Question: D, A, C, Bb, A — answer: F, G, E, D.
A=[
'0:74:2 3:81:2 6:84:4 10:82:1 11:81:3 14:77:2',
'0:79:3 4:76:2 6:74:6 13:72:1 14:74:2',
'0:77:2 3:84:2 6:86:4 10:84:1 11:81:3 14:79:2',
'0:76:3 3:79:1 4:81:4 9:79:2 11:76:2 14:72:2',
'0:74:2 3:81:2 6:84:4 10:82:1 11:81:3 14:77:2',
'0:79:2 3:82:1 4:86:6 11:84:2 14:82:2',
'0:81:4 4:79:2 6:77:2 8:76:4 12:74:2 14:72:2',
'0:73:6 7:69:2 10:73:2 12:76:2 14:81:2']
Bpart=[
'2:69:2 4:72:1 6:74:4 11:69:2 14:77:2',
'1:76:2 4:72:2 8:69:1 10:67:2 12:65:3',
'2:67:3 6:69:1 7:70:3 11:69:1 12:67:3',
'0:64:6 10:64:2 12:67:2 14:72:2',
'0:74:6 7:72:1 8:70:4 12:69:1 14:70:2',
'2:69:2 5:65:2 8:69:3 12:72:2 14:74:2',
'0:75:6 6:77:2 8:75:3 12:74:4',
'1:73:3 5:69:1 6:73:2 8:76:3 12:79:4']
Cpart=[
'0:86:6 6:84:2 8:81:3 12:77:4',
'0:79:3 4:81:1 5:82:5 10:81:2 12:77:2 14:74:2',
'0:77:5 5:79:1 6:81:2 8:84:5 13:81:1 14:84:2',
'0:88:8 11:84:1 12:82:2 14:81:2',
'0:82:5 6:81:2 8:79:4 12:81:2 14:82:2',
'0:81:6 6:77:2 8:74:3 12:72:4',
'0:70:2 2:74:2 4:77:2 6:79:2 8:82:2 10:84:2 12:86:4',
'0:85:5 6:81:3 9:79:2 11:76:2 14:73:2']
Tide=['0:74:7 9:81:5','2:84:5 8:82:3 12:81:3','0:77:4 6:79:3 10:76:5','0:74:11 14:72:2','0:74:6 8:77:5','0:81:5 6:79:3 10:77:4','0:76:5 6:72:3 10:74:6','0:73:9 12:69:3']
Solo=['0:74:2 2:77:2 4:81:2 6:86:4 10:84:2 12:81:2 14:77:2','0:79:3 3:81:1 4:82:2 6:84:2 8:86:5 13:84:1 14:82:1 15:81:1',
'0:79:3 3:76:1 4:72:2 6:76:2 8:79:1 9:81:1 10:84:3 14:88:2','0:89:7 7:88:1 8:86:2 10:84:2 12:81:2 14:77:2',
'0:79:4 4:74:1 5:77:1 6:79:2 8:82:4 12:81:2 14:79:2','0:77:3 3:74:1 4:72:1 5:74:1 6:77:2 8:81:4 12:84:4',
'0:87:5 6:86:2 8:84:2 10:82:2 12:79:2 14:75:2','0:76:3 3:79:1 4:81:5 10:76:1 11:79:1 12:81:2 14:85:2']
# bass roots, upper voicings
Ch={'d':(26,57,62,65,69),'b':(34,58,62,65,69),'c':(36,55,60,64,67),'f':(29,57,60,65,69),'a':(33,57,61,64,67),'g':(31,55,58,62,65),'e':(27,55,58,63,67),'D':(26,57,62,66,69)}
ha='dbfcdbca'; hb='dfgcbfea';hc='dbfcb dga'.replace(' ','');hs='dbcfgdea'
# (harmony, tune, mode, voice, transpose)
tracks={
 'Battle':(160,-20.7,[(ha,A,3,'lead',0),(hb,Bpart,2,'wire',0),(hc,Cpart,4,'lead',0),(ha,Tide,1,'reed',0),(hs,Solo,3,'lead',0),(hb,Bpart,2,'horn',-12),(hc,Cpart,4,'lead',0),(ha,A,4,'lead',0),(ha,A,5,'reed',0)]),
 'Select':(120,-20.3,[(ha,Tide,0,'horn',-12),(ha,A,6,'wire',0)]),
 'Pause':(90,-23,[(ha,Tide,-1,'keys',-12)]),
 'Result':(120,-20.3,[(hc,Cpart,6,'reed',-12),('dbfcgbcD',A,0,'wire',0)])}
kitMap={'snare':38,'rim':37,'hat':42,'open':46,'ride':51,'crash':49,'rail':56,'tom0':50,'tom1':47,'tom2':43,'kick':36}
gm={'bass':34,'left':30,'right':30,'muteL':28,'muteR':28,'lead':29,'harmony':29,'air':89,'horn':60,'keys':4,'wire':25,'reed':75,'bell':10}
def writeMIDI(notes,tempo,name):
 file=mido.MidiFile(ticks_per_beat=480)
 head=mido.MidiTrack();file.tracks.append(head);head.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(tempo)))
 for idx,(v,l) in enumerate(notes.items()):
  tr=mido.MidiTrack();file.tracks.append(tr);ch=9 if v=='kit' else list(gm).index(v)+(list(gm).index(v)>=9)
  tr.append(mido.MetaMessage('track_name',name=v))
  if v in gm:tr.append(mido.Message('program_change',channel=ch,program=gm[v]))
  a=[]
  for b,n,k,p in l:
   a.extend([(round(b*120),1,n,min(123,round(42+105*p))),(round((b+k)*120),0,n,0)])
  prev=0
  for stamp,on,n,vel in sorted(a):
   tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=n,velocity=vel,time=stamp-prev));prev=stamp
 d=B/'乐谱';d.mkdir(exist_ok=True)
 file.save(d/(name+'.mid'))
def score(name):
 tempo,lu,parts=tracks[name]; u=15/tempo;N=round(128*len(parts)*S*u);notes={}
 rng=random.Random(5531);jitter=rng.uniform
 def zero():return np.zeros((N,2),np.float32)
 bed=zero();tune=zero();kit=zero();rhythm=zero()
 def play(v,n,start,k,ll,p=0,var=None):
  if var is None:var=rng.randrange(3)
  note=n-12 if v in ('lead','harmony') else n if v in gm else kitMap[v]
  notes.setdefault(v if v in gm else 'kit',[]).append((bar*16+start,note,k,ll))
  stamp=(bar*16+start)*u+jitter(-.003,.003)
  if v in gm:
   x=voice(v,n,round(k*u,4),var)
   if v in ('bass','left','right','muteL','muteR'):out=rhythm
   elif v in ('keys','air'):out=bed
   else:out=tune
  else:
   x=drum(v,var);out=kit
  panadd(out,x,stamp,ll*jitter(.91,1.05),p,True)
 for part,(h,mel,mode,v,trans) in enumerate(parts):
  for j,c in enumerate(h):
   bar=part*8+j;r,*chord=Ch[c]
   busy=mode in [2,3,4,5];full=mode in [3,4];fill=j==7 or j==3 and mode==4
   for idx,n in enumerate(chord):
    play('air',n,0,16,.051 if busy else .092,[-.88,.44,-.53,.82][idx])
   if not full:
    for z in ([0,6,10,14] if mode==-1 else [0,3,6,8,10,12,14] if j%2==0 else [0,2,6,9,12,14]):
     p=[0,2,1,3,2,1,2,3][(z//2+j)%8]
     play('keys' if mode in [0,-1,6,1] else 'wire',chord[p]+(12 if j%2 or z%3==0 else 0),z,6 if mode!=2 else 2,.073 if busy else .094,(-1)**p*.63)
   if mode==-1 or mode==0:
    play('horn' if mode==-1 else 'bass',r+(12 if mode==-1 else 0),0,13,.12 if mode==-1 else .18)
    if mode==0:play('bass',r+7,14,2,.106)
   else:
    hits=([0,3,6,9,12,14] if j%2==0 else [0,2,4,6,8,11,14,15]) if mode in [3,5] else [0,2,4,6,8,10,12,14] if mode==4 else [0,3,6,8,11,14] if mode in [2,6] else [0,6,12]
    if fill:hits=[0,3,6,8,10,12,13,14,15] if mode!=1 else [0,8,10,12,14]
    if mode==5 and j>=6:hits=[0,3,6,8] if j==6 else [0,3,6]
    for l,z in enumerate(hits):
     k=(hits+[16])[l+1]-z
     n=r+(12 if z in [6,14] and not full else 7 if z in [10,11] else 0)
     if z==15:n=Ch[h[(j+1)%8]][0]-1
     play('bass',n,z,k*.83,.30 if busy else .22)
     if mode in [2,3,4,5]:
      power=(z in ([0,6,12] if j%2==0 else [0,4,11]) if mode!=4 else z in [0,6,12])
      if mode==5 and j>=6:power=True
      for side in [0,1]:
       typ=('left','right') if power else ('muteL','muteR')
       play(typ[side],r+12,z+.063*side,k*(.96 if power else .79),(.195 if power else .16)*(.69 if mode==2 else 1),(.82 if side else -.82))
   # original melody plus counter-rhythm
   for item in mel[j].split():
    z,n,k=map(int,item.split(':'));n+=trans
    if mode==5 and j==7 and z>=7:continue
    if name=='Result' and part==1 and j==7:n=74;z=0;k=14
    level={'lead':.251,'wire':.217,'horn':.16,'keys':.16,'reed':.22}[v]
    play(v,n,z,k*.91,level,-.068)
    if v=='lead' and (mode==4 and j in [0,1,4,5,6] or part==7):
     third={0:9,1:9,2:10,3:0,4:0,5:2,7:4,9:5,10:7}.get(n%12,(n-3)%12)
     play('harmony',n-(n-third)%12,z+.066,k*.86,.098,.48)
    if mode in [5,6] or mode==2 and v=='horn':
     play('wire' if mode==2 else 'bell',n+(12 if v=='horn' else 0),z+.07,k+.45,.11,.36)
    if name=='Result' and part==1 and j==7:break
   if mode in [1,0,6] and j%2==1:
    for l,z in enumerate([7,10,12,14]):play('bell',chord[l]+12,z,4,.072,-.4 if l%2 else .63)
   # kit. half-time bridge and displaced snare pickups
   def drumhit(d,z,vol,p=0):play(d,0,z,1,vol,p)
   if mode==-1:continue
   if j in [0,4] and busy:drumhit('crash',0,.199,(-1 if j else 1)*.48)
   if mode in [0,1]:
    for z in [0,10]:drumhit('kick',z,.28)
    drumhit('rim',8,.21,.14)
    for z in [2,6,10,14]:drumhit('hat',z,.084,-.4)
    if j%2==0:drumhit('rail',0,.126,.36)
    if not fill:continue
   else:
    kickpts=[0,3,6,8,11,14] if mode in [3,5] and j%2==0 else [0,2,7,8,10,14] if mode==4 else [0,6,8,11] if j%2 else [0,3,6,10]
    if mode==5 and j==7:kickpts=[0,3,6]
    for z in kickpts:
     if not fill or z<10:drumhit('kick',z,.54 if busy else .39)
    for z in ([4,12] if mode!=5 else [8]):
     if not fill or z<8:drumhit('snare',z+.046,.45 if busy else .34,.072)
    if j%2 and not fill:drumhit('snare',15,.115,.13)
    for z in range(0,12 if fill else 16,2):
     d='ride' if mode==4 else 'open' if z==14 or z==6 and j%2 else 'hat'
     drumhit(d,z,.137 if z%4==0 else .093,-.37 if d!='ride' else .5)
    if mode in (5,2,6):
     for z in [0,6,11]:drumhit('rail',z,.082,.5)
    if not fill and j%4==2:
     for z in [11,13,15]:drumhit('hat',z,.053,-.39)
   if fill:
    for z,d in zip([8,9,10,11,12,14,15],['snare','snare','tom0','tom0','tom1','tom2','kick']):
     if mode==5 and j==7 and z<12:continue
     drumhit(d,z,.32*(.63 if mode in [0,1] or z in [9,11] else 1),.35*(z-11)/4)
 writeMIDI(notes,tempo,name)
 # circular effects sends and rhythmic ducking
 beat=np.arange(round(4*u*S))/S
 pulse=np.tile(1-.14*np.exp(-beat/.08),N//len(beat)).astype('float32')
 bed*=pulse[:,None];rhythm*=pulse[:,None]
 bed=room(bed,1.9,.029,.51,4300,True)
 kit=room(kit,.64,.011,.19,6080,True)
 for n,amount in [(6,.19),(12,.091)]:
  tune+=np.roll(tune[:,::-1],round(n*u*S),axis=0)*amount
 tune=room(tune,1.16,.021,.26,5600,True)
 mix=kit+bed+tune+rhythm
 # protect the shackle chime
 mix-=q(mix,2324,2.6).astype('float32')*.26
 mix=np.tanh(mix*1.57)
 mix=filt(np.concatenate((mix[-S:],mix)),27,'high')[S:].astype('float32')
 print(name,tempo,round(N/S,3),'bus rms dBFS',np.round([db(rms(x)) for x in (kit,bed,tune,rhythm)],2),flush=True)
 wav('Music',name,mix,-5,lu)
if __name__=='__main__':
 for name in sys.argv[2:] or tracks:
  score(name)
