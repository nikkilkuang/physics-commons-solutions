import sys,os,json,numpy as np
sys.path.insert(0,'scratch/r8/run/solution/code')
import thermo as th, phi_net as pn, tables6 as t6, check_lines as cl
have=lambda tags:[t for t in tags if os.path.exists(os.path.join(th.data,t+'.jsonl'))]
# (1) overlap count: own rule: in both runs the stored points next to the meeting point within 1e-4 (both coordinates not moving) -> same local line
def loc(L,x):
    X=pn.points(L); d=np.abs(X-x).max(1); i=int(d.argmin()); c=[]
    if d[i]<3e-5: nb=[j for j in (i-1,i+1) if 0<=j<len(X)]; c=[X[j]-X[i] for j in nb]
    else:
        for a,b in zip(X,X[1:]):
            e=b-a; n=e@e
            if n>0:
                s=(x-a)@e/n
                if -1e-6<=s<=1+1e-6 and np.abs(a+s*e-x).max()<3e-5: c=[e]; break
    return [v/np.linalg.norm(v) for v in c if np.linalg.norm(v)>1e-9]
for name,tags in (('rings',t6.S1+t6.COLD+t6.DS),('saturns',t6.SAT+t6.SDS)):
    P=pn.paths(have(tags),kmax=1e-3,xmax=t6.XC); l=json.load(open(os.path.join(th.data,'rows_%s.json'%name)))['loops']
    for lab,f in (('O2=0',lambda z:z[4]==0),('O2>0',lambda z:z[4]!=0)):
        Z=[z for z in l if f(z)]; n=0
        for t,u,k,o1,o2,*_ in Z:
            x=np.array([np.log(k),np.log(o1-1),o2]); A,B=loc(P[t],x),loc(P[u],x)
            n+=any(abs(abs(a@b)-1)<1e-5 for a in A for b in B)
        if Z: print(name,lab,len(Z),'loops, same line where they meet:',n)
# (2) rings against strings at Omega2=1.25,1.3,1.5 and the maxima at 1.2
import limit_table as lt
d=json.load(open(os.path.join(th.data,'rows_rings.json')))['rows']; A=[r for t in d for r in d[t] if r['xi2']*min(1.,r['S']**(2/3))<.01]
from scipy.interpolate import CubicSpline
n=0; D=[]
for b in (1.25,1.3,1.5,1.2):
    q=[]
    for r in sorted(lt.line(b),key=lambda r:r['kap']):
        if not q or np.log(r['kap']/q[-1]['kap'])>.01: q.append(r)
    key='ratio' if b!=b else None; ks=list(q[0].keys()); rk=[k for k in ks if 'rat' in k.lower()]; 
    if b==1.25: print('string keys',ks)
    x=np.log([r['kap'] for r in q]); f=CubicSpline(x,[r[rk[0]] for r in q]) if rk else None
    R=[r for r in A if abs(r['O2']-b)<2e-3 and x[0]-1e-3<=np.log(r['kap'])<=x[-1]+1e-3]; 
    if f is None: continue
    dd=np.array([r['ratio']-float(f(np.log(r['kap']))) for r in R]); print('O2',b,'rings comparable',len(R),'ring-string from %.3f to %.3f'%(dd.min(),dd.max()),'negative',int((dd<0).sum()),' max at',[(round(r['kap'],3),round(r['O1'],3),round(r['ratio'],3)) for r in [R[int(dd.argmax())]]])
    if b==1.2:
        for o in (1.03,1.05,1.07,1.1,1.15,1.2):
            L=[(r['ratio'],r) for r in A if abs(r['O1']-o)<3e-5 and abs(r['O2']-1.2)<1e-3]; m=max(L,key=lambda z:z[0])[1]; print('   maximum Omega1=%.2f k=%.3f ring %.3f string %.3f'%(o,m['kap'],m['ratio'],float(f(np.log(m['kap'])))))
