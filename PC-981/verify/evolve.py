"""STEP C2 (rigorous).  Certified half-echo map S_B: E(0)->E(2pi) of  E_S+mu(eta-1)E_eta=K(S)E  on X_D.
Approximate solutions E_n (initial value e_n, n<Nc) are computed on time panels (unions of growth.py cells; short near S=0, where high
degrees decay fast) as polynomials in time (degree Mt) with values in span(e_0..e_{N1-1})
(float64, any method: here collocation + Picard with implicit transport).  Their residual is a polynomial in time up to a tiny error, so it is
bounded by its values at Q Gauss-Chebyshev nodes times the Lebesgue constant; it is evaluated in 80-bit arithmetic (u=2^-64) and its rounding error is
bounded a priori (|fl(AB)-AB|<=gamma_n|A||B|).
Duhamel + growth bound (growth.py) give the error at S=2pi:   |(S_B-S_a)f|_D <= eps |f|_D  for all f in X_D,  S_a f=sum_{n<Nc} f_n E_n(2pi).
Norms: a function sum v_k e_k is bounded on D_S by sum |v_k| varpi_k, varpi_k=cosh(k ln rho_S)/cosh(k ln rho), D_S=conv(0,flow_{S-2pi}(D)) c E_{rho_S}.
usage: evolve.py kmatrix.npz growth.npz out.npz cells(e.g. 1,1,2,4,8,16,16,16,32; last entry repeated) Mt d Nc N1"""
import sys,time,numpy as np
from multiprocessing.pool import ThreadPool
from numpy.polynomial import chebyshev as C
LD=np.longdouble; assert np.finfo(LD).eps<1.1e-19; PI=np.arccos(LD(-1)); U=2.0**-64; gam=lambda n:n*U/(1-n*U)*(1+1e-10); INF=1+1e-9        # INF: inflation covering the O(1e-13) relative rounding of the nonnegative bound computations
class Data:
    def __init__(s,fk,fg):
        d=np.load(fk); s.Kre,s.Kim=d['Kre'],d['Kim']; s.h1=len(s.Kre)-1; s.NR=s.Kre.shape[1]; s.rho0=float(d['rho']); s.rho=s.rho0*(1+1e-14); s.bq=[int(v) for v in d['b']]; s.b=s.bq[0]/s.bq[1]; q=[int(v) for v in d['semi']]; q=LD(q[0])/q[1]*2*s.bq[1]/s.bq[0]; s.rhoL=q+np.sqrt(q*q+1); assert abs(s.rhoL-s.rho0)<1e-15; s.muL=LD(float(d['mu']))+LD(float(d['mu_lo'])) if 'mu_lo' in d else LD(float(d['mu'])); s.mu=float(d['mu']); s.semi=float(d['semi'][0])/float(d['semi'][1]); s.d_op,s.drop,s.round=float(d['d_op']),d['drop'],d['round']
        g=np.load(fg); assert tuple(g['semi'])==tuple(d['semi']); s.c=g['c']; s.p=g['p']; s.NS=len(s.c); s.lr=np.log(s.rho); a=np.sqrt(s.b**2/4+s.semi**2); th=np.linspace(0,np.pi,4001); z=s.b/2+a*np.cos(th)+1j*s.semi*np.sin(th); s.zb=z; s.a=a; dth=th[1]/2
        P=(s.p[0]*z+s.p[1]*z*z+s.p[2]*z**3).real; e=a*dth*(abs(s.p[0])+2*abs(s.p[1])*1.1+3*abs(s.p[2])*1.21)+1e-12; s.om_sup=np.exp(P.max()+e); s.om_inf=np.exp(P.min()-e)     # sup|omega|, inf|omega| over D (extrema of Re p on dD)
        n=np.arange(s.NR); s.lch=np.logaddexp(n*s.lr,-n*s.lr)-np.log(2)
    def rhoS(s,S):
        """Bernstein parameter of a confocal ellipse containing D_S (|w-1|+|w+1| is convex, its maximum over D_S is attained at 0 or on flow(dD))"""
        e=np.exp(-s.mu*(2*np.pi-S)); w=2*(1+e*(s.zb-1))/s.b-1; m=(abs(w-1)+abs(w+1)).max()+2*(2/s.b)*s.a*e*(np.pi/8000)*1.001+1e-13; r=m/2+np.sqrt(m*m/4-1); return min(r,s.rho)
    def varpi(s,S): n=np.arange(s.NR); l=np.log(s.rhoS(S)); return np.exp(np.logaddexp(n*l,-n*l)-np.log(2)-s.lch)*(1+1e-12)
    def K(s,S):
        k=np.arange(1,s.h1+1); return s.Kre[0]+2*np.tensordot(np.cos(k*S),s.Kre[1:],1)-2*np.tensordot(np.sin(k*S),s.Kim[1:],1)
    def KL(s,S,N1):
        """the same in 80-bit arithmetic, first N1 columns; error <= gamma_{2h1+8}|K|+2e-18 sum k|K_k|"""
        k=np.arange(1,s.h1+1).astype(LD); c,sn=2*np.cos(k*S),-2*np.sin(k*S); r=s.Kre[0][:,:N1].astype(LD)
        for i in range(s.h1): r+=c[i]*s.Kre[i+1][:,:N1]+sn[i]*s.Kim[i+1][:,:N1]
        return r
