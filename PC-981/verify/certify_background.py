"""STEP A (rigorous).  Reads the approximate DSS solution (bgqH file) and defines from it EXACT polynomials q_a (even harmonics,
q_a(S,1)=1), H_a (odd harmonics) and the number mu_a.  Computes rigorous enclosures (Fourier-Chebyshev polynomial + uniform error on
{|Im S|<=1/2} x D1, D1 = closed ellipse with foci 0,b and semi-minor axis semi) of the background functions
   a0=x/eta, i0=1/a0, iq=1/q, phx=phi_x=Psi/x, g, kap, psx=Psi_x, B=2q(S,0), k1=kap(S,1)
and of the residuals of   q_S+mu(eta-1)q_eta = -mu B(kap-k1)q,   H_S+mu(eta-1)H_eta = mu B kap Psi.
Formulas (no cancellation):  a0^2 phx=A1[a0 H_eta], Psi=eta a0 phx, (ln g)_eta=eta a0 q phx^2, 2 a0^2 kap=eta A2[a0^2 phx^2 g q],
   Psi_x=H_eta/q-phx,  A_m[f]=eta^{-m-1} int_0^eta t^m f dt.  Quotients are certified through their defect (fc.quotient).
usage: certify_background.py bgqH.txt out.npz semi_num semi_den K N [prec]"""
import sys,time,json
from fc import *
STRIP=(1,2)
def load(fn,prec):
    L=open(fn).read().split('\n'); M,N,bn,bd=map(int,L[0].split()); setup((bn,bd),(1,10),prec); mu=arb(L[1]).mid(); rows=[[arb(t).mid() for t in l.split()] for l in L[2:] if l.strip()]; assert len(rows)==2*N
    return M,N,(bn,bd),mu,arb_mat(rows[:N]),arb_mat(rows[N:])
def dft(tab,M,N,par):
    pi=arb.pi(); K=M//2-1; js=[par+2*k for k in range(K+1)]; C=[[(pi*((j*k)%(2*M))/M).cos()/M for j in js] for k in range(M)]; S=[[-(pi*((j*k)%(2*M))/M).sin()/M for j in js] for k in range(M)]; R,I=tab*arb_mat(C),tab*arb_mat(S); r=zeros(K,N-1)
    for k in range(K+1):
        for n in range(N): r[k,n]=acb(R[n,k].mid(),I[n,k].mid())
    return FC(r,par)
DEFPREC=480                                                      # the exact polynomials are DEFINED by the midpoints of this 480-bit computation, whatever precision is used afterwards
def approx(fn,semi,prec):
    """the exact polynomials q_a,H_a and mu_a"""
    M,N0,b,mu,Q,Hh=load(fn,DEFPREC); setup(b,semi,DEFPREC,STRIP); T=chebT(N0-1,2/X.b-1)
    q1=arb_mat([T])*Q; Q=arb_mat([[Q[n,k]/q1[0,k] for k in range(M)] for n in range(N0)]); q=dft(Q,M,N0,0); H=dft(Hh,M,N0,1); q=q-(trace(q,1)-1); flint.ctx.prec=prec; return b,mu,q,H
