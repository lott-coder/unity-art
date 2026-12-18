"""Point the existing offline players at a separate continuation folder.
No opening-chapter files are written by this session."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent.parent
FIRST=HERE.parent
sys.path.insert(0,str(FIRST/'源件'))
import studio
studio.ROOT=HERE
studio.OUT=HERE/'母版'
studio.OUT.mkdir(exist_ok=True)
from materials import *
from score import Score,chords,bed,sing,arpeggio,arc,H,M
import publish
SONGS='GateBreath GraveRiver Ferryman Noonday Eclipse LastChoice EndStay EndSea'.split()
BEDS2='Underflow DryChannel SunChamber QuietCity LivingCity'.split()
CYCLE=set(SONGS[1:6]+BEDS2)
publish.MUSIC=SONGS
publish.BEDS=BEDS2
publish.LOOPS=CYCLE
import verify
verify.MUSIC=SONGS
verify.BEDS=BEDS2
verify.LOOPS=CYCLE
def prior(k):
    x,s=sf.read(FIRST/'母版'/(k+'.wav'))
    assert s==S
    return x
def sample(k):
    if (OUT/(k+'.wav')).exists():return sf.read(OUT/(k+'.wav'))[0]
    return prior(k)
if __name__=='__main__':
    if sys.argv[1]=='install':publish.deploy(Path(sys.argv[2]))
    elif sys.argv[1]=='audit':verify.inspect(Path(sys.argv[2]))
