from river import *
def gettile(folder,rec,i,which):
    name,sec,N,w,h,k,order,kind=rec
    cols=math.ceil(math.sqrt(N*h/w))
    w//=1+which;h//=1+which
    x=i%cols*(w+4)+2;y=i//cols*(h+4)+2
    key=['Ink','Light'][which]
    with Image.open(folder/(name+'_'+key+'.png')) as a:return a.crop((x,y,x+w,y+h))
def sample(folder):
    dst=Image.new('RGB',(1200,960),'#111c2b')
    for j,r in enumerate(records):
        x=j%4*300;y=j//4*192
        im=Image.new('RGBA',(300,192),['#142333','#674536','#183448','#233237'][(j+j//4)%4])
        for which in (1,0):
            tile=gettile(folder,r,round(r[2]*(.62 if r[7]=='hold' else .19)),which)
            k=min(296/r[3],(185 if r[7].startswith('face') else 300)/r[4],79/r[5])
            w,h=round(k*r[3]),round(k*r[4]*(1 if r[7].startswith('face') else .582))
            im.alpha_composite(tile.resize((w,h)),((300-w)//2,(192-h)//2))
        dst.paste(im,(x,y))
    dst.save(folder.parent/'review.png')
if __name__=='__main__':sample(Path(sys.argv[1]))
