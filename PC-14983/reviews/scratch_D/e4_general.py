# Independent test of Props 1-3 with a non-integrable field (random higher order terms), double precision
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
from numpy.polynomial import polynomial as Pl
from multiprocessing import Pool
import warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 7)
c=np.array([-1.0,0.2,1.3]); l=np.array([2.0,1.0,2.2])
L=l.sum()
def quad(ci): # coefficients of prod_{j!=i}(c-c_j) low->high
    return None
Gc=np.zeros(3); Hc=np.zeros(3)
for i in range(3):
    j,k=[m for m in range(3) if m!=i]; q=np.array([c[j]*c[k],-(c[j]+c[k]),1.0]); Gc+=l[i]*q; Hc+=2*c[i]*l[i]*q
Fc=-2*L*Pl.polyfromroots(c)
RND=rng.uniform(-1,1,(6,3))*2.0   # random coefficients of the perturbations of a1,b1,B1,a2,b2,B2 ; polynomials in X
RY=rng.uniform(-1,1,2)
def coeffs(X,Y,d,s):
    a1=Gc[0]+d*Pl.polyval(X,RND[0]); b1=Gc[1]+d*Pl.polyval(X,RND[1]); B1=Gc[2]+d*Pl.polyval(X,RND[2])+d*d*RY[0]*Y
    a2=Hc[0]*X+s[0]+d*X*Pl.polyval(X,RND[3]); b2=Hc[1]*X+s[1]+d*X*Pl.polyval(X,RND[4]); B2=Hc[2]*X+s[2]+d*X*Pl.polyval(X,RND[5])+d*d*RY[1]*Y
    return a1,b1,B1,a2,b2,B2
def s_of_e(e):
    V=np.vander(c,3,increasing=True)
    val=e-c*Pl.polyval(c,Gc)
    return np.linalg.solve(V,val)
def strip_rhs(X,cc,d,s):
    Z=X*(X-1); Y=cc[0]*Z
    a1,b1,B1,a2,b2,B2=coeffs(X,Y,d,s)
    Gh=a1+b1*cc[0]+B1*cc[0]**2; Qh=a2+b2*cc[0]+B2*cc[0]**2
    return [(Qh-cc[0]*(2*X-1)*Gh)/(Z*Gh)]
def dirs(d,s,at):
    a1,b1,B1,a2,b2,B2=coeffs(float(at),0.0,d,s)
    g=np.array([a1,b1,B1]); S=np.array([a2,b2,B2])
    n=Pl.polyadd(S,Pl.polymulx(g)*(1 if at==0 else -1))
    r=np.sort(Pl.polyroots(n).real); return r,g,S
def Delta(e,d):
    s=s_of_e(e); out=[]
    r0,_,_=dirs(d,s,0); r1,_,_=dirs(d,s,1)
    for i in range(3):
        a=solve_ivp(strip_rhs,(1e-7,0.5),[r0[i]],args=(d,s),method='DOP853',rtol=1e-12,atol=1e-13).y[0,-1]
        b=solve_ivp(strip_rhs,(1-1e-7,0.5),[r1[i]],args=(d,s),method='DOP853',rtol=1e-12,atol=1e-13).y[0,-1]
        out.append(a-b)
    return np.array(out)
def residues(d,s,at):
    r,g,S=dirs(d,s,at)
    out=[]
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        out.append(Pl.polyval(r[i],g)/((r[i]-r[j])*(r[i]-r[k])))
    return np.array(out),r,g,S
class Field:
    def __init__(s,d,sv,mu=None):
        s.d=d; s.s=sv; s.mu=np.zeros(15) if mu is None else mu
    def __call__(s,X,Y):
        Z=X*(X-1); a1,b1,B1,a2,b2,B2=coeffs(X,Y,s.d,s.s)
        P=Z*Z*a1+Z*Y*b1+Y*Y*B1; Q=Z*Z*a2+Z*Y*b2+Y*Y*B2
        m=s.mu
        P+=m[0]+X*(m[1]+X*(m[2]+X*m[3]))+Y*(m[4]+X*m[5])
        Q+=m[6]+X*(m[7]+X*(m[8]+X*(m[9]+X*m[10])))+Y*(m[11]+X*(m[12]+X*m[13]))+Y*Y*m[14]
        return np.array([P,Q])
    def jac(s,X,Y,h=1e-6):
        return np.column_stack([(s(X+h,Y)-s(X-h,Y))/(2*h),(s(X,Y+h)-s(X,Y-h))/(2*h)])
def newton(F,z):
    z=np.array(z,float)
    for _ in range(50):
        dz=np.linalg.solve(F.jac(*z),F(*z)); z=z-dz
        if np.abs(dz).max()<1e-15: break
    return z
