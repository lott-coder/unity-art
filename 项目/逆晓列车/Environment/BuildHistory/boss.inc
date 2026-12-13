    if boss:
        # The crown projects below and outside the playable square. No eye-level obstructions.
        for k in range(4):
            m=rot(z=90*k)
            for sign in LR:
                for j in range(5):
                    near=3.715+1.637*j
                    p=m@V((sign*near,half-.242,-.979))
                    box(p,(1.511,1.109,1.242),W,.157,m,.117,C)
                    beam(p+m@V((0,.312,-.216)),p+m@V((sign*.832,1.617+.311*(j%3),-2.384)),.486,G if j%2 else R,.309,b=.079)
                    box(p+m@V((0,.271,.617)),(1.122,.131,.124),YL,.043,m)
                for j in range(3):
                    ring((0,0,.018),r+1.03+.298*j,.114,.023,G if j!=1 else W,24,start=90*k+13+j*6,stop=90*k+73-j*4)
                for j in range(5):
                    a=90*k+45+sign*(j+1)*6.2
                    y=r+1.96
                    m1=rot(z=a)
                    prism(m1@V((0,y,.016)),[(-.304,0),(.304,0),(.165,.748),(.034,1.471-j*.189),(-.154,.648)],.025,R if j%2 else C,m1)
        for k in range(16):
            m=rot(z=22.5*k)
            prism(m@V((0,3.542,.022)),[(-.223,0),(0,-1.032),(.223,0),(0,.359)],.014,T,m)