def cheb_exact(t,Mt):
    """T_m(t_q), T_m'(t_q)=m U_{m-1}(t_q), 0<=m<=Mt, for float64 numbers t_q, correctly rounded up to 2 ulp in 80-bit arithmetic (recurrences in ball arithmetic)"""
    from flint import arb,ctx; old,ctx.prec=ctx.prec,200; V=np.zeros((len(t),Mt+1),LD); D=np.zeros((len(t),Mt+1),LD)
    def ld(x): h=float(x.mid()); return LD(h)+LD(float((x-arb(h)).mid()))
    for q in range(len(t)):
        x=arb(float(t[q])); T=[arb(1),x]; W=[arb(1),2*x]
        for m in range(2,Mt+1): T.append(2*x*T[-1]-T[-2]); W.append(2*x*W[-1]-W[-2])
        V[q]=[ld(v) for v in T]; D[q]=[LD(0)]+[ld(m*W[m-1]) for m in range(1,Mt+1)]
    ctx.prec=old; return V,D
def transport(N,b,mu,lch,ty=float):
    """matrix of mu(eta-1)d/deta = mu(w-w1)d/dw in the scaled basis: T_n'=2n sum'_{k<n,k!=n mod 2}T_k, (w-w1)T_k=(T_{k+1}+T_{|k-1|})/2-w1 T_k.
    relative entry error <1e-16 for ty=longdouble"""
    A=np.zeros((N+1,N),ty); w1=2/b-1
    for n in range(1,N):
        k=np.arange(n-1,-1,-2); c=np.where(k==0,1.,2.)*n; A[k+1,n]+=c/2*np.where(k==0,2,1); m=k>0; A[k[m]-1,n]+=c[m]/2; A[k,n]-=w1*c
    A=A[:N]; return mu*A*np.exp(lch[:N,None]-lch[None,:N])
def panel_solver(AV,h,Mt):
    N=len(AV); tk=-np.cos(np.pi*(np.arange(Mt)+.5)/Mt); V=C.chebvander(tk,Mt); D=np.array([C.chebval(tk,C.chebder(np.eye(Mt+1)[m])) if m else 0*tk for m in range(Mt+1)]).T; V0=np.vstack([V,np.zeros(Mt+1)]); D0=np.vstack([D,(-1.)**np.arange(Mt+1)]); a=np.diag(AV); inv=np.linalg.inv(D0[None]+.5*h*a[:,None,None]*V0[None]); bs=32
    def solve(F,E0):
        """coefficients X (Mt+1,N,Nc) of the collocation solution of X'=-(h/2)AV X+F, X(-1)=E0;  F: values at tk"""
        rhs=np.concatenate([F,E0[None]],0); X=np.zeros_like(rhs)
        for hi in range(N,0,-bs):
            lo=max(0,hi-bs); r=rhs[:,lo:hi]
            if hi<N: Y=np.tensordot(V0,X[:,hi:],1); r=r-.5*h*np.matmul(AV[lo:hi,hi:],Y)
            for n in range(hi-1,lo-1,-1):
                q=r[:,n-lo]
                if n+1<hi: q=q-.5*h*(V0 @ np.tensordot(X[:,n+1:hi],AV[n,n+1:hi],(1,0)))
                X[:,n]=inv[n]@q
        return X
    return tk,V,solve