def sep(F,z,unst,dxs,xsec,h0):
    """separatrix from saddle z, unstable/stable, starting with sign dxs of x; returns y at x=xsec"""
    J=F.jac(*z); ev,vec=np.linalg.eig(J); ev=ev.real; k=int(np.argmax(ev)) if unst else int(np.argmin(ev))
    v=vec[:,k].real; v=v/np.linalg.norm(v); v=v*np.sign(v[0])*dxs
    # second order correction of the start point
    lam=ev[k]; h=h0
    D2=(F(*(z+h*v))+F(*(z-h*v)))/(2*h*h)      # = 1/2 D^2F(v,v)+...
    w=np.linalg.solve(2*lam*np.eye(2)-J,D2)
    y0=z+h*v+h*h*w
    sg=1 if unst else -1
    def rhs(t,y):
        p=F(y[0],y[1]); return sg*p/np.hypot(p[0],p[1])
    def evn(t,y): return y[0]-xsec
    evn.terminal=True
    Lm=1.6 if abs(xsec-z[0])>0.3 else 6*abs(xsec-z[0])+1e-3
    sol=solve_ivp(rhs,(0,Lm),y0,method='DOP853',rtol=1e-11,atol=1e-14,events=evn)
    if len(sol.t_events[0])==0: return np.nan
    return sol.y_events[0][0][1]

def lam_exp(F,z):
    ev=np.linalg.eigvals(F.jac(*z)).real; return -ev.min()/ev.max()
def triangle(rho,lres,site,eps):
    """model triangle (3.1): lines Y+rho_i X+h_i=0 (p), Y-rho_i X'+h_i=0 (q); branch X; diameter eps. returns vertices and 1-jet at the point"""
    sl=(-rho if site=='p' else rho)   # slopes
    h=np.array([0.0,0.0,1.0])
    def verts(h):
        V={}
        for (i,j) in ((0,1),(0,2),(1,2)):
            X=(h[i]-h[j])/(sl[i]-sl[j])*(-1)*(-1); # Y=sl X - h
            V[(i,j)]=np.array([X,sl[i]*X-h[i]])
        return V
    V=verts(h)
    if site=='p': good=V[(1,2)][0]>V[(0,1)][0]     # I right of M on line 2
    else: good=V[(0,1)][0]<V[(0,2)][0]             # I' left of S2 on line 1
    if not good: h=-h; V=verts(h)
    diam=max(np.linalg.norm(V[a]-V[b]) for a in V for b in V)
    h=h*eps/diam; V=verts(h)
    # centre: shift so that the centroid is 0
    ce=sum(V.values())/3
    V={k:v-ce for k,v in V.items()}
    h2=np.array([ -(V[(0,1)][1]-sl[0]*V[(0,1)][0]), -(V[(0,1)][1]-sl[1]*V[(0,1)][0]), -(V[(1,2)][1]-sl[2]*V[(1,2)][0])])
    # field sum l_i prod (Y-sl_j X+h_j) (1, sl_i)
    lin=[np.array([h2[i],-sl[i],1.0]) for i in range(3)]  # const, X, Y
    b=np.zeros(2); A=np.zeros((2,2))
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        c0=lin[j][0]*lin[k][0]; cx=lin[j][0]*lin[k][1]+lin[j][1]*lin[k][0]; cy=lin[j][0]*lin[k][2]+lin[j][2]*lin[k][0]
        w=np.array([1.0,sl[i]])
        b+=lres[i]*c0*w; A[:,0]+=lres[i]*cx*w; A[:,1]+=lres[i]*cy*w
    return V,b,A
def hermite(bp,Ap,bq,Aq):
    """a(X) cubic, b(X) linear with a(0)=bp,a'(0)=Ap_x,a(1)=..; b(0)=Ap_y.."""
    out=[]
    for r in range(2):
        a0,a1=bp[r],Ap[r,0]; f1,g1=bq[r],Aq[r,0]
        A2=3*(f1-a0-a1)-(g1-a1); A3=(g1-a1)-2*(f1-a0-a1)
        out.append(([a0,a1,A2,A3],[Ap[r,1],Aq[r,1]-Ap[r,1]]))
    (a,b),(a2,b2)=out
    mu=np.zeros(15); mu[0:4]=a; mu[4:6]=b; mu[6:10]=a2; mu[11:13]=b2
    return mu
