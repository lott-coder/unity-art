    if idx==0:
        # Horizon filled with lacquer-roofed steamer houses. Weather rolls across the water.
        shore=1038;water=Image.new('RGB',(W,H))
        wdraw=ImageDraw.Draw(water)
        for k in range(shore,H):
            q=(k-shore)/986
            wdraw.line((0,k,W,k),tuple(int(i) for i in col('253a60')*(1-q)**2+col('080f26')*(2*q-q*q)))
        shafts=[]
        for layer in range(3):
            near=[(43,48,92),(32,37,76),(19,27,57)][layer]
            z=shore+3*layer;u=0
            while u<W:
                w=random.randint(13,65);h=random.randint(12,59)*(1.65-layer*.35)
                if random.random()<.16:h*=1.5
                c=near;xx=u+w*.5
                wdraw.rectangle((u,z-h,u+w,z),c)
                wdraw.polygon([(u-5,z-h+2),(u-2,z-h-2),(xx,z-h-12),(u+w+4,z-h-2),(u+w+5,z-h+2)],c)
                if w>=32 and random.random()<.4:
                    for tier in range(random.randrange(1,4)):
                        y1=z-h-16*tier
                        wdraw.rectangle((xx-w*.31,y1-18,xx+w*.31,y1),c)
                        wdraw.polygon([(xx-w*.48,y1-15),(xx-w*.49,y1-21),(xx,y1-26),(xx+w*.49,y1-21),(xx+w*.48,y1-15)],c)
                        wdraw.line((xx-w*.37,y1-15,xx+w*.37,y1-15),(195,103,73),1)
                        wdraw.line((xx,y1-24,xx,y1-34),c,1)
                    wdraw.ellipse((xx-1,y1-35,xx+1,y1-33),(252,172,82))
                for a in range(u+3,u+w-3,7):
                    for b in range(z-7,int(z-h+1),-10):
                        if random.random()<.38:wdraw.rectangle((a,b,a+2,b+3),random.choice([(237,121,64),(227,182,118),(144,80,89)]))
                if layer==2:
                    if random.random()<.68:shafts.append((xx,random.randint(24,153)))
                    if random.random()<.33:
                        for i in range(8):
                            a=u+i*w/8;b=z-h-5+sin(i*pi/8)*7
                            wdraw.ellipse((a-1,b-2,a+1,b+1),(254,111,50))
                u+=w+random.randint(-1,14)
        mask=Image.new('L',(W,H));ImageDraw.Draw(mask).rectangle((0,shore,W,H),255)
        mask=ImageChops.lighter(mask,water.convert('L').point(lambda v:255 if v>1 else 0))
        img.paste(water,mask=mask)
        d=ImageDraw.Draw(img,'RGBA')
        for x1,h in shafts:
            for k in range(32):
                z=random.uniform(1,h);r=random.uniform(.5,4.5+z*.086);a=x1+random.uniform(-11,11)
                d.line((a-r,z+1046,a+r,z+1046),random.choice([(255,121,55,97),(254,178,82,123),(212,88,98,80)]),1)
        for j in range(3700):
            u=random.randrange(0,W);v=int(1046+random.random()**2*859);l=random.randint(3,49)
            d.line((u,v,u+l,v),random.choice([(230,238,249,23),(68,124,185,50),(10,25,48,59)]))
        for j in range(435):
            u=random.randrange(0,W);v=int(1046+random.random()**1.4*372)
            d.ellipse((u-2,v-3,u+2,v+2),(252,151,85,196))
            for k in range(6):d.line((u-k*.5,v+3+1.5*k,u+2+.5*k,v+3+1.5*k),(255,149,68,114-13*k))

