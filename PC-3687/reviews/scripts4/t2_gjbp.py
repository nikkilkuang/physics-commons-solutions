# branch points of f_1 near c for the second GJ example (7.2), and test which is reached by f_1
import sys; sys.path.insert(0,'reviews/scripts4')
from t2_gj import *
found=[]
import itertools
for k in range(1,41):
    best=None
    for ds_ in (0.0,0.25,-0.25,0.5):
        for ph in (90,80,100,110,70):
            t=h+acb(0.2821/math.sqrt(k+0.3))*(acb(0,1)*acb(math.radians(ph))).exp()
            r=newton2(H2,acb(k+ds_,0.1),t)
            if r is None: continue
            s,t=complex(r[0]),complex(r[1])
            if abs(t-.5)<0.5 and t.imag>1e-3 and abs(s-k)<1.2:
                key=(round(s.real,6),round(s.imag,6))
                if key not in [f[0] for f in found]: found.append((key,s,t))
found.sort(key=lambda x:x[1].real)
for k_,s,t in found: print('s*=%.5f%+.5fi  t*=%.6f%+.6fi  |t*-c|=%.5f  |t*-c||s*|^.5=%.5f arg=%.1f'%(s.real,s.imag,t.real,t.imag,abs(t-.5),abs(t-.5)*abs(s)**.5,math.degrees(cmath.phase(t-.5))))
