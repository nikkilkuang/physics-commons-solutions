# direct check of the above/below table and of (2.8): sign of h_i and of xdot at points of the 12 separatrices close to p,q ; explicit example printed
import sys; sys.path.insert(0,'reviews/scratch_A')
from flow import *
import importlib.util
spec=importlib.util.spec_from_file_location('l4','reviews/scratch_A/s4_lemma4.py')
import io,contextlib
l4=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(l4)
rng=np.random.default_rng(2)
n=0;bad=0;badd=0;cross=0; big=0
pert=np.zeros(1)
while n<1500:
    c=np.sort(rng.uniform(-1.5,1.5,3))
    if min(np.diff(c))<0.3: continue
    l=rng.uniform(0.5,3,3); e=rng.normal(size=3)*10**rng.uniform(-1,1.3)
    dat=index_ok(c,l,e)
    if dat is None or min(abs(e))<0.02: continue
    n+=1; G,H,S,ro,si=dat
    if np.max(np.abs(e))>10: big+=1
    for pt in 'pq':
        for side in 'RL':
            for j in (1,2,3):
                X,Y=start(pt,side,j,c,l,e,dat,delta=1e-5)
                P,Q=field(X,Y,G,H,S,pert); x0=0 if pt=='p' else 1
                out=(X-x0)*P>0
                if out!=l4.outgoing((side,j)): badd+=1
                for i in (1,2,3):
                    h=Y-c[i-1]*X*(X-1)
                    if (h>0)!=l4.above(pt,(side,j),i,1 if e[i-1]>0 else -1): bad+=1
    # crossing direction on Pi_i
    XX=np.concatenate([np.linspace(-30,30,601)+0.013]); 
    for i in range(3):
        Z=XX*(XX-1); Y=c[i]*Z
        P=G[2]*Z*Z+G[1]*Z*Y+G[0]*Y*Y; Q=XX*(H[2]*Z*Z+H[1]*Z*Y+H[0]*Y*Y)+S[2]*Z*Z+S[1]*Z*Y+S[0]*Y*Y
        hd=Q-c[i]*(2*XX-1)*P
        if np.max(np.abs(hd/Z**2-e[i]))>1e-6*(1+abs(e[i])): cross+=1
print('samples',n,'(with |e|>10:',big,') wrong positions:',bad,'of',n*36,' wrong directions:',badd,'of',n*12,' failures of hdot_i=Z^2 e_i:',cross)
# explicit example
c=np.array([-1.,0.,1.]);l=np.array([3.,1.,4.]);e=np.array([0.8,-0.5,0.3]); dat=index_ok(c,l,e)
print('example c,l,e',c,l,e,' G,H,S',dat[:3]); print(' rho_j',dat[3],' sigma_j',dat[4],' g',np.roots(dat[0]))
for pt in 'pq':
    print(' ',pt,' '.join('%s%d%s(%s)'%(side,j,'->' if l4.outgoing((side,j)) else '<-',','.join('a' if (lambda XY:XY[1]-c[i]*XY[0]*(XY[0]-1))(start(pt,side,j,c,l,e,dat,1e-5))>0 else 'b' for i in range(3))) for side in 'RL' for j in (1,2,3)))
