from PIL import Image
from pathlib import Path
src=Image.open('Pigments.png').convert('RGB');out=Image.new('RGB',src.size)
for k,value in {43:1,51:.64,48:.52,49:.57,50:.49,25:.23,24:.18,26:.17,3:.18,4:.17,5:.12,28:.13,29:.15,15:.12,46:.18}.items():
 x=k%8*512;y=k//8*512
 out.paste(src.crop((x,y,x+512,y+512)).point(lambda x:x*value),(x,y))
out.save('Lantern.png')
