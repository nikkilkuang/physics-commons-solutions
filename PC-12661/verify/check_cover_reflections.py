# (written by an AI reviewer of Part II)
# Test of Prop 12.2(a) incl. the factor 1/2 at critical points on sigma, with genuine reflections, handles, several sigma_i
import numpy as np, time
from cover_groups import *
cases=[
 ("1 mirror (disc)",[(0.3,0.8)],[]),
 ("2 mirrors (double = annulus)",[(-1.0,0.7),(1.2,0.9)],[]),
 ("3 mirrors (double = pants)",[(-2.2,0.6),(0.1,0.8),(2.4,0.7)],[]),
 ("3 mirrors, very unequal",[(-2.2,0.05),(0.1,0.8),(1.4,0.2)],[]),
 ("1 mirror + pairing adjacent (O=annulus)",[(-2.3,0.6)],[((0.0,0.6),(2.1,0.7),1.0)]),
 ("1 mirror between paired circles",[(0.0,0.5)],[((-2.0,0.6),(2.1,0.7),1.7)]),
 ("1 mirror + handle (O=one-holed torus)",[(5.0,0.7)],[((-3.0,0.6),(0.6,0.6),1.3),((-1.2,0.5),(2.6,0.7),0.8)]),
 ("2 mirrors + pairing",[(-3.6,0.6),(0.0,0.5)],[((-2.0,0.6),(2.1,0.7),0.6)]),
]
import sys
sel=[int(a) for a in sys.argv[1:]] or range(len(cases))
for name,mir,pr in [cases[i] for i in sel]:
    t=time.time(); N=len(mir)+2*len(pr)
    S=Surf(mir,pr,eps=3e-9 if N>=4 else 1e-10)
    L1=S.quad(S.dens,24,32); L2=S.quad(S.dens,34,44)
    zs=S.classify(S.crit())
    # duplicates on paired circles: identify by value of rho and |.|: use generic -> none on the circles
    X=[z for z,t_ in zs if t_=='x']; Yy=[z for z,t_ in zs if t_=='y']
    r=lambda z: float(S.rho(np.array([z]))[0])
    P2=2*np.pi*(sum(r(z) for z in X)+0.5*sum(r(z) for z in Yy))   # = P/(2 pi)
    comp=S.J(); Lj=sum(v-u for u,v in comp); P=2*np.pi*P2
    nJ,arcs,corn=S.upper_arcs()
    Cst=3*N/(2*np.pi*np.log(2)**2)
    print(f"{name:42s} N*={N} |group|={len(S.e)+1:6d} tail={S.tail:.1e} LHS={L1:.9f}/{L2:.9f} P/2pi={P2:.9f} rel={L2/P2-1:+.1e} "
          f"#x={len(X)} #y={len(Yy)} 2#x+#y={2*len(X)+len(Yy)} | N_J={nJ} arcs={arcs} corners={corn} N_J+corners/3={nJ+corn/3:.3f} |J|={Lj:.3f}<= {Cst*P:.3f}, 4pi ln2^2 max sqrt(k)={4*np.pi*np.log(2)**2*np.sqrt(S.k.max()):.2f}<=P={P:.2f}  t={time.time()-t:.1f}s",flush=True)
