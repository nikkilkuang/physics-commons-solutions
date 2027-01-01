#!/usr/bin/env python3
"""table for section 9d: fits of ln tau_n + 0.5 ln P_n = (alpha+z) ln L + ... with and without an isotropic k^(2-2alpha) term. usage: dyn_tab.py D L,.. """
import sys; sys.path.insert(0,'./src'); from dynfit import Dyn,fit
D=int(sys.argv[1]); Ls=[int(v) for v in sys.argv[2].split(',')]; T1=['i2','i4~.05','iw~.1','cw','c4~.3']; T0=['i2','i4~.05','cw','c4~.3']; SD=(0,.005,.01,.02,.03,.05)
for x in (.7,.5,.3):
    X=Dyn(D,['0','1'],Ls,x); c=[]
    for T in (T1,T0): o=fit(X,'G',T,.8,sds=SD); v=o['p']['a']; c.append(f"{v[0]:.4f}({v[1]:.4f}) | {o['c2']:.0f}/{o['nd']}")
    s=[]
    for m in '01': o=fit(X,'G',T1,.8,sds=SD,models=[m]); v=o['p']['a']; s.append(f"{v[0]:.4f}({v[1]:.4f})")
    print(f'| {D} | {Ls[0]}-{Ls[-1]} | {x} | {c[0]} | {s[0]} | {s[1]} | {c[1]} |',flush=True)
