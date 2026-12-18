from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
from pathlib import Path
import sys
here=Path(__file__).parent
f=TTFont(here/'Noto.ttf')
# Chinese menu, keyboard, punctuation and arrows.
opt=subset.Options()
opt.name_IDs=['*']
opt.name_languages=['*']
opt.layout_features=['kern','locl']
cut=subset.Subsetter(options=opt)
cut.populate(unicodes=[*range(0x20,0x27ff),*range(0x3000,0x3100),*range(0x4e00,0xa000),*range(0xff00,0xfff0)])
cut.subset(f)
instantiateVariableFont(f,dict(wght=800),inplace=True)
for n in f['name'].names:
 if n.nameID in (1,2,3,4,6,16,17):
  n.string={1:'Backbeat Sans SC',2:'Regular',3:'BackbeatSansSC-ExtraBold',4:'Backbeat Sans SC',6:'BackbeatSansSC-ExtraBold',16:'Backbeat Sans SC',17:'Regular'}[n.nameID].encode(n.getEncoding())
f.save(Path(sys.argv[1])/'Type'/'BackbeatSans.ttf')
print(len(f.getBestCmap()),'glyphs')
