import sys
from PIL import Image,ImageDraw
from pathlib import Path
p=Path(sys.argv[1])/'contact'
cells=[['Idle_0','M11_1_12','M11_1_15','M12_2_15','ParryMid_2','ParryEnd_4','Down_0'],['Idle_0','M22_1_12','M22_1_15','M21_1_15','ParryMid_2','ParryEnd_4','Down_0'],['Idle_0','M31_1_12','M31_1_15','M32_1_15','ParryMid_2','ParryEnd_4','Down_0'],['Idle_0','M41_1_12','M41_1_15','M41_2_15','ParryMid_2','ParryEnd_4','Down_0'],['M42_1_12','M42_1_15','M43_1_12','M43_1_15','M43_2_12','M43_2_15','Break_9'],['Idle_0','M51_1_12','M51_1_15','M52_1P2_15','ParryMidP2_2','ParryEndP2_4','DownP2_0'],['OpenScreen_14','M53_1P2_12','M53_1P2_15','M53_2P2_12','M53_2P2_15','M53_3P2_12','M53_3P2_15']]
out=Image.new('RGB',(7*248,7*213),'white');draw=ImageDraw.Draw(out)
for j,row in enumerate(cells):
 for k,c in enumerate(row):
  f=p/(str([0,1,2,3,3,4,4][j])+'_'+c+'.jpg');im=Image.open(f);im.thumbnail((246,197));out.paste(im,(k*248,j*213));draw.text((k*248+5,j*213+197),c,fill='black')
out.save(p.parent/'Look.jpg',quality=95)
