"""Offline, authored at 100 x 100. Output contains PNG only."""
import sys,resvg_py
from pathlib import Path
art=Path(sys.argv[1])
v=Path(__file__).parent/'Vector';v.mkdir(exist_ok=True)
j='#98e1d2'; g='#f1bd6a'; w='#fff1d3'; s='#dc7049'
def path(d,c=w):
    return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>'
def stroke(d,c=g,w=4):
    return f'<path d="{d}" stroke="{c}" stroke-linecap="round" stroke-linejoin="round" stroke-width="{w}" fill="none"/>'
def dot(x,y,r,c=g):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def out(name,part):
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 100 100">'+part+'</svg>'
    (v/(name+'.svg')).write_text(svg)
    (art/(name+'.png')).write_bytes(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True))
out('Bell',stroke('M40 17Q50 -2 60 17M29 29Q50 12 71 29M22 58L29 30M78 58L71 30',g,6)+path('M30 31Q50 48 70 31L76 57Q50 65 24 57ZM50 42L44 48L50 55L56 48Z')+path('M18 59Q50 72 82 59L91 74Q50 84 9 74Z',g)+dot(50,86,7)+stroke('M10 32L6 45M90 32L94 45',w,3))
out('Opera',path('M6 50Q26 32 50 48Q74 32 94 50Q74 44 50 61Q26 44 6 50Z',g)+path('M9 44L1 24Q17 33 39 18L50 6L61 18Q83 33 99 24L91 44Q67 24 50 38Q33 24 9 44Z')+path('M14 53L37 55L23 69L32 78H14ZM86 53L63 55L77 69L68 78H86Z',s)+stroke('M6 83H94M23 92H77',g,4))
out('Reed',path('M6 57Q41 70 94 57L81 72H22Z',g)+path('M15 57Q33 29 43 25L73 42L87 54ZM22 56L47 50L48 33Z')+stroke('M17 79Q43 74 60 80T92 78M9 90Q40 84 70 91',j,3)+stroke('M56 52L41 11L54 17',g,3)+dot(54,22,5,s))
out('Circulate',path('M47 4Q81 35 56 61Q23 44 47 4ZM10 25Q46 44 44 69Q15 65 10 25ZM90 25Q80 70 48 72Q60 42 90 25Z',j)+path('M2 60Q28 66 49 83Q62 68 98 58Q81 86 50 92Q12 84 2 60Z',g))
out('Breeze',path('M4 35Q46 33 60 13Q78 -3 88 18Q92 34 74 34Q68 30 72 26Q84 25 79 18Q73 12 65 22Q41 44 4 35ZM4 54Q34 47 71 50T93 30Q108 53 79 58Q54 51 4 54Z')+path('M8 67Q52 51 73 72C90 91 60 104 51 86Q68 91 67 80Q62 67 8 67Z',j)+dot(30,83,5))
out('SameBoat',path('M5 52Q42 69 95 52Q87 72 79 74H22Q13 69 5 52Z',g)+path('M49 8V55H18Q39 31 49 8ZM55 13L79 54H56Z')+stroke('M9 82Q36 75 54 82T93 82M23 93Q42 87 76 94',j,4))
out('BaseArt',path('M16 82Q47 78 89 9Q79 61 16 82ZM10 66L62 15L37 54ZM35 90Q77 66 84 45Q77 81 35 90Z')+path('M35 11L38 23L49 26L38 29L35 40L31 29L20 26L31 23ZM82 66L86 79L95 82L86 85L82 95L78 85L69 82L78 79Z',g))
out('WindStep',path('M5 48Q41 47 49 27L95 11L70 35L52 37L65 43L32 55Z')+path('M7 69Q50 49 78 53Q88 52 85 39Q102 43 89 57Q76 64 7 69ZM12 82Q70 61 78 77Q83 91 63 90Q78 70 12 82Z',j))
out('WaterStep',path('M5 45Q35 45 46 26L96 10L70 34L52 36L65 41L32 52Z')+path('M3 72Q40 75 60 54Q76 37 87 56Q69 50 68 67Q51 87 3 72ZM12 88Q64 83 88 67Q70 94 12 88Z',j)+dot(25,60,4)+dot(13,55,2))
out('TurnStep',path('M10 62Q0 20 41 12Q79 6 91 43Q72 17 45 24Q16 30 20 62L38 50L20 91L2 53Z',g)+path('M37 62Q60 61 72 47L96 41L78 68L71 63L62 75Z'))
out('WornMark',path('M8 45L37 58L92 9L41 89Z',j)+stroke('M8 66L40 96L89 49',g,3))

out('Skiff',path('M1 56Q41 65 99 51L85 69H22Z','#192a2b')+path('M6 56Q34 60 94 52L76 59L21 60Z',g)+path('M17 55Q20 27 38 28H61Q72 36 73 55Z','#192a2b')+stroke('M23 50Q27 18 43 40L49 54M68 51L73 15H86',g,3)+stroke('M71 17H90M69 53L72 13','#442b24',3)+dot(86,30,10,'#a42410')+dot(86,30,6,g)+stroke('M1 78Q40 74 72 76M36 86H80','#184248',2))
out('Wake',stroke('M93 55A44 34 0 1 1 87 32M84 54A34 25 0 0 1 22 61M9 43Q25 23 43 26',w,2.8)+path('M78 25Q96 30 93 54Q98 39 78 25Z',g))
out('Nib',path('M0 58L75 44L100 32L88 52L66 57Z',g)+path('M14 65L99 45L82 59L65 58Z')+dot(93,27,3)+dot(78,34,2))
out('Crest',path('M94 63C88 95 45 105 20 81C-6 57 5 23 31 10Q68 -6 89 28Q62 3 32 20Q1 43 25 73Q54 101 94 63Z',g)+path('M52 2Q99 7 97 55L91 49Q87 14 52 2ZM89 59L97 52L99 63L86 74Z')+dot(83,77,3)+dot(91,78,2))
out('Imprint',path('M9 3L95 5L97 92L90 96L4 95L5 10ZM12 10L11 89L90 88L88 12Z','#8c2319')+path('M11 10L90 11L88 90L10 89Z','#b7351d')+stroke('M43 20L54 25M24 40L26 30H75L74 40M32 44H69M50 45V71M52 57H68M36 56Q33 71 23 77M34 63Q43 78 77 76',w,5))
out('GoldLeaf',path('M4 45L50 2L96 45L50 99ZM16 46L50 84L84 46L50 15Z',g)+path('M50 22L57 42L77 46L56 53L50 76L44 53L22 46L44 42Z'))

