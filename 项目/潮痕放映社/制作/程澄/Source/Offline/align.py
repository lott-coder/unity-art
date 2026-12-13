from PIL import Image
import sys
a=Image.new('RGB',(560*4,920))
for i,n in enumerate(['Front','Side','Back','Angle']):
 p=Image.open(sys.argv[1]+'_'+n+'.png').convert('RGB')
 if i<3:p=Image.blend(p,Image.open(n+'.png').convert('RGB').resize(p.size),.36)
 a.paste(p,(560*i,0))
a.resize((1344,552)).save(sys.argv[1]+'_Align.png')
