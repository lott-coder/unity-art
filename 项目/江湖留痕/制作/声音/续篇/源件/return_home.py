"""Continuation only. Share the first chapter's instruments, keep its masters and MIDI intact."""
from pathlib import Path
import os,sys
HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE.parent/'源件'))
os.environ.setdefault('RIVER_PRINT',str(HERE/'母版'))
import ensemble,river
from river import *
from ensemble import Band,pluck,breath,jade,drum,gong
from score import line,theme
from foley import printcue,thump,silk,metal
from canal import river as water,creak,market,birds,bed,stalls,paddle
from voices import voice
from pack import guid
ensemble.ROOT=HERE
project=Path("D:/やりたい放題/HD2DTest")
lib=project/"Assets/Resources/RiverAudio"
loops=['RidgeDay','RidgeNight','PortDay','PortNight','Festival','RidgeMusic','PortMusic','FestivalMusic']
keys=loops+'Paper ReturnBell SongCall SongReply SongTogether SongEcho Spear Dagger WindStep WaterStep BossCharge BossRush Exit EndLanterns EndLetters'.split()
def base(key):return sf.read(lib/(key+'.wav'),dtype='float32')[0]
def layer(x,z,g):x+=z*(g/max(rms(z),1e-9))
def valley(x,taps,cut=2460,loop=False):
    y=x.copy()
    for at,g,p in taps:add(y,at,lp(x.mean(axis=1),cut),g,p,loop)
    return y
def sheet(d,scale=1):
    t=tme(d);s=air(t,1120,7840)*.26+air(t,409,2130)*.36
    z=swish(d,331,2355,.42)*.29
    for _ in range(42):
        at=rand(0,d*.95); u=tme(rand(.004,.035))
        add(z,at,air(u,967,6590)*atk(u,.001)*end(u,.017),rand(.054,.38))
    for a in [.12,.39,.63,.78]:
        add(z,a*d,wood(rand(460,921),.065),rand(.16,.48))
    return (s*(.57+.42*wander(t,58))+z)*sin(t*pi/d)**.73*scale
def bell(d,f=587.33):
    t=tme(d); y=t*0
    for r,g,dec in [(1,.88,.228),(1.004,.48,.21),(1.5,.38,.16),(1.996,.64,.197),
                    (2.677,.27,.134),(3.314,.34,.147),(4.24,.21,.093),(5.41,.16,.046),(6.201,.114,.037)]:
        y+=sin(2*pi*r*f*t+rand())*g*exp(-t/(dec*d))
    y+=.23*air(t,1900,7100)*exp(-t*66)
    return y*atk(t,.0011)*end(t,.33)

