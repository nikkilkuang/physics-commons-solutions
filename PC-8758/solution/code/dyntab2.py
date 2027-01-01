"""separate tables: ln P_n - 2a ln(L/16) and ln t_n(x) - (2-a) ln(L/16) for a = 1/D (or argument). usage: dyntab2.py D m L,.. x [a]"""
import sys,numpy as np
sys.path.insert(0,'./src'); import dynlib
D,m=int(sys.argv[1]),sys.argv[2]; Ls=[int(v) for v in sys.argv[3].split(',')]; x=float(sys.argv[4]); a=float(sys.argv[5]) if len(sys.argv)>5 else 1/D
S={L:dynlib.reduce(D,m,L,xs=(x,)) for L in Ls}; S={L:s for L,s in S.items() if s}; orb=sorted({o for s in S.values() for o in s['orb']},key=lambda o:(sum(v*v for v in o),o))
for q,nm,ex in ((0,'ln P - 2a l',2*a),(1,f'ln t({x}) - (2-a) l',2-a)):
    print(nm,' '.join(f'L={L}'.ljust(16) for L in S))
    for o in orb:
        r=[]
        for L,s in S.items():
            i=s['orb'].index(o); r.append('%+.4f(%.4f) '%(s['y'][i,q]-ex*np.log(L/16),np.sqrt((s['dy'][:,i,q]**2).mean())))
        n2=sum(v*v for v in o); print(''.join(map(str,o)).ljust(6),f'{n2:3d} K4={sum(v**4 for v in o)/n2**2-3/(D+2):+.3f}',' '.join(r))
