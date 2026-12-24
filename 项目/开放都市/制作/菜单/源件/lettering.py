from ink import *
def key(label,w=68,c=W,k=24):
 return box(0,1,w,38,c,3)+typeart(label,w/2,16,k,I,900,0,.2,.91,.5)
def design():
 for i,t in enumerate(['漫游','街区','操作']):
  s=typeart('0'+str(i+1),7,22,15,M,850,-9)+typeart(t,38,26,31,W,765,-5,1)
  art('Tab'+str(i),134,60,s)
  s=path('M2 57Q77 54 162 19L143 56Q73 68 2 66Z',R)+path('M4 59Q13 9 52 9L171 3Q165 58 133 58Z',W)
  s+=typeart('0'+str(i+1),27,32,15,R,900,-11)+typeart(t,52,31,36,I,845,-7,-2)
  s+=path('M134 24Q145 14 152 23Q145 35 134 24Z',R)
  art('Now'+str(i),178,72,s)
  big=typeart(t,62,123,213,W,785,-8,-9,1.08)
  big+='<defs><clipPath id="split">'+path('M0 181Q148 211 298 160T560 158V271H0Z')+'</clipPath></defs>'+group(typeart(t,62,123,213,'#c0cafa',785,-8,-9,1.08),'','clip-path="url(#split)"')
  art('Title'+str(i),565,258,big,zoom=1.7)
 art('Track',548,87,path('M0 8H527Q518 70 467 70L0 79Z',I,'opacity=".94"'))
 s=path('M2 91Q223 84 454 51L432 69Q296 90 2 91Z',R)+path('M4 84Q11 5 66 5L461 4Q455 68 399 72Z',W)
 s+=path('M35 36H82L64 22 70 21 91 37 67 54 61 53 81 40H35Z',R)+typeart('继续漫游',109,36,39,I,810,-6,0)+typeart('ENTER',312,34,24,I,900,-9,1)
 art('ResumeInk',475,94,s,zoom=1.8)
 train=box(0,5,36,31,W,8)+box(5,11,26,10,I,2)+disk(9,28,3,I)+disk(26,28,3,I)+path('M9 34H26L35 43H28L24 39H12L8 43H0Z',W)
 art('StationTag',310,54,at(train,6,1,-1,.9)+typeart('站前街区',58,20,26,W,850,-10,7)+path('M224 18L302 14 222 22Z',R))
 s=at(key('A',36),3,6)+at(key('D',36),44,6)+line('M105 9L94 43',M,2)+at(key('←',39),119,6)+at(key('→',39),163,6)+typeart('切页',217,23,22,W,750)+at(key('Esc',60),301,6)+typeart('返回',375,23,22,W,750)
 art('Tips',459,55,s,zoom=1.5)
 art('Entry',184,58,path('M16 2H183L170 55H1Z',I)+at(key('Esc',60,W),21,7)+typeart('菜单',96,26,25,W,800)+path('M174 2H184L170 55H161Z',R))


def guide():
 # diagram. separate active route tracks, landmarks & captions
 s=''
 for x,y,w,h in [(121,75,120,76),(268,76,55,75),(425,74,123,66),(563,74,81,66),(123,179,110,65),(254,179,69,65),(430,187,120,58),(577,189,68,55),(121,302,66,65),(209,306,101,60),(432,302,122,64),(568,303,72,63)]:
  s+=at(box(0,0,w,h,B,3),x,y)
 s+=box(2,250,726,48,'#22246d')+line('M4 274H720',V,3,'stroke-dasharray="20 13"')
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
  if name=='Walk':k=''.join(at(key(c,43,W,27),i*50,0) for i,c in enumerate(word))
  else:k=key(word,width,W,26)
  art('Key'+name,width,44,k,zoom=1.75)
 art('Rule',635,12,path('M0 7L625 4 630 6 0 8Z',M,'opacity=".39"')+path('M0 4H25L19 9H0Z',R))

def clockart():
 s=path('M14 3H165L149 55H0Z',I)+disk(35,29,15,Y)+disk(35,29,12,I)+line('M35 19V29L42 32',W,3)
 art('Watch',166,58,s)
 s=path('M0 73L12 48 318 29 302 63Z',R)+path('M30 2H333L301 59 5 66Z',W)+disk(45,35,18,I)+line('M45 21V35L55 39',W,4)
 s+=typeart('调整时间',76,33,33,I,830,-6,1)+typeart('ENTER',226,29,19,I,900,-9,1)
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


