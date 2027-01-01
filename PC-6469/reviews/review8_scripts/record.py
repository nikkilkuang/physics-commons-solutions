# the rings with S/S*=0.71-0.733 on X12r, X12s (Omega2=1.2, Omega1 1.019-1.029): first law at fixed kappa against the line (1.03,1.2),(1.05,1.2) with the limit string as value at e=0
import sys,json,numpy as np
sys.path.insert(0,'scratch/r8/run/solution/code')
import check_lines as cl
from scipy.interpolate import CubicSpline
D='scratch/review8/solution/data/'; d=json.load(open(D+'rows_rings.json'))['rows']; zof=lambda r:r['xi2']*min(1.,r['S']**(2/3))
A=[(t,r) for t in d for r in d[t] if zof(r)<.01]
def mk(o1,o2):
    q=sorted([(r['kap'],r) for t,r in A if abs(r['O1']-o1)<3e-5 and abs(r['O2']-o2)<3e-4],key=lambda z:z[0]); o=[]
    for k,r in q:
        if not o or k/o[-1]['kap']>1.01: o.append(r)
    return o
def at(L,k,n): x=np.log([r['kap'] for r in L]); return float(np.exp(CubicSpline(x,np.log([r[n] for r in L]))(np.log(k))))
st=cl.strings(); print({b:(round(float(np.exp(v[0])),3),round(float(np.exp(v[1])),3)) for b,v in st.items()})
gx,gw=np.polynomial.legendre.leggauss(30); C=.2; X=lambda e:e/(e+C); E=lambda x:C*x/(1-x)
for o2,runs in ((1.2,('X12r','X12s')),(1.,('X10r','X10s','X10t'))):
    L={o:mk(o,o2) for o in (1.03,1.05,1.07,1.1)}; print('O2',o2,'coldest on lines',{o:round(L[o][0]['kap'],4) for o in L})
    for t in runs:
        for r in d[t]:
            if zof(r)>.1: continue
            k=r['kap']; e=r['O1']-1; P=[(e,e*e*r['J1'])]; 
            inside=st[o2][0]<=np.log(k)<=st[o2][1]
            if inside: P.insert(0,(0.,float(np.exp(st[o2][2](np.log(k))))))
            for o in L:
                if L[o][0]['kap']<=k*1.0005: P.append((o-1,(o-1)**2*at(L[o],k,'J1')))
            b=next((o for o in L if L[o][0]['kap']<=k*1.0005),None)
            if b is None or len(P)<3: print('   %s k=%.4f O1=%.5f ratio %.4f: no line as cold (string: %s)'%(t,k,r['O1'],r['ratio'],inside),' e*Phi/f=%.4f'%(e*r['Phi']/P[0][1]) if inside else ''); continue
            x0,x1=X(e),X(b-1); u=x0+(x1-x0)*(gx+1)/2; res=[]
            for Q in (P,P[:-1]):
                c=np.polyfit([X(z[0]) for z in Q],[z[1] for z in Q],len(Q)-1); w=np.polyval(c,u)/E(u)**2*C/(1-u)**2; res.append((x1-x0)/2*np.sum(gw*w))
            pb=at(L[b],k,'Phi'); print('   %s k=%.4f O1=%.5f ratio %.4f: against (%.2f,%.1f), %d values: defect/Phi %+.1e (interp %.0e)  e*Phi/f=%.4f'%(t,k,r['O1'],r['ratio'],b,o2,len(P),(pb-r['Phi']+res[0])/r['Phi'],abs(res[0]-res[1])/r['Phi'],e*r['Phi']/P[0][1]))
# own check of the margin of Phi at the record ring, with the independent S*
sys.argv=['x']
