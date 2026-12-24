from ink import *
def mark(title,w=560,h=224):
 a=typeart(title,58,102,188,I,900,-14,-13,1.06)
 s=path('M1 77L492 5 472 31 550 18 407 164 21 216 83 169 0 170 211 121Z',R)
 s+=path('M21 180L514 45 431 163 7 204 67 181Z',M)
 s+=at(a,8,9)+at(a,2,3)
 s+=typeart(title,58,102,188,W,900,-14,-13,1.06)
 s+='<defs><clipPath id="cut">'+path('M0 219L543 40 460 225H0Z')+'</clipPath></defs>'+group(typeart(title,58,102,188,Y,900,-14,-13,1.06),'','clip-path="url(#cut)"')
 s+=path('M444 93L496 56 442 130Z M468 104L516 81 475 131Z',I)
 return s
def arrow(c=W):return path('M0 4H30L20 -8H35L54 10 35 28H20L30 16H0Z',c)
def key(label,w=68,c=W,k=24):
 return box(0,3,w,39,I,6)+box(0,0,w,38,c,5)+typeart(label,w/2,16,k,I,900,0,.2,.91,.5)
def design():
 for i,t in enumerate(['漫游','街区','操作']):
  s=typeart('0'+str(i+1),15,42,19,Y,800,-14)+typeart(t,49,35,40,W,900,-12,-2)+path('M136 27L165 20 143 33Z',M)
  art('Tab'+str(i),176,72,s)
  sel=path('M10 22L201 0 187 80 10 92Z',I)+path('M2 75L212 1 188 89 154 80 32 95 48 73Z',M)+path('M0 46L224 1 188 72 2 96 28 69Z',W)+path('M8 78L218 31 193 65 0 91Z',Y)+typeart('0'+str(i+1),32,57,23,R,900,-17)+typeart(t,69,49,49,I,900,-16,-3)
  sel+='<defs><clipPath id="cc">'+path('M3 78L219 31V78H3Z')+'</clipPath></defs>'+group(typeart(t,69,49,49,R,900,-16,-3),'','clip-path="url(#cc)"')
  art('Now'+str(i),224,100,sel)
  art('Track',720,155,path('M0 27L716 0 628 73 678 64 317 116 342 108 0 146Z',I)+path('M0 138L553 76 282 121 297 114 0 150Z',R))
  art('Title'+str(i),560,224,mark(t),zoom=1.6)
 for j,t in enumerate(['ROAM','LOOP','MOVE']):
  w=1400
  s=typeart(t,55,172,400,'#ff3525',900,-17,-24,.99)
  s+=dots('hx',1.45,5,W)+group(typeart(t,55,172,400,'url(#hx)',900,-17,-24,.99),'','opacity=".18"')
  art('Big'+str(j),w,370,s,zoom=1.15)
 s=path('M28 2H457L430 88H5Z',I)+path('M12 71L429 63 421 76 10 86Z',R)+path('M25 5H116L74 84H5Z',M)
 s+=at(arrow(I),36,30)+typeart('继续漫游',112,40,40,W,900,-11,0)+at(key('ENTER',96,Y,22),311,23)
 art('ResumeInk',460,94,s,zoom=1.75)
 loc=disk(20,20,18,W)+path('M5 31L20 50 35 30Z',W)+disk(20,20,8,I)
 s=path('M16 2H482L458 68H0Z',I)+at(loc,31,12,-2,.9)+typeart('站前街区',82,33,34,W,900,-12,2)+typeart('STATION',265,31,33,M,900,-13,-1,.91)+path('M416 24H459L451 32H414Z M414 36H441L431 45H411Z',R)
 art('StationTag',484,72,s)
 tag=path('M0 42L15 1H248L238 43Z',I)+typeart('开放都市',19,21,24,W,900,-11,2)+typeart('PAUSE',144,21,26,Y,900,-11,0,.95)
 art('Logo',250,45,tag)
 s=path('M16 0H531L511 66H0Z',I)+at(key('A',42),28,12)+at(key('D',42),79,12)+typeart('或',137,31,20,W,700)+at(key('←',44),176,12)+at(key('→',44),229,12)+typeart('切页',291,31,25,W,800)+at(key('Esc',63,M),364,12)+typeart('返回',441,31,25,W,800)
 art('Tips',534,68,s,zoom=1.75)
 s=path('M16 2H183L170 55H1Z',I)+at(key('Esc',60,W),21,7)+typeart('菜单',96,26,25,W,800)+path('M174 2H184L170 55H161Z',R)
 art('Entry',184,58,s)
 # diagonal edge / applied railway graphics
 s=dots('xx',1.35,5,'#794464')+path('M0 120L958 0V768H23L133 389Z',I)
 s+=path('M0 120L958 0V46L9 154Z M23 768L958 646V768Z','url(#xx)')
 s+=path('M0 120L754 15 489 67 10 145Z M753 718L956 660V704Z',R)
 s+=path('M72 246L938 80 842 151Z M125 428L18 768 33 768Z',M)
 art('CutRight',960,770,s,zoom=1.25)
 s=path('M0 154L885 10 733 159 877 140 676 712 0 776Z',I)
 s+=dots('tx',1.5,6,B)+path('M0 164L847 18 623 178 0 358Z M0 660L709 597 690 708 0 776Z','url(#tx)')
 s+=path('M0 145L884 10 577 84 0 190Z M829 155L877 140 674 711 701 558Z',R)+path('M0 702L702 658 0 756Z',M)
 art('CutLeft',888,780,s,zoom=1.3)
 # express arc with terminal stripes
 s=path('M0 448 Q450 -34 1516 10 Q632 34 363 324 L441 302 319 380 223 379 250 355Z',R)+path('M21 448Q576 4 1474 12Q557 25 49 447Z',Y)+path('M28 452Q685 27 1536 13Q746 29 89 448Z',M)
 art('Switchback',1540,456,s,zoom=1.25)
 s=path('M0 151L1175 0 1652 29 278 113 351 129Z',R)+path('M95 149L1265 11 1508 23Z M855 108L1600 44 1585 56Z',Y)+path('M30 159L1556 27 1600 40 413 132Z',M)
 art('Rush',1660,171,s,zoom=1.2)

def guide():
 # diagram. separate active route tracks, landmarks & captions
 s=''
 for x,y,w,h in [(121,75,120,76),(268,76,55,75),(425,74,123,66),(563,74,81,66),(123,179,110,65),(254,179,69,65),(430,187,120,58),(577,189,68,55),(121,302,66,65),(209,306,101,60),(432,302,122,64),(568,303,72,63)]:
  s+=at(box(0,0,w,h,B,3),x,y)
 s+=box(2,250,726,48,'#493353')+line('M4 274H720',V,3,'stroke-dasharray="20 13"')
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
 art('Marker',490,60,path('M10 5H490L468 56H0Z',R)+typeart('STATION DISTRICT',34,25,33,W,900,-14,1)+path('M399 15L420 15 407 44H386Z M432 15H453L440 44H419Z',I))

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