AR={'S1M':('S1','M'),'S1J':('S1','J'),'S2J':('S2','J'),'MI':('M','I'),'JI':('J','I'),'JN':('J','N'),'IS1':('I','S1'),'IS2':('I','S2'),'NS2':('N','S2')}
def mkfield(u,base,d,e,eps):
    bp,Ap,bq,Aq=base
    mu=hermite(bp+eps**2*u[0:2],Ap+eps*u[2:6].reshape(2,2),bq+eps**2*u[6:8],Aq+eps*u[8:12].reshape(2,2))
    return Field(d,s_of_e(e+u[12:15]),mu)
def gapsf(arg):
    u,base,d,e,guess,eps=arg
    F=mkfield(u,base,d,e,eps); z={k:newton(F,v) for k,v in guess.items()}
    g=[]
    for a,(u,v) in AR.items():
        xs=0.5 if a in('S1J','JI','IS2') else 0.5*(z[u][0]+z[v][0])
        dx=np.sign(z[v][0]-z[u][0]); h0=2e-3*eps
        sc=1.0 if a in('S1J','JI','IS2') else eps
        g.append((sep(F,z[u],True,dx,xs,h0)-sep(F,z[v],False,-dx,xs,h0))/sc)
    return np.array(g),z
def newtonD(d):
    e=np.zeros(3)
    for it in range(8):
        D0=Delta(e,d)
        if np.abs(D0).max()<1e-12: break
        J=np.column_stack([(Delta(e+1e-5*np.eye(3)[k],d)-Delta(e-1e-5*np.eye(3)[k],d))/2e-5 for k in range(3)])
        e=e-np.linalg.solve(J,D0)
    return e
def run(d,eps):
    e=newtonD(d); s=s_of_e(e)
    lp,rp,_,_=residues(d,s,0); lq,rq,_,_=residues(d,s,1)
    Vp,bp,Ap=triangle(rp,lp,'p',eps); Vq,bq,Aq=triangle(rq,lq,'q',eps)
    base=(bp,Ap,bq,Aq); u=np.zeros(15)
    guess={'I':Vp[(1,2)],'S1':Vp[(0,2)],'M':Vp[(0,1)],'J':Vq[(0,1)]+[1,0],'S2':Vq[(0,2)]+[1,0],'N':Vq[(1,2)]+[1,0]}
    h=1e-4
    with Pool(4) as pool:
        r=pool.map(gapsf,[(u,base,d,e,guess,eps)]+[(u+h*np.eye(15)[m],base,d,e,guess,eps) for m in range(15)])
        g,z=r[0]; hist=[np.abs(g).max()]
        J=np.column_stack([(r[m+1][0]-g)/h for m in range(15)])
        for it in range(40):
            st=np.linalg.lstsq(J,-g,rcond=None)[0]
            trials=[1.0,0.5,0.25,0.1]
            rr=pool.map(gapsf,[(u+t*st,base,d,e,guess,eps) for t in trials])
            vals=[np.abs(q[0]).max() if np.all(np.isfinite(q[0])) else 9e9 for q in rr]
            k=int(np.argmin(vals))
            if vals[k]>1e8: print("no step"); break
            dx=trials[k]*st; dg=rr[k][0]-g
            J=J+np.outer(dg-J@dx,dx)/(dx@dx)
            u=u+dx; g,z=rr[k]; hist.append(np.abs(g).max())
            if hist[-1]<1e-10: break
    F=mkfield(u,base,d,e,eps)
    sv=np.linalg.svd(J)[1]
    lam={k:lam_exp(F,z[k]) for k in z}
    lim={'I':lp[1]/lp[2],'S1':lp[2]/lp[0],'M':lp[0]/lp[1],'J':lq[0]/lq[1],'S2':lq[2]/lq[0],'N':lq[1]/lq[2]}
    a=lambda k:np.log(lam[k]); ph=(a('S1')+a('S2')+a('M'))/abs(a('S1')+a('S2')+a('N'))
    b=lambda k:np.log(lim[k]); ph0=(b('S1')+b('S2')+b('M'))/abs(b('S1')+b('S2')+b('N'))
    print("d=%.3f eps=%.3f |e|=%.3f  Delta=%.0e"%(d,eps,np.abs(e).max(),np.abs(Delta(e,d)).max()),"res p",np.round(lp/lp[1],4),"res q",np.round(lq/lq[1],4))
    print("   gaps history",["%.0e"%h for h in hist]," sv9/sv1 %.1e"%(sv[8]/sv[0]))
    print("   max|lambda-limit(3.2)|=%.2e"%max(abs(lam[k]-lim[k]) for k in lam)," phi=%.4f limit(3.2) %.4f  A1/A2=%.4f"%(ph,ph0,np.log(l[2]**2/(l[0]*l[1]))/np.log(l[0]**2/(l[1]*l[2]))))
    # antisaddles
    return
if __name__=='__main__':
    run(float(sys.argv[2]),float(sys.argv[3]))
