#!/usr/bin/env python3
"""Fisher forecast for the free-amplitude fit: ln P_n^m(L) = 2a lnL + s_n + A_m + b_{mn} y^w [+ d_{mn} y^(2w)], y = 16/L, w free (or fixed), s_n shared by the models.
Same error model as forecast.py; systematic floor on every point."""
import math,sys,numpy as np
sys.path.insert(0,'./src'); from forecast import orbits,mult
def fc(D,runs,kmax,n2max,al,w,second,wfree=True,a=2.5,floor=5e-4,cs={0:.30,1:.15,2:.13},sig2=None):
    z=2-al; orb=orbits(D,n2max); ms=sorted({r[0] for r in runs}); rows=[]
    for m,L,N in runs:
        for o in orb:
            n2=sum(v*v for v in o); x=2*math.pi*math.sqrt(n2)/L
            if x<=kmax: rows.append((m,L,o,n2,math.hypot(a/math.sqrt(N*mult(o)/2*n2**(z/2)),floor)))
    need=3+(1 if second else 0); cnt={}
    for r in rows: cnt.setdefault((r[0],r[2]),set()).add(r[1])
    rows=[r for r in rows if len(cnt[(r[0],r[2])])>=need-1]; so=sorted({r[2] for r in rows}); mo=sorted({(r[0],r[2]) for r in rows}); si={o:i for i,o in enumerate(so)}; mi={o:i for i,o in enumerate(mo)}; nm=len(ms)
    n=2+len(so)+nm-1+len(mo)*(2 if second else 1); J=np.zeros((len(rows),n))
    for i,(m,L,o,n2,er) in enumerate(rows):
        y=16/L; b=cs[m]*(2*math.pi*math.sqrt(n2)/16)**w; J[i,0]=2*math.log(L); J[i,1]=b*y**w*math.log(y) if wfree else 0; J[i,2+si[o]]=1; p=2+len(so)
        if ms.index(m): J[i,p+ms.index(m)-1]=1
        p+=nm-1; J[i,p+mi[(m,o)]]=y**w
        if second: J[i,p+len(mo)+mi[(m,o)]]=y**(2*w)
        J[i]/=er
    F=J.T@J
    if second and sig2: # Gaussian prior on the second-order amplitudes: d = 0 +- sig2 * (first-order amplitude)
        for (m,o),q in mi.items(): b=cs[m]*(2*math.pi*math.sqrt(sum(v*v for v in o))/16)**w; F[2+len(so)+nm-1+len(mo)+q,2+len(so)+nm-1+len(mo)+q]+=1/(sig2*b)**2
    ev,U=np.linalg.eigh(F); ok=ev>ev.max()*1e-14; v=U[0]; q=U[1]; return math.sqrt((v[ok]**2/ev[ok]).sum()),(math.sqrt((q[ok]**2/ev[ok]).sum()) if wfree else 0)
if __name__=='__main__':
    D=int(sys.argv[1]) if len(sys.argv)>1 else 5
    C={5:{(1,24):.03,(0,24):.02,(1,32):.15,(0,32):.09,(1,48):1.4,(0,48):.9,(1,64):13,(0,64):8,(1,96):327,(0,96):180}}[D]
    base=[(m,L,N) for m in (0,1) for L,N in ((12,2e4),(16,1.6e4),(24,8e3),(32,3600))]; h=lambda m,L,t:(m,L,t*3600/C[(m,L)])
    S={'base':[],'48:.5h ea':[h(0,48,.5),h(1,48,.5)],'48:.5 64:1 ea':[h(m,L,t) for m in (0,1) for L,t in ((48,.5),(64,1))],'48:.5 64:2 ea':[h(m,L,t) for m in (0,1) for L,t in ((48,.5),(64,2))],'24,32:.25 48:.5 64:2 ea':[h(m,L,t) for m in (0,1) for L,t in ((24,.25),(32,.25),(48,.5),(64,2))],
       '48:.5 64:1 96:1.5 ea':[h(m,L,t) for m in (0,1) for L,t in ((48,.5),(64,1),(96,1.5))],'24,32:.25 48:.5 64:1 96:1.5 ea':[h(m,L,t) for m in (0,1) for L,t in ((24,.25),(32,.25),(48,.5),(64,1),(96,1.5))],'24,32:.25 48:.5 64:1.5 ea 96:m0 2h':[h(m,L,t) for m in (0,1) for L,t in ((24,.25),(32,.25),(48,.5),(64,1.5))]+[h(0,96,2)],
       'm1 only 24,32:.5 48:1 64:3':[(1,12,2e4),(1,16,1.6e4)]+[h(1,L,t) for L,t in ((24,.5),(32,.5),(48,1),(64,3))]}
    print('sigma(alpha)/sigma(w): first order only, w free | with second order, prior 1.0 x b (w free) | first order, w fixed;  kmax = 0.8, 1.0')
    for k,r in S.items():
        rr=(base if 'only' not in k else [])+r; out=[]
        for km in (0.8,1.0): out.append('%.4f/%.2f | %.4f/%.2f | %.4f'%(fc(D,rr,km,16,.215,1.5,False)+fc(D,rr,km,16,.215,1.5,True,sig2=1.0)+(fc(D,rr,km,16,.215,1.5,False,wfree=False)[0],)))
        print(k.ljust(38),'   '.join(out))
