"""c6: GLOBAL minimization of P_{lambda,mu}(f) over integer-valued f (LP with integral vertices = total variation on a graph) for X = (T^2 minus disc) x S^1,
class [a]+[b]  (Gamma_0 = {x=1/2} + {y=1/2}, N_0 = e_x, e_y).  Expected minimizer (c3, example E3): two strips, each with one boundary curve of type + and one of type -.
Grid + 8 edge directions (Cauchy-Crofton weights; edges that meet the disc are dropped), so P has an error of about 7 % (too small).
On a compact X a constant may be added to f; for mu >> lambda the minimizer therefore uses only type + (third line). In Section 4 f has bounded support, so this freedom does not exist there."""
import numpy as np, sys
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
def solve(n,rho,lam,mu):
    h=1.0/n; dirs=[(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)]
    ang=np.array([np.arctan2(q,p)%np.pi for p,q in dirs]); o=np.argsort(ang); a=ang[o]; gap=np.diff(np.concatenate([a,[a[0]+np.pi]])); w=np.empty(8); w[o]=(gap+np.roll(gap,1))/2
    X,Y=np.meshgrid((np.arange(n)+.5)*h-.5,(np.arange(n)+.5)*h-.5,indexing='ij')      # disc centred at 0, Gamma_0 at x=+-1/2 (the seam) and y=+-1/2
    inside=np.hypot(X,Y)<rho; idx=-np.ones((n,n),int); idx[~inside]=np.arange((~inside).sum()); N=(~inside).sum()
    E=[];G=[];C=[]
    for (p,q),wk in zip(dirs,w):
        for i in range(n):
            for j in range(n):
                if inside[i,j]: continue
                i2,j2=i+p,j+q; g=(1 if i2>=n else 0)+(1 if j2>=n else 0)-(1 if j2<0 else 0)
                i2%=n; j2%=n
                # segment must not cross the disc
                x0,y0=X[i,j],Y[i,j]; t=np.linspace(0,1,9); xx=(x0+t*p*h+.5)%1-.5; yy=(y0+t*q*h+.5)%1-.5
                frac=np.mean(np.hypot(xx,yy)>=rho)
                if inside[i2,j2]: continue
                E.append((idx[i,j],idx[i2,j2])); G.append(g); C.append(h*h*wk/(2*h*np.hypot(p,q))*(1 if frac==1 else frac))
    E=np.array(E);G=np.array(G);C=np.array(C);m=len(E)
    # boundary arcs: distribute the circle to the nearest free nodes
    th=(np.arange(2000)+.5)*2*np.pi/2000; bx,by=(rho+.6*h)*np.cos(th),(rho+.6*h)*np.sin(th); fx,fy=X[~inside],Y[~inside]
    near=np.argmin((bx[:,None]-fx[None])**2+(by[:,None]-fy[None])**2,axis=1); bw=np.zeros(N); np.add.at(bw,near,rho*2*np.pi/2000)
    B=np.nonzero(bw)[0]; k=len(B)
    # variables: f (N), t (m), p (k), q (k)
    r=np.arange(m); rows=[];cols=[];val=[];rhs=[]
    def add(R,Cc,V): rows.append(R);cols.append(Cc);val.append(V)
    add(r,E[:,1],np.ones(m)); add(r,E[:,0],-np.ones(m)); add(r,N+r,-np.ones(m)); rhs+=list(-G)
    add(m+r,E[:,1],-np.ones(m)); add(m+r,E[:,0],np.ones(m)); add(m+r,N+r,-np.ones(m)); rhs+=list(G)
    s=np.arange(k); add(2*m+s,B,np.ones(k)); add(2*m+s,N+m+s,-np.ones(k)); rhs+=[0]*k
    add(2*m+k+s,B,-np.ones(k)); add(2*m+k+s,N+m+k+s,-np.ones(k)); rhs+=[0]*k
    A=coo_matrix((np.concatenate(val),(np.concatenate(rows),np.concatenate(cols))),shape=(2*m+2*k,N+m+2*k)).tocsr()
    c=np.concatenate([np.zeros(N),C,lam*bw[B],mu*bw[B]]); bounds=[(-4,4)]*N+[(0,None)]*(m+2*k)
    res=linprog(c,A_ub=A,b_ub=np.array(rhs,float),bounds=bounds,method='highs-ds')
    f=res.x[:N]; sp=np.sum(bw*np.maximum(f,0)); sm=np.sum(bw*np.maximum(-f,0)); F=np.full((n,n),np.nan); F[~inside]=f
    ang=np.arctan2(fy[B],fx[B])%(2*np.pi); return res.fun,sp,sm,f,np.rint(f[B]),ang,F
def P3(x,lam,m,a,b,r):
    t1,t2,f1,f2=x
    A=r*np.array([np.cos(t1),np.sin(t1)]); B=np.array([0,b])+r*np.array([np.cos(t2),np.sin(t2)]); C=r*np.array([np.cos(f1),np.sin(f1)]); D=np.array([a,0])+r*np.array([np.cos(f2),np.sin(f2)])
    return np.hypot(*(A-B))+np.hypot(*(C-D))+lam*r*(t1-f1)+m*r*(t2+2*np.pi-f2)
from scipy.optimize import minimize
ok=True; n=40; rho=0.37
for lam,mu in ((.3,.3),(.5,.4),(.2,.6),(.6,.6)):
    val,sp,sm,f,fb,ang,F=solve(n,rho,lam,mu)
    q=minimize(P3,[np.pi/2-lam,-np.pi/2-mu,lam,np.pi+mu],args=(lam,mu,1,1,rho),method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12,maxiter=8000))
    t1,t2,f1,f2=q.x
    integ=np.abs(f-np.rint(f)).max(); vals=sorted(set(fb.astype(int)))
    ne=ang[(fb==1)]; sw=ang[(fb==-1)]
    typ=lambda a,lo,hi: 'none' if len(a)==0 else f'[{np.degrees(a.min()):.0f},{np.degrees(a.max()):.0f}] vs [{lo:.0f},{hi:.0f}]'
    good=integ<1e-6 and .92<val/q.fun<1.01 and (vals==[-1,0,1] or mu>2*lam); ok&=good
    print(f'lam={lam} mu={mu}: LP min {val:.4f}, strips {q.fun:.4f};  s^+ {sp:.3f} vs {rho*(t1-f1):.3f};  s^- {sm:.3f} vs {rho*(t2+2*np.pi-f2):.3f};  integrality {integ:.1e}; boundary values {vals}; '
          f'f=1 on degrees {typ(ne,np.degrees(f1),np.degrees(t1))}; f=-1 on {typ(sw,np.degrees(f2),np.degrees(t2)+360)} {"ok" if good else "FAIL"}')
print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