def background(fn,semi,K,N,prec=230,short=False):
    """short: only the functions needed by correction.py"""
    t0=time.time(); fl=lambda v:'%.3e'%float(v.mid()); say=lambda *a:print(*a,' [%.0fs]'%(time.time()-t0),flush=True); b,mu,q,H=approx(fn,semi,prec); half=arb(1)/2; P=lambda *f:prod(K,N,*f)
    qx,Hx=q,H; q,H=qx.trunc(100,320),Hx.trunc(100,320)                      # exact polynomials / truncations with error (used in products)
    a0=avg(q); i0=inverse(a0,min(K,44),min(N,200)); iq=inverse(q,min(K,44),min(N,260)); I2=up(i0.norm()**2); say('norms q,H,1/a0,1/q',*map(fl,(q.norm(),H.norm(),i0.norm(),iq.norm())),'errors',fl(i0.err),fl(iq.err))
    He=deta(Hx).trunc(100,320); a2=P(a0,a0); phx=quotient(avg(P(a0,He),1),a2,I2,K,N); say('phi_x: error',fl(phx.err)); ap=P(a2,phx,phx); Psi=teta(P(a0,phx)).trunc(K,N); Gp=P(teta(phx).trunc(K,N),P(a0,q),phx); g,_=expint(Gp,K,N); say('g: error',fl(g.err)); gq=P(g,q)
    if short: return b,mu,dict(q=q,H=H,i0=i0,iq=iq,phx=phx,g=g,gq=gq,m3=P(phx,q)*2),None
    kap=quotient(teta(avg(P(ap,gq),2)).trunc(K,N),a2*2,up(I2/2),K,N); say('kappa: error',fl(kap.err)); k1=trace(kap,1).trunc(K,0); B=trace(q,0)*2; muB=B*mu; bk=P(kap,muB)
    rq=qx.dS()+(teta(deta(qx))-deta(qx))*mu+P(P(kap-k1,muB),q); rH=Hx.dS()+(teta(deta(Hx))-deta(Hx))*mu-P(bk,Psi); say('RESIDUALS sup over strip x D1 (crude 2-d bound):  q-equation <=',fl(rq.norm()),'  H-equation <=',fl(rH.norm()))
    psx=(P(He,iq)-phx).trunc(K,N); m3=P(phx,q)*2; m6=P(P(phx,g),muB)*half; m5=P(psx,muB)*half; say('multipliers')
    return b,mu,dict(q=q,H=H,a0=a0,i0=i0,iq=iq,phx=phx,g=g,gq=gq,kap=kap,k1=k1,Psi=Psi,B=B,psx=psx,m3=m3,m5=m5,m6=m6,m7=bk),dict(rq=rq.norm(),rH=rH.norm())
def pack(F,cut=1e-26):
    """hi+lo double-double coefficients, all rounding and the coefficients dropped below `cut' are added to err"""
    s=[float(v.mid()) for v in F.colsum()]; sj=[float(sum((abs(v) for v in F.a[k] if v is not Z),arb(0)).mid()) for k in range(F.K+1)]
    N=max([n for n,v in enumerate(s) if v*float(X.rho1.mid())**n>cut]+[0]); K=max([k for k,v in enumerate(sj) if v>cut]+[0]); T=F.trunc(K,N); hi=np.zeros((K+1,N+1,2)); lo=np.zeros((K+1,N+1,2)); d=zeros(K,N)
    for k in range(K+1):
        for n in range(N+1):
            v=T.a[k,n]
            if v is Z: continue
            for i,c in enumerate((v.real,v.imag)): h=float(c.mid()); l=float((c-arb(h)).mid()); hi[k,n,i]=h; lo[k,n,i]=l
            d[k,n]=v-acb(arb(hi[k,n,0])+arb(lo[k,n,0]),arb(hi[k,n,1])+arb(lo[k,n,1]))
    e=up(T.err+FC(d,F.par).norm()); ef=float(e.upper())*(1+1e-10); return hi,lo,ef
if __name__=='__main__':
    a=sys.argv; semi=(int(a[3]),int(a[4])); b,mu,f,res=background(a[1],semi,int(a[5]),int(a[6]),*map(int,a[7:8])); out={}; J=dict(b=b,semi=semi,mu=mu.str(60,radius=False),residual_q=float(res['rq'].upper())*(1+1e-10),residual_H=float(res['rH'].upper())*(1+1e-10),norm_D1={},err_D1={})
    for k,F in f.items():
        hi,lo,e=pack(F); out['hi_'+k],out['lo_'+k],out['err_'+k],out['par_'+k]=hi,lo,e,F.par; J['norm_D1'][k]=float(F.norm().upper())*(1+1e-10); J['err_D1'][k]=float(F.err.upper()); print('%-4s stored %-14s sup norm on D1 <= %.4g   certified error %.2e   error of stored version %.2e'%(k,hi.shape,J['norm_D1'][k],J['err_D1'][k],e))
    m=float(mu); np.savez_compressed(a[2],b=b,semi=semi,mu_hi=m,mu_lo=float((mu-arb(m)).mid()),**out); J.update(strip=STRIP); json.dump(J,open(a[2].replace('.npz','.json'),'w'),indent=1)
