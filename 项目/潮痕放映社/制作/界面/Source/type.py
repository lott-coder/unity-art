from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
# 胶片字幕数字
strokes=['abcdef','bc','abged','abgcd','fgbc','afgcd','afgcde','abc','abcdefg','abcdfg']
def letter(c):
 p=TTGlyphPen(None)
 def contour(x,y,u,v):
  cut=10
  for i,t in enumerate([(x,y+cut),(x,v-cut),(x+cut,v),(u-cut,v),(u,v-cut),(u,y+cut),(u-cut,y),(x+cut,y)]):
   (p.lineTo if i else p.moveTo)(t)
  p.closePath()
 if c.isdigit():
  for k in strokes[int(c)]:
   contour(*[(25,594,425,720),(292,350,425,685),(292,32,425,370),(25,0,425,125),(25,32,158,370),(25,350,158,685),(25,298,425,418)]['abcdefg'.index(k)])
 elif c=='-':contour(70,293,380,408)
 elif c=='.':contour(40,0,173,123)
 elif c=='/':
  p.moveTo((10,-52));p.lineTo((222,740));p.lineTo((334,740));p.lineTo((122,-52));p.closePath()
 return p.glyph()
def make():
 f=FontBuilder(1000,isTTF=True)
 c=' 0123456789-./'
 glyphs={'.notdef':letter(' '),**{'u%04X'%ord(a):letter(a) for a in c}}
 f.setupGlyphOrder(list(glyphs))
 f.setupCharacterMap({ord(a):'u%04X'%ord(a) for a in c})
 f.setupGlyf(glyphs)
 f.setupHorizontalMetrics({k:(470 if k!='u0020' else 200,g.xMin if hasattr(g,'xMin') else 0) for k,g in glyphs.items()})
 f.setupHorizontalHeader(ascent=850,descent=-150)
 f.setupNameTable(dict(familyName='Pier Figures',styleName='Regular',uniqueFontIdentifier='Pier Figures One',fullName='Pier Figures',psName='PierFigures'))
 f.setupOS2(sTypoAscender=850,sTypoDescender=-150,usWinAscent=850,usWinDescent=150)
 f.setupPost()
 f.setupMaxp()
 f.save('Print/Pier.ttf')
if __name__=='__main__':make()
