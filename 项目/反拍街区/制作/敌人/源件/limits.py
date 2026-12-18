from check import *
from io import BytesIO
from PIL import Image
def image(k,p,unit=1,rim=True):
    # only render from hand-authored SVG, keep the root even outside visible silhouettes
    data=svg(ink(k,p,rim=rim),440,400,220,318)
    pic=Image.open(BytesIO(resvg_py.svg_to_bytes(svg_string=data,zoom=unit,skip_system_fonts=True)))
    box=pic.getbbox()
    return pic,box
if __name__=='__main__':
    for k in roles:
        print(k)
        for name,(n,loop,frames) in lib[k].items():
            bounds=[(t,*image(k,p)[1]) for t,p in frames.items()]
            limits=min(x[1]for x in bounds),min(x[2] for x in bounds),max(x[3] for x in bounds),max(x[4] for x in bounds)
            issues=[(t,d-318) for t,a,b,c,d in bounds if d>325 or a<2 or b<2 or c>=438]
            if issues or name=='Idle':print(name,limits,issues)

