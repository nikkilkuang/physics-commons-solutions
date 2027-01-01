"""Rings with two spins near Omega1=1 and small kappa, where most of the largest S/S* lie and which the fit of folddbl.py does not cover: how well do neighbouring lines of constant (Omega1,Omega2) predict a line that is left out?
   (a) in Omega2 at fixed Omega1, (b) in ln(Omega1-1) at fixed Omega2: S/S* at fixed kappa, linear between the two neighbouring lines and, where there are three others, quadratic; and the largest value on the line from the
   largest values of the neighbours.   usage: check_corner.py"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; from scipy.interpolate import CubicSpline
R,_=ring_rows(); G={}
for t in R:
    for r in R[t]: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append((np.log(r['kap']),r['xi2'],r['ratio']))
L={}
for k,q in G.items():
    q=sorted(q,key=lambda v:(round(v[0],3),v[1])); q=np.array([v for i,v in enumerate(q) if i==0 or round(v[0],3)>round(q[i-1][0],3)]); q=q[np.r_[True,np.diff(q[:,0])>4e-3]]
    if len(q)>=5 and q[-1,0]-q[0,0]>.2: L[k]=(q[:,0].min(),q[:,0].max(),CubicSpline(q[:,0],q[:,2]),q[:,2].max(),np.exp(q[q[:,2].argmax(),0]),q[:,2].argmax()>0)
print('| left out (Ω₁,Ω₂) | neighbours | κ compared | largest error of S/S*, linear | quadratic | largest S/S* on the line | from the neighbours |'); E=[]
def test(key,nb,x):
    """nb: the other lines of the family, x(key): coordinate"""
    o=sorted(nb,key=x); lo=[n for n in o if x(n)<x(key)]; hi=[n for n in o if x(n)>x(key)]
    if not lo or not hi: return
    a,b=lo[-1],hi[0]; k0=max(L[n][0] for n in (key,a,b)); k1=min(min(L[n][1] for n in (key,a,b)),np.log(.7*key[0]))
    if k1-k0<.1: return
    g=np.linspace(k0,k1,40); f=lambda n:L[n][2](g); w=(x(key)-x(a))/(x(b)-x(a)); lin=f(a)*(1-w)+f(b)*w; e1=np.abs(lin/f(key)-1).max(); e2=None
    c=[n for n in o if n not in (a,b) and L[n][0]<=k0+1e-9 and L[n][1]>=k1-1e-9]
    if c: n=min(c,key=lambda n:abs(x(n)-x(key))); X=[x(a),x(b),x(n)]; Y=[f(a),f(b),f(n)]; q=sum(Y[i]*np.prod([(x(key)-X[j])/(X[i]-X[j]) for j in range(3) if j!=i]) for i in range(3)); e2=np.abs(q/f(key)-1).max()
    m=L[a][3]*(1-w)+L[b][3]*w; full=L[a][5] and L[b][5] and L[key][5]; E.append((key,e1,e2,m/L[key][3]-1 if full else None))
    print('| (%.3g,%.3g) | (%.3g,%.3g), (%.3g,%.3g) | %.3f–%.3f | %.1f %% | %s | %.3f%s | %s |'%(*key,*a,*b,np.exp(k0),np.exp(k1),100*e1,'–' if e2 is None else '%.1f %%'%(100*e2),L[key][3],'' if L[key][5] else ' (coldest)','%.3f'%m if full else '–'))
K=[k for k in L if k[0]<=1.1 and .9<k[1]<1.45]
for k in sorted(K): test(k,[n for n in L if n[0]==k[0] and n!=k],lambda n:n[1])
print('(b)')
for k in sorted(K): test(k,[n for n in L if n[1]==k[1] and n!=k and n[0]<1.5],lambda n:np.log(n[0]-1))
v=[abs(e[3]) for e in E if e[3] is not None]; print('largest error of S/S* at fixed kappa: %.1f %% (linear); largest error of the largest value on a line: %.1f %% (%d lines)'%(100*max(e[1] for e in E),100*max(v),len(v)))
