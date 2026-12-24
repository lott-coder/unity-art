"""从实验成片重读明度，并用两种积分复核 glTF 附录 B 的单次散射 GGX。依赖 Python、NumPy、Pillow。"""
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
NAMES = "Porcelain Satin Conductor Varnish Cut Shift Feather Hybrid Haze".split()


def probes():
    for name in NAMES:
        with Image.open(ROOT / '图' / (name+'.png')) as im:
            assert im.size == (1280, 960)
            y = np.array(im.convert('RGB'), dtype=float) @ [.2126, .7152, .0722]
        a = y[536:555,566:585].mean()
        b = y[509:529,504:533].mean()
        c = y[605:625,522:544].mean()
        print(f'{name:12}  {a:6.1f} {b:6.1f} {c:6.1f}',end='')
        if name in ('Cut','Shift','Feather','Hybrid','Haze'):
            lines = y[610:747,605:612].mean(axis=1)
            crosses = [int(np.where(lines < t)[0][0])+610 if (lines < t).any() else None for t in (129,92,55)]
            print('   <129 / <92 / <55',crosses,end='')
        print()


def normal_view(r, n):
    """V=N, unit incident radiance, perfectly reflecting metal F=1. Two measures: L and H."""
    a2 = r**4
    u = (np.arange(n,dtype=float)+.5)/n
    # Direct quadrature over mu = cos(theta_i) after azimuthal symmetry.
    mu = u
    h2 = (1+mu)/2
    D = a2 / (np.pi * (1+(a2-1)*h2)**2)
    G = 2*mu / (mu+np.sqrt(a2+(1-a2)*mu**2))
    direct = np.mean(.5*np.pi*D*G)
    # Use GGX projected-density quantiles for the half-vector instead.
    h2 = (1-u) / (1+(a2-1)*u)
    mu = np.maximum(0, 2*h2-1)
    quantile = np.mean(2*mu / (mu+np.sqrt(a2+(1-a2)*mu**2)))
    return float(direct), float(quantile)


def furnace():
    for r in (.22,.4,.56,.8,1.):
        a,b=normal_view(r,2**19)
        assert abs(a-b) < 1e-6 and 0<=a<=1
        if r==1:
            assert abs(a-(1-np.log(2)))<1e-9
        print(f'roughness {r:4.2f}   L {a:.8f}   H {b:.8f}   abs {abs(a-b):.2e}')


def ramp():
    """Only the first shade weight, unit directions, no cast shadow or shift texture."""
    x = np.linspace(-1, 1, 20001)
    h = .5*x + .5
    for shift, width in ((-.28,.018),(.09,.018),(-.28,.22)):
        toony = 1-width
        lower, upper = -1+toony, 1-toony
        mtoon = np.clip((x+shift-lower)/(upper-lower),0,1)
        step = (1-shift+width)/2
        feather = width
        edge = step-feather
        def uts(position_red):
            shadow = np.clip(1+(h-edge)*((1-position_red)-1)/(step-edge),0,1)
            return 1-shadow
        delta = abs(mtoon-uts(1.)).max()
        assert delta < 1e-12
        counter = abs(mtoon-uts(.5)).max()
        assert counter > .49
        print(f'shift {shift:+.2f} width {width:.3f} step {step:.3f} error {delta:.2e} masked {counter:.4f}')


if __name__ == '__main__':
    probes()
    furnace()
    ramp()
