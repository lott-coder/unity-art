"""江上问答。音高和口形分开编辑。所有时间为秒，音高为 MIDI。"""
from return_home import *
# Ask from the stage on G, answer from the landing, taking the lone lamp back to D.
call=[
 (0,1.39,[(0,59),(.133,62),(.64,62.1),(.76,64.8),(.99,65),(1.39,64.7)],'inaei'),
 (1.355,1.39,[(0,65),(.145,67),(.352,67),(.51,68.94),(.855,69.15),(1.13,69),(1.39,68.71)],'yaaae'),
 (2.903,1.84,[(0,68),(.114,67),(.52,67),(.71,65),(.972,65), (1.258,66.8),(1.4,67),(1.84,67.08)],'eaaii')]
reply=[
 (0,1.5,[(0,55),(.16,56.92),(.47,57),(.632,60),(.78,60),(.866,61.84),(1.29,62),(1.5,61.87)],'yaaan'),
 (1.574,1.176,[(0,56.7),(.143,55),(.505,55),(.737,56.88),(.97,57),(1.176,56.71)],'heioo'),
 (2.88,1.951,[(0,56.82),(.171,57),(.46,56.94),(.72,53.29),(.84,53),(1.144,50.15),(1.356,50),(1.951,49.87)],'haoun')]
def phrase(ask,offset=0,human=0):
    x=np.zeros(n(4.93))
    scale=(1.096 if ask else .941)+offset
    for i,(at,d,pitch,syll) in enumerate(call if ask else reply):
        tract=[(d*t,v,g) for t,v,g in zip([0,.125,.369,.767,1],syll,[.325,.835,1,.889,.59])]
        f=[(u,hz(k+human+rand(-.037,.037))) for u,k in pitch]
        y=voice(d,f,tract,scale,True)
        y=lp(y,3770)
        t=tme(d)
        aspiration=air(t,988,3690)*(.034+.158*exp(-t/.072))*atk(t,.013)*end(t,.057)
        add(x,at,y*(.94+.064*wander(t,3.87))+aspiration,[.825,.996,.968][i])
    return x
def solo(ask):
    key='SongCall' if ask else 'SongReply'
    seed(key)
    x=stereo(6.44)
    add(x,.026,phrase(ask),.61,-.34 if ask else .368)
    add(x,0,pluck(50 if ask else 38,1.53,'qin'),.294,.18 if ask else -.246)
    if not ask:add(x,3.99,jade(74,1.73),.153,-.08)
    x=valley(x,[(.151,.211,.55 if ask else -.57),(.37,.109,-.326 if ask else .255)],2930)
    save(key,space(x,2.04,.43,.043,False,2860),-21.7,-8.1,lo=117,hi=7130)
def chorus(echo):
    key='SongEcho' if echo else 'SongTogether'
    seed(key)
    x=stereo(7.18)
    if echo:
        add(x,.09,phrase(False),.661,.496)
        add(x,.42,phrase(False,-.02,.063),.228,-.43)
        x=valley(filterloop(x,130,1610,False),[(.34,.377,-.78),(.74,.223,.55),(1.077,.141,-.15)],1250)
        save(key,space(x,3.169,.926,.096,False,1850),-24.6,-10,lo=134)
    else:
        for j,p in enumerate([0,-.687,.562,.255,-.47]):
            add(x,.016+.021*j,phrase(False,rand(-.043,.085),rand(-.104,.104)+(12 if j in (2,4) else 0)),[.492,.348,.275,.303,.195][j],p)
        for at,k in [(0,50),(.59,53),(.826,57),(1.63,55),(2.41,57),(3.56,53),(3.991,50)]:
            add(x,at,pluck(k,1.68,'qin'),.383,-.21)
        add(x,3.985,jade(74,2.34),.247,.4)
        save(key,space(x,2.43,.537,.053,False,2860),-21,-7.6,lo=95)
if __name__=='__main__':
    solo(True);solo(False);chorus(True);chorus(False)

