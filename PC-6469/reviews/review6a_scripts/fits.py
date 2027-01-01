import sys,numpy as np
sys.path.insert(0,'scratch/review6/solution/code')
from limit_table import *
for O2 in (1.,1.1,1.15,1.2):
    L=line(O2); G=[r for r in L if r['kerr']<1e-3]
    print('Omega2',O2,'coldest string kappa %.4f'%L[0]['kap'],'membranes at that kappa:',[(round(m[0],3),round(2*m[0]/(1+m[0]**2),3)) for m in membranes(L[0]['kap'],O2)], 'number of strings with a membrane at the same kappa: %d of %d'%(sum(bool(membranes(r['kap'],O2)) for r in L),len(L)))
    for lab,A in (('all',L),('thin2%',thin(L)),('kerr<1e-3',G),('kerr<1e-3 thin',thin(G))):
        for n in (4,6,8):
            if n>len(A): continue
            o=[]
            for p in (1.5,1.75,2.,None):
                v=merger(O2,A,n,p); o.append('p=%.2f k*=%+.3f r*=%.3f S/S*=%.3f rms=%.1e'%(v[4],v[0],v[1],v[2],v[3]))
            print('  ',lab,n,' | '.join(o))
