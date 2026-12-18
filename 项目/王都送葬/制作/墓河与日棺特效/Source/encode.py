from pathlib import Path
import sys,subprocess
d=Path(sys.argv[1])
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Head,Microsoft YaHei,31,&H00A9D6EF,&H00000000,&H00251C12,&H00000000,1,0,0,0,100,100,1,0,1,1,0,7,46,40,28,1
Style: Section,Microsoft YaHei,19,&H00DFE2E3,&H00000000,&H001B120F,&H00000000,0,0,0,0,100,100,1,0,1,1,0,7,48,40,74,1
Style: Foot,Microsoft YaHei,17,&H00CECAC3,&H00000000,&H00150F0A,&H00000000,0,0,0,0,100,100,1,0,1,1,0,3,38,42,28,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def time(q):
    centis=round(int(q)*100/30)
    return f'0:00:{centis//100:02}.{centis%100:02}'
for entry in (d/'chapters.csv').read_text('utf-8-sig').splitlines():
    t,t2,info=entry.split(',')
    number,name,legend=info.split('|')
    for style,txt in [('Head',number+'   /   '+name),('Section',legend),('Foot','王都送葬    ·    墓河与日棺       /       Unity 原速排演     30 fps'+('    ·    奥铎代测敌方遮挡' if int(number) in (3,6,7,8,9,10,11) else ''))]:
        head+=f'Dialogue: 0,{time(t)},{time(t2)},{style},,0,0,0,,{txt}\n'
(d/'Chimes.ass').write_text(head,encoding='utf-8-sig')
subprocess.run([sys.argv[2],'-nostdin','-loglevel','error','-y','-framerate','30','-i','Frames/%04d.jpg','-vf','ass=Chimes.ass','-threads','4','-pix_fmt','yuv420p','-c:v','libx264','-crf','15','-movflags','+faststart',sys.argv[3]],cwd=d,check=True)
