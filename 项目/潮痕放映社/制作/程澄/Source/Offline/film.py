part='Leader'
S=bones['Hand.R'][1]+A([-1.17,-5.01,-8.78]);origin=bone('FilmOut','Hand.R',S,S-Y*3)
# a tangible strip, pinched under thumb and index. Perforations are actual windows.
for i in range(9):
 name='Leader%02d'%i if i!=8 else 'FilmTip';bone(name,origin if not i else 'Leader%02d'%(i-1),S-Y*i*5,S-Y*(i+1)*5)
 if i==8:break
 def sw(x,y,z):
  t=np.clip((S[1]-y)*.2,0,8);j=min(int(t),7)
  return W('Leader%02d'%j,'Leader%02d'%(j+1) if j<7 else 'FilmTip',t-j)
 def strip(z1,z2,d1,d2,k,xx=0):
  a=S-Y*(i*5+d1)+X*xx;b=S-Y*(i*5+d2)+X*xx
  grid([[a+Z*z1,a+Z*z2],[b+Z*z1,b+Z*z2]],k,sw,False,False)
  grid([[a+Z*z1-X*.066,a+Z*z2-X*.066],[b+Z*z1-X*.066,b+Z*z2-X*.066]],k,sw,False,False,True)
 strip(-1.18,1.18,0,5,'teal')
 strip(-1.01,1.01,.23,4.77,'glow',.05)
 for s in [-1,1]:
  strip(1.72*s,1.98*s,0,5,'shiny')
  for j in range(3):strip(1.16*s,1.75*s,1.667*j,1.667*j+.69,'glow')

