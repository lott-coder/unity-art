from resvg_py import svg_to_bytes
from pathlib import Path
ink='#172642';navy='#22395c';blue='#385479';t='#31c7be';o='#ff6029';w='#fff1d8';s='#ffd7bf';sh='#d2c2bc';b='#a24c4b'
def P(d,c=ink,l=.24):return f'<path d="{d}" fill="{c}" stroke="{ink}" stroke-width="{l}" stroke-linejoin="round"/>'
def C(x,y,r,c,l=.2):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{ink}" stroke-width="{l}"/>'
def g(a,x=0,y=0,sx=1,sy=1,r=0):return f'<g transform="translate({x},{y}) rotate({r}) scale({sx},{sy})">{a}</g>'
def sheet(name,a,width):
 a=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-width/2} -6 {width} 184" width="{width*8}" height="1472"><rect x="{-width/2}" y="-6" width="{width}" height="184" fill="#e4e9e7"/>'+a+'</svg>'
 Path(name+'.svg').write_text(a);Path(name+'.png').write_bytes(svg_to_bytes(svg_string=a))
disc=C(0,0,17,ink)+C(0,0,16,w)+C(0,0,15,o)+C(0,0,14,blue)+C(0,0,12,w)+''.join(g(C(0,-8.3,3,ink)+P('M-1 -14H1V-13H-1Z',t),r=i*60) for i in range(6))+C(0,0,5,ink)+C(0,0,3.5,o)+C(0,0,2,t)
hair=P('M-10 12Q-11 0 0 0Q11 0 11 12Q11 20 14 22L10 21L11 24L8 23L8 25L4 22L0 25L-4 23L-8 25L-8 22L-12 24L-11 20L-14 21Q-11 19 -10 12',navy)
clips=''.join(g(P('M-3 0H3V1.25H-3Z',o)+''.join(C(x,.6,.35,ink,0) for x in range(-2,3)),8,8+2*i,1,1,19) for i in range(2))
eye=P('M1.4 14Q3 11 6.6 12.7Q5 15.9 1.4 14',w)+C(4,13.5,1.32,t)+C(4,13,.8,ink)+C(3.5,13,.3,'white',0)+P('M1.4 14Q3 11 6 12.3L7 12L6 13Q3 12 1.4 14M2 11Q4 9 6 10Q4 9.7 2 11')
face=P('M-8 11Q-9 18 0 23.5Q9 19 8 11L7 4H-6Z',s)+eye+g(eye,sx=-1)+P('M-2 19Q0 19.6 2 18.7Q0 20 -2 19',b,.07)
bang=P('M-10 13C-10 -3 8 -5 10 10Q7 11 3 6L4 10L1 8L0 13L-1 9Q-3 12 -8 12L-6 10L-9 15L-8 21Q-11 17 -10 13',navy)+P('M-9 8Q-6 3 1 4L-3 5L-4 6L-5 5.5Z',blue,0)+P('M8 9Q8 17 5 21Q9 19 10 13',navy)
leg=P('M2 88L17 86Q18 100 16 113Q15 121 17 130Q19 135 16 148L15 161H8Q9 148 7 139L6 122Q0 102 2 88',s)+P('M8 143L17 143L16 156L8 156Z',navy)+P('M7 146L17 146L18 158Q21 165 19 171H6L7 155Z',w)+P('M8 148H16L15 160H9Z',navy)+P('M7 150L17 149V152L7 153Z',o)+P('M6 168H19V171H6Z',ink)
shorts=P('M-13 66H13Q19 77 18 94L2 95L0 89L-2 95L-18 94Q-19 77 -13 66Z',navy)+P('M-14 68H14V73H-14Z')+P('M-3 68H3V73H-3Z',o)
sleeve=P('M13 35Q18 27 24 36L35 57L34 61L37 64L24 70Q22 68 23 64L19 61L11 45Z',w)+P('M23 65L35 60L37 64L24 70Z',navy)+P('M21 46L28 43L31 49L23 52Z',o)
arm=P('M24 65Q30 80 36 86L39 97L44 100L45 91L43 80L34 60Z',s)+P('M34 83L41 78L45 88L39 92Z',navy)+sleeve
chest=P('M-5 29H5L18 35L12 66H-12L-18 35Z',ink)+P('M-4 22H4V29L0 37L-4 29Z',s)
j=P('M4 27L17 33Q22 43 15 51L17 64L4 62L3 48L6 35Z',w)+P('M5 27L13 33L7 40L8 42L3 54L5 36Z',sh)+P('M4 62L17 64V61L4 59Z',o)
tie=P('M-2 36L1 35L3 38L1 40L3 56L0 59L-2 56L-1 40Z',t)
base=leg+g(leg,sx=-1)+shorts+arm+g(arm,sx=-1)+chest
concept=hair+g(leg,4,0,.92,1)+g(leg,4,0,-1,.98)+g(shorts,sx=.92)+g(arm,-2,0,-.93,1)+g(chest,sx=.87)+g(j,-2)+g(j,-2,0,-.85)+g(tie,-3)+g(face,-2,0,.85)+g(bang,-1)+g(clips,-1)+g(arm,-5,0)+g(disc,27,69,.87,1,-10)+P('M-39 91Q-52 97 -41 109T-59 122Q-37 113 -44 105T-38 94Z',t)
sheet('Concept',g(concept,4),124)
front=hair+base+j+g(j,sx=-1)+tie+face+bang+clips+g(disc,34,70)
back=base+P('M-16 35L-14 64Q0 68 14 64L16 35L0 29Z',w)+P('M-15 35H15V43L0 49L-15 43Z',navy)+C(0,41,4,o)+P('M-2 38L3 41L-2 44Z',w)+hair+g(disc,-34,70)
side=P('M-3 16L4 18V33Q13 34 10 48L8 66Q17 75 11 96L4 122Q9 132 4 155H-4L-6 139L-8 121L-11 98L-11 75L-7 60L-11 38L-4 32Z',s)+P('M-9 65L9 65Q16 80 12 94H-12Z',navy)+P('M-4 28L8 32Q12 44 10 65L-11 62L-14 47L-11 38Z',w)+P('M-4 39L4 35L3 66L1 85L-6 101L-9 98L-5 80Z',s)+P('M-6 39Q-1 25 6 36L7 64H-7Z',w)+P('M-6 62H7V66H-6Z',navy)+P('M-8 8L-11 16L-9 17L-7 23L6 18V8Z',s)+g(hair,2,0,.86)+g(clips,-10)+P('M-4 143H4L6 154L7 171H-18Q-19 165 -11 163L-6 157Z',w)+P('M-6 149H6V153H-6Z',o)+P('M-18 167H7V171H-18Z')+P('M-15 53H-10V87H-15Z',navy)
grid=''.join(f'<path d="M-132 {z}h264" stroke="#90aaad" stroke-width=".14"/>' for z in (0,23,34,60,84,123,162,171))
sheet('Ortho',grid+g(front,-74)+side+g(back,74),264)
for nm,a in zip(['Front','Side','Back'],[front,side,back]):sheet(nm,a,112)
