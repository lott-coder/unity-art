from ink import *
def key(label,w=68,c=W,k=24):
 return box(0,1,w,38,c,3)+typeart(label,w/2,16,k,I,900,0,.2,.91,.5)
def design():
 for i,t in enumerate(['漫游','街区','操作']):
  s=typeart(t,36,26,32,W,900,-11,1)
  art('Tab'+str(i),134,60,s)
  s=path('M1 53L28 9 170 2 136 59 11 66Z',R)+path('M0 48L21 16 174 0 151 52 6 65Z',W)
  s+=typeart(t,45,31,39,I,900,-15,-1)
  s+=path('M118 35L154 9 138 33Z',R)
  art('Now'+str(i),178,72,s)
  big=typeart(t,62,123,220,W,900,-15,-19,1.08)
  big+='<defs><clipPath id="split">'+path('M20 230L546 114V271H0Z')+'</clipPath></defs>'+group(typeart(t,62,123,220,'#cec6ff',900,-15,-19,1.08),'','clip-path="url(#split)"')
  art('Title'+str(i),565,258,big,zoom=1.7)
 art('Track',548,87,path('M0 8H527L477 69 0 83Z',I,'opacity=".94"'))
 s=path('M28 8H455L421 87H0Z',R)+path('M5 83L27 1H472L432 72Z',W)
 s+=path('M31 30H66L60 17 91 36 49 55 57 41H29Z',R)+typeart('继续漫游',109,36,40,I,900,-13,0)+typeart('ENTER',312,34,24,I,900,-9,1)
 art('ResumeInk',475,94,s,zoom=1.8)
 art('StationTag',446,61,disk(19,26,15,R)+disk(19,26,5,W)+typeart('站前街区',52,25,29,W,800,-8,6)+typeart('STATION',231,24,26,'#ffc0b3',900,-8,2))
 art('Logo',246,54,path('M17 8H245L230 45H1Z',I)+typeart('开放都市',26,25,21,W,900,-10,3)+typeart('PAUSE',150,25,20,T,900,-10))
 s=at(key('A',40),3,6)+at(key('D',40),49,6)+typeart('或',105,24,19,W,700)+at(key('←',44),134,6)+at(key('→',44),184,6)+typeart('切页',248,24,23,W,800)+at(key('Esc',60),326,6)+typeart('返回',400,24,23,W,800)
 art('Tips',459,55,s,zoom=1.5)
 art('Entry',184,58,path('M16 2H183L170 55H1Z',I)+at(key('Esc',60,W),21,7)+typeart('菜单',96,26,25,W,800)+path('M174 2H184L170 55H161Z',R))
 art('Marker',490,60,line('M0 30H84',R,6)+typeart('STATION DISTRICT',108,26,28,W,800,-13,2))
 art('CutRight',960,770,grad('fadeA',[(0,'#201953'),(100,'#15154c')])+path('M0 771L123 113 960 0V771Z','url(#fadeA)','opacity=".88"')+path('M124 112L719 32 119 130Z',R),zoom=1)
 art('CutLeft',906,780,grad('fadeB',[(0,'#24206f'),(100,'#16144f')])+path('M0 128L896 7 661 780H0Z','url(#fadeB)','opacity=".91"')+path('M0 118L896 7 0 145Z',R),zoom=1)


