import json,numpy as np
from PIL import Image
from math import *
x,z=np.meshgrid(np.linspace(-36,36,1024),np.linspace(61,-31,1024))
# Ground radiance and local occlusion are evaluated in metres.
warm=np.zeros_like(x)
edge=warm.copy()
ao=warm.copy()
for X,Y,Z,r,w,c in json.load(open('核验/lamps.json')):
 warm+=np.clip(1-((x-X)**2+(z-Z)**2)/(r*.704)**2,0,1)**2
for key,X,Z,a,width,d,idx in json.load(open('核验/rooms.json')):
 A=radians(a);u=(x-X)*cos(A)+(z-Z)*sin(A);v=-(x-X)*sin(A)+(z-Z)*cos(A)
 edge+=np.clip(1-(v*.203)**2,0,1)*np.clip(1-(u/(width*.62))**4,0,1)
 for t in [-1,0,1]:
  warm+=.55*np.maximum(0,1-((u-t*min(1.51,width*.275))**2+(v-d+.95)**2)/4)**2
edge+=np.clip(1-((x/5)**2+((z+9.7)/7)**2),0,1)
for nm,X,Y,Z,w,h,l,a,b in json.load(open('核验/collision.json')):
 if not nm.startswith('Inside_') or Y-h/2>.1 or Y<0 or b:continue
 if abs(a)==90:w,l=l,w
 i=int((X+36)/72*1024);j=int((61-Z)/92*1024)
 r=int(w*7.3)+10;t=int(l*5.7)+10
 loc=np.s_[max(0,j-t):j+t,max(0,i-r):i+r]
 dx=np.maximum(0,abs(x[loc]-X)-w/2);dz=np.maximum(0,abs(z[loc]-Z)-l/2)
 ao[loc]=np.maximum(ao[loc],np.exp(-5*np.sqrt(dx*dx+dz*dz)))
Image.fromarray(np.uint8(np.clip(np.stack([warm,edge,1-ao],axis=2),0,1)*255)).save('源件/InteriorField.png')
