"""table of G_n(L) = ln t_n(x) + 0.5 ln P_n - 2 ln(L/16) for all sizes. usage: dyntab.py D m L,.. [x]"""
import sys,numpy as np
sys.path.insert(0,'./src'); import dynlib
D,m=int(sys.argv[1]),sys.argv[2]; Ls=[int(v) for v in sys.argv[3].split(',')]; x=float(sys.argv[4]) if len(sys.argv)>4 else .5
S={L:dynlib.reduce(D,m,L,xs=(x,)) for L in Ls}; S={L:s for L,s in S.items() if s}; orb=sorted({o for s in S.values() for o in s['orb']},key=lambda o:(sum(v*v for v in o),o))
print(f'd={D} m={m} x={x}: G_n(L)   '+' '.join(f"L={L}: {s['units']:.0f} units, {s['n']} records;" for L,s in S.items()))
for o in orb:
    r=[]
    for L,s in S.items():
        i=s['orb'].index(o) if o in s['orb'] else -1
        if i<0: r.append(' '*18); continue
        g=s['y'][i,1]+.5*s['y'][i,0]-2*np.log(L/16); d=s['dy'][:,i,1]+.5*s['dy'][:,i,0]; e=np.sqrt((d**2).sum()/len(d)*1.0); r.append(f'{g:+.4f}({e:.4f}) ')
    print(''.join(map(str,o)).ljust(6),f'{sum(v*v for v in o):3d}',' '.join(r))