def guide():
 # diagram. separate active route tracks, landmarks & captions
 s=''
 for x,y,w,h in [(121,75,120,76),(268,76,55,75),(425,74,123,66),(563,74,81,66),(123,179,110,65),(254,179,69,65),(430,187,120,58),(577,189,68,55),(121,302,66,65),(209,306,101,60),(432,302,122,64),(568,303,72,63)]:
  s+=at(box(0,0,w,h,B,3),x,y)
 s+=box(2,250,726,48,'#39326e')+line('M4 274H720',V,3,'stroke-dasharray="20 13"')
 s+=line('M364 390V53',Y,12)
 s+=line('M348 242V304',W,55,'stroke-dasharray="4 6"')+line('M357 390V53',Y,8)
 s+=line('M357 188V46H98L67 77V358L99 390H357',M,9)
 s+=line('M357 390H480L679 322V231L481 162H357',R,15)+line('M357 390H480L679 322V231L481 162H357',Y,2)
 for x,y,a,c in [(357,342,-90,Y),(357,126,-90,Y),(152,46,180,M),(67,307,90,M),(200,390,0,M),(522,373,-20,R),(590,200,200,R),(679,260,-90,R)]:
  s+=at(path('M-13 -15L18 0 -13 15Z',c),x,y,a)
 s+=path('M656 230H704V326H656Z',R)+path('M664 235H696V321H664Z',I)+line('M680 239V317',R,24,'stroke-dasharray="4 7"')
 s+=disk(357,390,21,W)+disk(357,390,12,I)+disk(357,390,6,Y)+disk(357,162,14,W)+disk(357,162,8,I)
 clock=path('M0 69H45L39 59V21H43L24 1H19L1 21H6V59Z',W)+disk(22,32,13,I)+line('M22 23V33L28 36',W,3)+box(13,50,6,16,I)+box(25,50,6,16,I)
 s+=at(clock,291,310,0,.94)
 s+=at(path('M-25 22V-12L0 -25 25 -12V22H17V2Q0 -19 -17 2V22Z',Y),357,60)
 art('DistrictLines',730,425,s)
 for name,word,width in [('Walk','WASD',196),('Run','Shift',106),('Camera','鼠标',110),('Jump','Space',126)]:
  if name=='Walk':k=''.join(at(key(c,43,M,27),i*50,0) for i,c in enumerate(word))
  else:k=key(word,width,W,26)
  art('Key'+name,width,44,k,zoom=1.75)
 art('Rule',635,12,path('M0 7L618 4 630 7 605 8Z',V)+path('M0 4H25L19 9H0Z',R))

def clockart():
 s=path('M14 3H165L149 55H0Z',I)+disk(35,29,15,Y)+disk(35,29,12,I)+line('M35 19V29L42 32',W,3)
 art('Watch',166,58,s)
 s=path('M22 5H332L311 69H0Z',M)+path('M8 64L331 42 322 63 0 74Z',Y)+disk(45,35,19,I)+line('M45 21V35L55 39',M,4)
 s+=typeart('调整时间',76,33,34,I,900,-11,1)+at(key('ENTER',85,W,19),226,14)
 art('SetTime',335,75,s,zoom=1.7)
 for i,t in enumerate(['清晨','正午','黄昏','夜晚']):
  q=[Y,Y,R,M][i]
  icon=disk(31,35,11,q)+''.join(at(box(-1,-19,2,5,q),31,35,i*45) for i in range(8))
  if i in (0,2):icon+=box(9,35,48,24,I)+line('M10 35H52 M20 41H42',q,3)
  if i==3:icon=disk(29,32,14,q)+disk(36,25,12,I)+disk(47,36,2,W)
  s=path('M16 3H171L155 71H0Z',I)+icon+typeart(t,64,20,23,W,800)+typeart(['06:00','12:00','18:00','22:00'][i],64,47,24,q,900,-9)
  art('Mood'+str(i),172,74,s)
 art('Check',172,74,path('M0 62L159 61 156 71 0 74Z M140 3H171L165 32Z',M))
 art('TimeDial',362,110,path('M25 2H360L334 109H0Z',I)+path('M19 89L334 97 330 102H19Z',R))
 for id,t in [('Less','−'),('More','+')]:
  art(id,82,78,path('M18 0H81L63 77H0Z',Y)+typeart(t,42,35,50,I,900,-9,0,1,.5))
 for id,t,k,c in [('Commit','应用','ENTER',M),('Revert','取消','Esc',W)]:
  art(id,216,69,path('M16 3H215L199 66H0Z',c)+typeart(t,26,32,30,I,900,-11)+box(103,13,85,41,I,4)+typeart(k,145,32,21,c,900,-7,0,1,.5))
 s=path('M12 1H667L651 50H0Z',I)+typeart('←  →   每次 1 分钟     /     按住连调     /     Shift   每次 1 小时',26,23,22,W,800)
 art('Minutes',668,53,s)
 art('Rail',1600,161,path('M0 160V52L525 132 1483 17 1600 92V160Z',I)+path('M0 160V105L826 157 1600 89V160Z',R)+path('M0 157L978 159 1597 135V160H0Z',Y))
 art('Void',8,8,box(0,0,8,8,I),zoom=1)