def main(fk,fg,out,cells,Mt,d,Nc,N1):
    t0=time.time(); s=Data(fk,fg); NR=s.NR; cell=2*np.pi/s.NS; sz=list(cells); pool=ThreadPool(5)
    while sum(sz)<s.NS: sz.append(min(cells[-1],s.NS-sum(sz)))
    assert sum(sz)==s.NS; Np=len(sz); nl=np.arange(NR).astype(LD)*np.log(s.rhoL); AL=transport(NR,LD(s.bq[0])/s.bq[1],s.muL,np.logaddexp(nl,-nl)-np.log(LD(2)),LD); AV=AL.astype(float); aAV=abs(AV)*(1+1e-13); w=np.where(np.arange(s.h1+1)==0,1.,2.); aK=[abs(s.Kre[k])+abs(s.Kim[k]) for k in range(s.h1+1)]; Kb=sum(w[k]*aK[k] for k in range(s.h1+1)); Kb1=sum(w[k]*k*aK[k] for k in range(s.h1+1))
    Q=Mt+d+1; tq=-np.cos(np.pi*(np.arange(Q)+.5)/Q); Lam=(1+2/np.pi*np.log(Q))*1.001; Vq,Dq=cheb_exact(tq,Mt); msq=np.arange(Mt+1.)**2; sg=(-1.)**np.arange(Mt+1)
    E0=np.zeros((N1,Nc)); E0[np.arange(Nc),np.arange(Nc)]=1; prev=E0.copy(); prevL=E0.astype(LD); prevW=np.zeros((N1,Nc)); tail=np.append(np.cumsum(s.c[::-1])[::-1]*cell*INF,0.); tail+=1e-9*abs(tail)     # tail[i]=int_{S_i}^{2pi}c, S_i=i*cell
    err=np.zeros(Nc); mxit=0; ic=0; solvers={}; cellL=2*PI/s.NS
    for j,nc in enumerate(sz):
        S0=ic*cell; h=nc*cell; tk,Vk,solve=solvers[nc]=solvers.get(nc) or panel_solver(AV[:N1,:N1],h,Mt); Kk=[s.K(S0+.5*h*(t+1))[:N1,:N1] for t in tk]; Y=np.repeat(prev[None],Mt,0); old=np.inf
        for it in range(40):
            F=.5*h*np.array([K@y for K,y in zip(Kk,Y)]); X=solve(F,prev); Yn=np.tensordot(Vk,X,1); dl=abs(Yn-Y).max(); Y=Yn
            if dl<3e-16*max(1,abs(Y).max()) or (it>8 and dl<1e-14 and dl>.5*old): break
            old=dl
        X=X.astype(LD); X[0]+=prevL-np.tensordot(sg,X,1); mxit=max(mxit,it+1); vp=s.varpi(S0+h); W0=abs(X).sum(0).astype(float)*INF; W1=np.tensordot(msq,abs(X),1).astype(float)*INF; y=vp@(aAV[:,:N1]+Kb[:,:N1])
        epsd=np.array([4*sum(np.exp(m*np.log(k*h/4)-sum(np.log(np.arange(1,m+1)))) for m in range(d+1,d+40)) if k else 0. for k in range(s.h1+1)]); Kd=sum(w[k]*epsd[k]*aK[k] for k in range(s.h1+1))      # |e^{i om t}-interp_d| <= 4 sum_{m>d}(om/2)^m/m!, om=k h/2
        # a priori rounding bound of the computed residual + operator errors (columnwise, varpi-weighted l1 norm); 3e-16 covers the rounding of the
        # entries of the transport matrix (1e-16) and all mu with |mu/mu_a-1|<=1e-16 (both operators are proportional to mu)
        g1,g2=gam(Mt+8),gam(N1+8); e_round=2/h*g1*(vp[:N1]@W1)+(g1+g2+3e-16)*(y@W0)+(gam(2*s.h1+8)*(vp@Kb[:,:N1])+2e-18*(vp@Kb1[:,:N1]))@W0; e_op=s.d_op*(vp[:N1]@W0)+(s.drop[:N1]+s.round[:N1])@W0; e_d=(vp@Kd[:,:N1])@W0
        def node(q): R=(AL[:,:N1]-s.KL(cellL*ic+cellL*nc/2*(LD(tq[q])+1),N1))@np.tensordot(Vq[q],X,1); R[:N1]+=2/(cellL*nc)*np.tensordot(Dq[q],X,1); return vp@abs(R).astype(float)
        mx=np.max(pool.map(node,range(Q)),0); res=(Lam*(mx+e_round+e_d)+e_d+e_op)*INF; vp0=s.varpi(S0); jump=(vp0[:N1]@(abs(np.tensordot(sg,X,1)-prevL).astype(float)+g1*(W0+prevW)))*INF
        # Duhamel: residual on the panel times exp(int_S^{2pi}c) (c constant on cells), jump at the left end
        wgt=sum(cell*np.exp(max(tail[ic+i],tail[ic+i+1])) for i in range(nc))*INF; err+=(wgt*res+np.exp(tail[ic])*INF*jump)/s.om_inf*INF; prevL=X.sum(0); prev=prevL.astype(float); prevW=W0; ic+=nc
        print('panel %2d/%d (%d cells) it %d  max res %.1e, sum %.1e (computed %.1e rounding %.1e interp %.1e op %.1e) jump %.0e  max|E| %.1f   %.0fs'%(j+1,Np,nc,it+1,res.max(),res.sum(),mx.max(),e_round.max(),e_d.max(),e_op.max(),jump.max(),(vp[:N1]@abs(prev)).max(),time.time()-t0),flush=True)
    err=(err+(gam(Mt+8)+1.2e-16)*(W0.sum(0))/s.om_inf)*s.om_sup*INF; n=np.arange(Nc); beta=1+np.exp(-2*n*s.lr); beta[0]=1; e1=float((beta*err).sum())*INF
    r0=s.rhoS(0.); q=r0/s.rho; tailsum=2*(1+s.rho**(-2*Nc))*q**Nc/(1-q)*(1+r0**(-2*Nc))/1; e2=s.om_sup/s.om_inf*np.exp(tail[0])*tailsum*INF                       # |f_n|<=beta_n, |e_n|<=(rho_0/rho)^n(1+rho_0^-2n) on D_0
    print('exponent int c = %.3f, sup|om|/inf|om| = %.2f, rho=%.4f rho_0=%.4f; error from columns %.3e, from tail n>=%d %.3e  =>  |S_B-S_a| <= eps = %.3e  (%d Picard its)  %.0fs'%(tail[0],s.om_sup/s.om_inf,s.rho,r0,e1,Nc,e2,e1+e2,mxit,time.time()-t0))
    gp=cell*np.maximum(s.c,0).sum()*INF; np.savez(out,Sa=prev,eps=(e1+e2)*INF,rho=s.rho,exponent=tail[0],exponent_plus=gp,om_sup=s.om_sup,om_inf=s.om_inf,colerr=err,semi=np.load(fk)['semi'],mu=s.mu,b=s.b)
if __name__=='__main__': a=sys.argv; main(a[1],a[2],a[3],[int(v) for v in a[4].split(',')],*map(int,a[5:9]))
