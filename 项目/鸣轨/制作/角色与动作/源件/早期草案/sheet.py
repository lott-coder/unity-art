from poses import *
def board(name,choices=None,scale=.45,cols=3):
    ims=[]
    for x in [0,1]:
        if not choices:values=motion(x)[name][1].items()
        else:values=[(idx,motion(x)[name][1][idx]) for idx in choices[x]]
        for t,d in values:
            im=render(paint(x,name,**d))
            bg=Image.new('RGB',im.size,'#948999' if x else '#92a4b2')
            bg.paste(im,mask=im)
            ims.append(bg)
            b=im.getbbox()
            if min(b[:2])<4 or b[2]>891 or b[3]>572 or b[3]>516:print(x,name,t,b)
        while len(ims)%cols:ims.append(bg)
    out=Image.new('RGB',(896*cols,576*(len(ims)//cols)))
    for i,m in enumerate(ims):out.paste(m,(896*(i%cols),576*(i//cols)))
    out.resize(tuple(round(n*scale) for n in out.size),Image.Resampling.LANCZOS).save(here.parent/'预览'/(name+'.png'))
if __name__=='__main__':board('Heavy')
