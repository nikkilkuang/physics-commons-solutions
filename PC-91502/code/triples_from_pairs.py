# read pair lists, group by lambda, find near-shared inner radii, refine 4x4 Newton for (r1,r2,r3,lambda)
import sys, numpy as np
from collections import defaultdict
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pairs_scan import AC
def f(d,v):
    a,c=AC(d,v[:3],v[3]); return np.array([a[0]-a[1],a[0]-a[2],(c[0]-c[1])/v[0]**d,(c[0]-c[2])/v[0]**d])
def newton(d,v):
    v=np.array(v,float)
    for _ in range(14):
        F=f(d,v); J=np.empty((4,4))
        for k in range(4):
            h=1e-6*max(0.1,abs(v[k])); e=np.zeros(4); e[k]=h; J[:,k]=(f(d,v+e)-f(d,v-e))/(2*h)
        try: dx=np.linalg.solve(J,-F)
        except np.linalg.LinAlgError: return None
        m=np.abs(dx).max(); dx*=min(1,0.2/m) if m>0 else 1; v=v+dx
        if v.min()<=0.005 or not np.isfinite(v).all(): return None
        if m<1e-12: break
    return v if np.abs(f(d,v)).max()<1e-8 else None
G=defaultdict(list)
for fn in sys.argv[1:]:
    for L in open(fn):
        t=L.split(); G[(int(t[0]),float(t[1]))].append((float(t[2]),float(t[3])))
out={}
for (d,l),P in G.items():
    P=np.array(P)
    for i in range(len(P)):
        for j in range(len(P)):
            if i!=j and abs(P[i,0]-P[j,0])<0.06 and P[j,1]>P[i,1]+0.3:
                v=newton(d,[P[i,0],P[i,1],P[j,1],l])
                if v is None: continue
                q=np.sort(v[:3])
                if q[1]-q[0]<0.05 or q[2]-q[1]<0.05: continue
                a,c=AC(d,q[:1],v[3]); out[(d,*np.round(q,6),round(v[3],7))]=(a[0],-c[0])
for k,v in sorted(out.items(),key=lambda t:(t[0][0],t[0][3])):
    print("d=%d r=(%.6f,%.6f,%.6f) lam=%.7f  A=%.6g M=%.6g  M/r3^d=%.4g M/r2^d=%.4g"%(k[0],k[1],k[2],k[3],k[4],v[0],v[1],v[1]/k[3]**k[0],v[1]/k[2]**k[0]))
