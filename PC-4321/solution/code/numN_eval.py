#!/usr/bin/env python3
"""Part N (NUMERICAL, no proof).  Step 2: summation of the power series of numN_flow.py up to the AdS5 boundary, and tests.

  numN_eval.py report FILE[:M[:LC[:R]]] [STEP] boundary curve, AdS5 test, s, causality; then at 0.05...0.98 min r_inf: residual of the full 5D equations, s, surface gravity on the axis, size of the Legendre coefficients in groups of STEP degrees (default 32)
  numN_eval.py outside FILE[:M[:LC[:R]]]       the same signs on a grid (latitude, r/r_inf(x)) that covers the whole exterior, and the residual at r/r_inf(x)=0.5...0.995 (needs R)
  numN_eval.py boundary FILE[:M[:LC]] ...      boundary data at nine latitudes (comparison of resolutions)
  numN_eval.py leading FILE[:M[:LC]] ...       s(r_inf)/(12 sqrt3 s(0)) averaged over eight windows in latitude, compared with the leading order (N4)
  numN_eval.py profile FILE[:M[:LC]] r ...     z/z(0) along the meridian and min s at the given radii
  numN_eval.py horizon FILE ...                smoothness of the horizon r=0 in ingoing coordinates (condition (N2))
  numN_eval.py scan FILE ...                   both signs of the amplitude: how far the sums can be used, and z/z(0) there
M: use only the orders <= M; LC: use only the Legendre degrees < LC; R: sum without Pade approximants (see below).  Environment: PREC (bits, default 480).

Summed fields: z=e^{-nu} (zero at the conformal boundary), z^2 G_ab, A.  Every Legendre coefficient (in xi) is a power series in r; its value at r is the median of eight Pade approximants ([n,n] and [n-1,n], n=M/2-3..M/2), its error
their median absolute deviation.
With R: the power series is re-expanded in w, r=4Rw/(1-w)^2, and summed as a polynomial in w (the plane cut along r<-R is mapped to the unit disc; no poles); its error: size of the last two terms.  g=(dr^2/r^2+dx^2/Q+z^2 G)/z^2 is asymptotically locally AdS5 iff |dz|^2=l/4 at z=0 (l=|Lambda|) and z^2 G is non-degenerate there.
s=r f/D: f=norm of the part of d_2 orthogonal to d_1, -D^2=determinant of the (t,phi2) block orthogonal to d_1; s=(F/Gamma)^(1/2) at r=0; t is a time function where s>0."""
import os,sys,time,pickle,math
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import numpy as np
from flint import arb, arb_mat, arb_series, ctx
from numN_flow import FN, ODD, xpoly
from thmF_modes import residual                                                                       # full 5D field equations from the 2-jets of g and A (independent of numN_flow.node)
cheb=np.polynomial.chebyshev; legv=np.polynomial.legendre.legval; SF=['z','a','b','c','d','e','f','al','be','ga']; MET=SF[1:7]
def hor(c,z):
    s=arb(0)
    for a in c[::-1]: s=s*z+a
    return s
def spec(a): return (lambda t: (t[0],int(t[1]) if t[1] else None,int(t[2]) if t[2] else None,float(t[3]) if t[3] else None))((a.split(':')+['','',''])[:4])
class Sol:
    def __init__(o,fn,Mm=None,Lc=None,R=None):
        d=pickle.load(open(fn,'rb')); X=[arb(z).mid() for z in d['Xi']]; N=o.N=d['N']; M=min(Mm or 10**9,len(d['u']['a'])-1); M=o.M=M-M%2; h=len(X); o.name=os.path.basename(fn); o.l=float(arb(d['l'])); o.lam=d['lam']; o.Np=min(d['Np'],Lc or N); o.c=np.array(d['c']); o.XP=xpoly(o.c); o.c1=cheb.chebder(o.c); P=[[arb(1)]*h,list(X)]
        for L in range(1,N): P.append([(((2*L+1)*x*a-L*b)/(L+1)).mid() for x,a,b in zip(X,P[L],P[L-1])])
        w=[(2*(1-x*x)/(N*P[N-1][i])**2).mid() for i,x in enumerate(X)]; o.Ls={k:[L for L in range(N if k=='q' else o.Np) if L%2==int(k in ODD)] for k in SF+['q']}; W={L:[((2*L+1)*w[i]*P[L][i]).mid() for i in range(h)] for L in range(N)}
        ctx.cap=M+1; U={k:[arb_series([arb(d['u'][k][m][i]).mid() for m in range(M+1)],M+1) for i in range(h)] for k in FN}; z=[(-q).exp() for q in U['nu']]; V={'z':z}; V.update({k:[a*b*b for a,b in zip(U[k],z)] for k in MET}); V.update({k:U[k] for k in ('al','be','ga')})
        co={k:(arb_mat([W[L] for L in o.Ls[k]])*arb_mat([[(v[m].mid() if v.length()>m else arb(0)) for m in range(M+1)] for v in V[k]])).mid() for k in SF}; big=max(abs(float(co['z'][i,m])) for i in range(len(o.Ls['z'])) for m in (M-1,M))
        o.sc=arb(float('%.3g'%(max(big,1e-300)**(-1/M)))); o.P={}; ps=[o.sc**j for j in range(M+1)]; o.R=R                 # unit of r: about the radius of convergence
        if R: B=arb_mat([[(arb(4*R)**m*arb(math.comb(n+m-1,n-m))).mid() if 1<=m<=n else arb(int(n==m)) for n in range(M+1)] for m in range(M+1)]); co={k:(co[k]*B).mid() for k in SF}            # r^m=(4R)^m sum_n binom(n+m-1,n-m) w^n
        for k in SF:
            o.P[k]=[]
            for i in range(len(o.Ls[k])):
                if R: o.P[k].append([([co[k][i,j] for j in range(M+1)],[arb(1)])]); continue
                c=[(co[k][i,j]*ps[j]).mid() for j in range(M+1)]; pp=[]
                for p,q in [(n-e,n) for n in range(M//2-3,M//2+1) for e in (1,0)]:
                    try: y=arb_mat(q,q,[c[p+1+u-(j+1)] if p+u-j>=0 else arb(0) for u in range(q) for j in range(q)]).solve(arb_mat(q,1,[-c[p+1+u] for u in range(q)]),algorithm='approx'); Q=[arb(1)]+[y[u,0].mid() for u in range(q)]
                    except ZeroDivisionError: continue
                    pp.append(([sum((Q[j]*c[u-j] for j in range(min(u,q)+1)),arb(0)).mid() for u in range(p+1)],Q))
                o.P[k].append(pp)
        q=arb_mat([W[L] for L in o.Ls['q']])*arb_mat([[arb(v).mid()] for v in d['q']]); o.q=[q[i,0].mid() for i in range(len(o.Ls['q']))]; o.qf=np.zeros(N); o.qf[o.Ls['q']]=[float(z) for z in o.q]; o.err={}; o.sg=None
    def var(o,r):
        if not o.R: return r/o.sc
        q=(1+r/arb(o.R)).sqrt(); return (q-1)/(q+1)
    def full(o,k,r):
        """Legendre coefficients of the field k at the radius r (median), o.err[k]: their errors"""
        t=o.var(arb(repr(float(r)))); v=np.zeros(o.N); e=np.zeros(o.N)
        for L,pp in zip(o.Ls[k],o.P[k]):
            if pp: w=np.array([float(hor(p,t)/hor(q,t)) for p,q in pp]); v[L]=np.median(w); e[L]=np.median(np.abs(w-v[L])) if not o.R else sum(abs(float(pp[0][0][j]*t**j)) for j in (o.M-1,o.M))
        o.err[k]=e; return v
    def fields(o,r,xi):
        """fields at the latitudes xi, and the size of the coefficients of every degree relative to the largest one (maximum over the fields), with errors"""
        sp=np.zeros(o.N); se=np.zeros(o.N); E={}
        for k in SF:
            c=o.full(k,r); m=np.abs(c).max(); E[k]=legv(xi,c)
            if m>1e-8: sp=np.maximum(sp,np.abs(c)/m); se=np.maximum(se,o.err[k]/m)
        return E,sp,se
    def x(o,th): c=o.c; d=2*np.sum([c[j]*np.sin(j*(np.pi/2-th)/2)**2 for j in range(len(c))],axis=0); return 1-d,d*(2-d)        # x, 1-x^2 at xi=sin(th)
    def z0(o,xi): return o.fields(1e-9,xi)[0]['z']
    def chi0(o): th=(np.arange(2000)+0.5)/2000*np.pi/2; x,S=o.x(th); xi=np.sin(th); return np.sum(cheb.chebval(xi,o.c1)*np.cos(th)/np.sqrt(S*legv(xi,o.qf)))*np.pi/4000
    def causal(o,E,S):
        """block (t,phi2) orthogonal to d_1 (scaled with z^2 and powers of r): f=norm of d_2, D=sqrt(c^2-a f); returns f/D (norm of the S^1), g_11/S, det of the block (d_1,d_2)/S, f, D, a"""
        f=E['f']-S*E['e']**2/E['d']; c=E['c']-S*E['b']*E['e']/E['d']; a=E['a']-S*E['b']**2/E['d']; D=np.sqrt(np.maximum(c*c-a*f,1e-300)); return f/D,E['d'],E['d']*E['f']-S*E['e']**2,f,D,a
    def boundary(o,th,rmax=40.0,n=14):
        """r_inf(x): first zero of z along each latitude (bracket on a table in ln r, then Chebyshev interpolation in ln r)"""
        xi=np.sin(th); rs=np.exp(np.linspace(np.log(1.0),np.log(rmax*2.2),60)); Z=[]
        for r in rs:
            Z.append(legv(xi,o.full('z',r)))
            if Z[-1].max()<0: break
        else: raise ValueError('z does not vanish at all latitudes')
        rs=rs[:len(Z)]; j=np.argmax(np.array(Z)<0,axis=0); lo=rs[max(0,j.min()-1)]; hi=rs[j.max()]; t=np.cos((np.arange(n)+0.5)*np.pi/n); C=cheb.chebfit(t,np.array([legv(xi,o.full('z',np.exp(np.log(lo)+(a+1)/2*np.log(hi/lo)))) for a in t]),n-1); out=[]
        for i in range(len(th)):
            a,b=-1.0,1.0
            for _ in range(60): m=(a+b)/2; a,b=(m,b) if cheb.chebval(m,C[:,i])>0 else (a,m)
            out.append((a+b)/2)
        return lo*np.exp((np.array(out)+1)/2*np.log(hi/lo))
    def on(o,th,rinf):
        """fields and r d_r of the fields on the curve r=rinf(x)"""
        n=14; lo,hi=rinf.min()*0.999,rinf.max()*1.001; t=np.cos((np.arange(n)+0.5)*np.pi/n); xi=np.sin(th); tt=2*np.log(rinf/lo)/np.log(hi/lo)-1; E={}; T=[o.fields(np.exp(np.log(lo)+(a+1)/2*np.log(hi/lo)),xi)[0] for a in t]
        for k in SF: C=cheb.chebfit(t,np.array([e[k] for e in T]),n-1); D=cheb.chebder(C); E[k]=np.array([cheb.chebval(a,C[:,i]) for i,a in enumerate(tt)]); E[k+'_y']=np.array([cheb.chebval(a,D[:,i]) for i,a in enumerate(tt)])*2/np.log(hi/lo)
        return E
    def jet(o,k,r):
        ctx.cap=3; t=o.var(arb_series([arb(repr(float(r))),1],3)); out=[]
        for pp in o.P[k]:
            f=[hor(p,t)/hor(q,t) for p,q in pp]; v=[]
            for i in range(3): s=sorted((g[i].mid() for g in f),key=float); n=len(s); v.append(((s[(n-1)//2]+s[n//2])/2).mid())
            out.append((v[0],v[1],2*v[2]))
        return out
    def res5(o,r,ths):
        """residual of the full 5D Einstein and Maxwell equations at the points (r,theta), in units of |Lambda| (Einstein equations with mixed indices, orthonormalised components)"""
        mul=lambda A,B: np.array([A[0]*B[0],A[1]*B[0]+A[0]*B[1],A[2]*B[0]+A[0]*B[2],A[3]*B[0]+2*A[1]*B[1]+A[0]*B[3],A[4]*B[0]+A[1]*B[2]+A[2]*B[1]+A[0]*B[4],A[5]*B[0]+2*A[2]*B[2]+A[0]*B[5]]); mm=lambda *a: a[0] if len(a)==1 else mul(a[0],mm(*a[1:]))
        fr=lambda a,b,c: np.array([a,b,0,c,0,0]); fx=lambda a: np.array([float(a[0]),0,float(a[1]),0,0,float(a[2])]); inv=lambda A: np.array([1/A[0],-A[1]/A[0]**2,-A[2]/A[0]**2,2*A[1]**2/A[0]**3-A[3]/A[0]**2,2*A[1]*A[2]/A[0]**3-A[4]/A[0]**2,2*A[2]**2/A[0]**3-A[5]/A[0]**2]); J={k:o.jet(k,r) for k in SF}; tot=[]
        for th in ths:
            xi=arb(repr(float(th))).sin().mid(); x=o.XP[0](xi).mid(); d1X=o.XP[1](xi); d2X=o.XP[2](xi); z1=1/d1X; z2=-d2X/d1X**3; S=1-x*x; P=[arb(1),xi]; D=[arb(0),arb(1)]; DD=[arb(0),arb(0)]
            for L in range(1,o.N): P.append((((2*L+1)*xi*P[L]-L*P[L-1])/(L+1)).mid()); D.append((D[L-1]+(2*L+1)*P[L]).mid()); DD.append((DD[L-1]+(2*L+1)*D[L]).mid())
            DD=[(u*z1*z1+v*z2).mid() for u,v in zip(DD,D)]; D=[(v*z1).mid() for v in D]; q=[sum((c*T[L] for c,L in zip(o.q,o.Ls['q'])),arb(0)).mid() for T in (P,D,DD)]; iQ=(lambda a,b,c: (1/a,-b/a**2,2*b*b/a**3-c/a**2))(S*q[0],S*q[1]-2*x*q[0],S*q[2]-4*x*q[1]-2*q[0])
            K={k:np.array([float(sum((v[i]*T[L] for L,v in zip(o.Ls[k],J[k])),arb(0)).mid()) for i,T in ((0,P),(1,P),(0,D),(2,P),(1,D),(0,DD))]) for k in SF}; Sx=fx((S,-2*x,arb(-2))); rr=fr(r,1,0); iz=inv(K['z']); g_=lambda *a: mm(mul(iz,iz),*a)
            G={(0,0):g_(rr,rr,K['a']),(0,3):g_(rr,Sx,K['b']),(0,4):g_(rr,K['c']),(3,3):g_(Sx,K['d']),(3,4):g_(Sx,K['e']),(4,4):g_(K['f']),(1,1):g_(fr(r**-2,-2*r**-3,6*r**-4)),(2,2):g_(fx(iQ))}; Av={0:mm(rr,K['al']),3:mm(Sx,K['be']),4:K['ga']}
            g=np.zeros((1,5,5)); d1=np.zeros((1,5,5,5)); d2=np.zeros((1,5,5,5,5)); A1=np.zeros((1,5,5)); A2=np.zeros((1,5,5,5)); H=np.sqrt(np.abs([G[(0,0)][0]-G[(0,3)][0]**2/G[(3,3)][0]]+[G[(a,a)][0] for a in (1,2,3,4)]))
            for (i0,j0),t in G.items():
                for (i,j) in {(i0,j0),(j0,i0)}: g[0,i,j]=t[0]; d1[0,i,j,1:3]=t[1:3]; d2[0,i,j,1,1],d2[0,i,j,1,2],d2[0,i,j,2,2]=t[3:]; d2[0,i,j,2,1]=t[4]
            for b,t in Av.items(): A1[0,b,1:3]=t[1:3]; A2[0,b,1,1],A2[0,b,1,2],A2[0,b,2,2]=t[3:]; A2[0,b,2,1]=t[4]
            HH=np.outer(H,H); g/=HH; d1/=HH[:,:,None]*H; d2/=HH[:,:,None,None]*HH; A1/=HH; A2/=H[:,None,None]*HH; val=lambda t: max(np.abs(np.linalg.solve(g[0],t[0][0])).max(),np.abs(t[1]).max())/o.l
            try:
                if o.sg is None: o.sg=min((-1,1),key=lambda s: val(residual(g,d1,d2,A1,A2,-o.l,s*o.lam)))                    # orientation: fixed at the first point, then kept
                tot.append(val(residual(g,d1,d2,A1,A2,-o.l,o.sg*o.lam)))
            except np.linalg.LinAlgError: tot.append(np.inf)
        return np.array(tot)
THS=(0.011,0.21,0.43,0.67,0.88,1.07,1.21,1.33,1.43,1.51,1.55)
def report(a,step=32):
    t0=time.time(); fn,Mm,Lc,R=spec(a); o=Sol(fn,Mm,Lc,R); th=(np.arange(600)+0.5)/600*np.pi/2; x,S=o.x(th); xi=np.sin(th); q=legv(xi,o.qf); pole=np.array([1.0])
    print('%s: lambda=%g, |Lambda|Gamma(0)=%.7f, N=%d (degrees<%d), M=%d, %s; chi0=%.3f, exponent per degree %.4f'%(o.name,o.lam,o.l,o.N,o.Np,o.M,'summation in w with R=%g'%R if R else 'Pade summation',o.chi0(),np.pi/2/o.chi0()))
    ri=o.boundary(th); E=o.on(th,ri); f,d,dt,f0,D,A=o.causal(E,S); i=int(f.argmin()); yi=np.gradient(np.log(ri),th)/(cheb.chebval(xi,o.c1)*np.cos(th)/np.sqrt(S))*np.sqrt(q); ads=E['z_y']**2*(1+yi**2)*4/o.l; rm=ri.min()
    print(' boundary: r_inf between %.4f and %.4f | 4|dz|^2/l between %.4f and %.4f | s: min %.4f at x=%.4f, equator %.4f, pole %.3f | z^2 G: min G_11/S %.3e, min det(phi1,phi2)/S %.3e, f between %.6f and %.5f, min D/r %.2e, max of the (t,t) entry/r^2 %.2e  [%.0fs]'%(rm,ri.max(),ads.min(),ads.max(),f.min(),x[i],f[0],f[-1],d.min(),dt.min(),f0.min(),f0.max(),D.min(),A.max(),time.time()-t0),flush=True); k0=o.fields(1e-9,pole)[0]['d'][0]                      # surface gravity of d_1 on the axis: e^{-2nu} q d=q (z^2 G_11/S)
    for s in (0.05,0.1,0.2,0.4,0.6,0.8,0.9,0.95,0.98):
        r=s*rm; E,sp,se=o.fields(r,xi); f,d,dt,f0,D,A=o.causal(E,S); e1,_,_=o.fields(r,pole); R=max(o.res5(r,THS)); print(' r=%.2f r_inf (%.3f): residual of the 5D equations/|Lambda| %.0e | s: min %.4f; min D/r %.1e, max of the (t,t) entry/r^2 %.1e | axis: relative change of the surface gravity %.0e | coefficients (errors): %s  [%.0fs]'%(s,r,R,f.min(),D.min(),A.max(),abs(e1['d'][0]/k0-1),' '.join('%d:%.0e(%.0e)'%(L,sp[L:L+step].max(),se[L:L+step].max()) for L in range(0,o.Np,step)),time.time()-t0),flush=True)
def outside(a):
    t0=time.time(); fn,Mm,Lc,R=spec(a); o=Sol(fn,Mm,Lc,R); th=np.sort(np.concatenate([(np.arange(1500)+0.5)/1500*np.pi/2,np.pi/2-np.logspace(-4,-2,40)])); x,S=o.x(th); xi=np.sin(th); ri=o.boundary(th,n=30); s=np.concatenate([np.linspace(0.002,0.98,150),1-np.logspace(np.log10(0.02),np.log10(0.0005),40)[1:]])
    lo=np.log(1e-3); hi=np.log(ri.max()*1.0005); n=160; c=np.cos((np.arange(n)+0.5)*np.pi/n); T={k:cheb.chebfit(c,np.array([legv(xi,o.full(k,np.exp(lo+(q+1)/2*(hi-lo)))) for q in c]),n-1) for k in SF}; tail=max(np.abs(T[k][-4:]).max()/np.abs(T[k]).max() for k in SF); m={}
    for q in s:
        y=2*(np.log(q*ri)-lo)/(hi-lo)-1; V=np.array(cheb.chebvander(y,n-1)); E={k:np.einsum('ij,ji->i',V,T[k]) for k in SF}; f,d,dt,f0,D,A=o.causal(E,S); D2=(E['c']-S*E['b']*E['e']/E['d'])**2-A*f0
        for nm,v in (('min z/z(0)',E['z']/o.z0(xi)),('min D^2/r^2',D2),('min -(t,t) entry/r^2',-A),('min G_11/S',d),('min det(phi1,phi2)/S',dt),('min s',f)):
            j=int(v.argmin())
            if nm not in m or v[j]<m[nm][0]: m[nm]=(v[j],x[j],q)
    print('%s: %d latitudes x %d values of r/r_inf(x) between %.3f and %.4f (interpolation in ln r, relative size of the last coefficients %.0e)'%(o.name,len(th),len(s),s[0],s[-1],tail)); print('   '+' | '.join('%s=%.3e (x=%.3f, r/r_inf=%.4f)'%(k,*v) for k,v in m.items())+'  [%.0fs]'%(time.time()-t0),flush=True)
    t2=np.array(THS); r2=o.boundary(t2,n=30)
    for q in (0.5,0.8,0.9,0.95,0.98,0.99,0.995): e=[float(o.res5(q*r_,[t_])[0]) for r_,t_ in zip(r2,t2)]; j=int(np.argmax(e)); print('   r=%.3f r_inf(x): residual of the 5D equations/|Lambda| %.0e (largest at x=%.3f, r=%.2f; %d of 11 points have r>min r_inf)  [%.0fs]'%(q,e[j],o.x(t2[j:j+1])[0][0],q*r2[j],int((q*r2>ri.min()).sum()),time.time()-t0),flush=True)
def bdata(a):
    fn,Mm,Lc,R=spec(a); o=Sol(fn,Mm,Lc,R); th=np.linspace(0,1.5,9); x,S=o.x(th); ri=o.boundary(th); E=o.on(th,ri); f,d,dt,f0,D,A=o.causal(E,S); print('%s M=%d degrees<%d'%(o.name,o.M,o.Np)); row=lambda n,v: print('  %-7s'%n,' '.join('%10.6f'%z for z in v),flush=True); row('x',x); row('r_inf',ri); row('s',f)
    for k in SF[1:]: row(k,E[k])
def leading(a):
    fn,Mm,Lc,R=spec(a); o=Sol(fn,Mm,Lc,R); th=(np.arange(480)+0.5)/480*np.pi/2; x,S=o.x(th); xi=np.sin(th); ri=o.boundary(th); s=o.causal(o.on(th,ri),S)[0]; E0,_,_=o.fields(1e-9,xi); s0=o.causal(E0,S)[0]; F=(E0['f']-S*E0['e']**2/E0['d'])/E0['z']**2; r1=s/(s0*12*np.sqrt(3)); r2=1-x*x/(8*o.lam**2*F); w=lambda v: ' '.join('%7.3f'%v[i:i+60].mean() for i in range(0,480,60))
    print('%s: lambda=%g, mean of r_inf %.3f'%(o.name,o.lam,ri.mean())); print('   mean of x                ',w(x)); print('   s(r_inf)/(12 sqrt3 s(0)) ',w(r1),'  pointwise between %.3f and %.3f'%(r1.min(),r1.max())); print('   leading order (N4)       ',w(r2),flush=True)
def profile(a,rs):
    fn,Mm,Lc,R=spec(a); o=Sol(fn,Mm,Lc,R); th=np.linspace(0,np.pi/2,17); x,S=o.x(th); xi=np.sin(th); t2=(np.arange(1200)+0.5)/1200*np.pi/2; S2=o.x(t2)[1]; z0=o.fields(1e-9,xi)[0]['z']; print('%s: lambda=%g\n    x      '%(o.name,o.lam),' '.join('%6.3f'%v for v in x))
    for r in rs: E,sp,se=o.fields(r,xi); E2=o.fields(r,np.sin(t2))[0]; s=o.causal(E2,S2)[0]; zz=E2['z']/o.z0(np.sin(t2)); j=int(zz.argmin()); print('   r=%6.2f '%r,' '.join('%6.3f'%v for v in E['z']/z0),' | smallest z/z(0) on 1200 latitudes %.4f at x=%.3f; min s %.3f, largest error %.0e'%(zz[j],o.x(t2[j:j+1])[0][0],s.min(),se.max()),flush=True)
def horizon(fn):
    """t=v+p, phi^i=psi^i+q^i, p'=p2/r^2+p1/r, q^i'=-k^i p2/r: g and F are smooth at r=0 iff k^i, p2, (N2) and the coefficient of 1/r in A_r do not depend on x"""
    d=pickle.load(open(fn,'rb')); P=xpoly(np.array(d['c'])); R=[]
    for i,xi in enumerate(d['Xi']):
        x=P[0](arb(xi)).mid(); S=1-x*x; a,b,c,dd,e,f,al,be,ga,nu=[[arb(d['u'][k][m][i]).mid() for m in (0,1)] for k in FN]; T=lambda m: (S*b[m],c[m]); D=S*dd[0]*f[0]-(S*e[0])**2; k1=(f[0]*T(0)[0]-S*e[0]*T(0)[1])/D; k2=(S*dd[0]*T(0)[1]-S*e[0]*T(0)[0])/D; kk=lambda m: k1*k1*S*dd[m]+2*k1*k2*S*e[m]+k2*k2*f[m]; Gam=-(a[0]-kk(0)); e2=(2*nu[0]).exp(); p2=(e2/Gam).sqrt()
        R.append([float(v.mid()) for v in (k1,k2,p2,(2*nu[1]*e2+p2*p2*(a[1]-2*(k1*T(1)[0]+k2*T(1)[1])+kk(1)))/Gam,al[0]-k1*S*be[0]-k2*ga[0],2*nu[1]*e2/Gam)])
    R=np.array(R); print(os.path.basename(fn)+': '+', '.join('%s=%.9f (variation over x %.0e)'%(n,R[:,j].mean(),np.ptp(R[:,j])) for j,n in enumerate(('k^1','k^2','p2','(N2)','1/r term of A_r')))+'; first term of (N2) alone: between %.3f and %.3f'%(R[:,5].min(),R[:,5].max()),flush=True)
def scan(fn):
    """increase r until (top) the highest degrees that the series can resolve are of order one, (err) the Pade approximants disagree by more than 1e-2, or (z<0) z changes sign; report the last radius before that.
    r_c: r*amplitude^(-1/(kappa L)), median over five groups of high degrees L; kappa=pi/(2 chi0): the growing part of degree L is ~ r^(kappa L)"""
    o=Sol(fn); th=(np.arange(200)+0.5)/200*np.pi/2; x,S=o.x(th); xi=np.sin(th); c0=o.chi0(); kap=np.pi/2/c0; top=min(o.Np,int(0.75*o.M/kap)); bins=[(top*i//10,top*(i+1)//10) for i in (5,6,7,8,9)]; E0,_,_=o.fields(1e-9,xi); s0=float(o.sc); out='%s: lambda=%g l=%.6f chi0=%.2f'%(o.name[:-4],o.lam,o.l,c0)
    for sg in (1,-1):
        last=None; why='range'
        for r in s0*np.exp(np.linspace(np.log(0.3),np.log(60.0),46)):
            E,sp,se=o.fields(sg*r,xi); t=max(sp[a:b].max() for a,b in bins); z=E['z']/E0['z']; why='top' if t>0.3 else 'err' if se.max()>1e-2 else 'z<0' if z.min()<0 else ''
            if why: break
            f,d,dt,f0,D,A=o.causal(E,S); last=(r,t,z.min(),x[z.argmin()],z.max(),f.min(),np.median([r*sp[L]**(-1/(kap*L)) for L in [a+int(sp[a:b].argmax()) for a,b in bins]]),se.max())
        out+=' | %s: '%('+' if sg>0 else '-')+('r=%.3g: top degrees %.0e, r_c %.3g, z/z0 %.3f (x=%.2f) to %.3f, s min %.3f, error %.0e, stop: %s'%(last[0],last[1],last[6],last[2],last[3],last[4],last[5],last[7],why) if last else 'stop at once: '+why)
    print(out,flush=True)
if __name__=='__main__':
    ctx.prec=int(os.environ.get('PREC','480')); a=sys.argv[1:]
    if len(a)<2: sys.exit(__doc__)
    if a[0]=='report': report(a[1],int(a[2]) if len(a)>2 else 32)
    elif a[0]=='outside': [outside(f) for f in a[1:]]
    elif a[0]=='boundary': [bdata(f) for f in a[1:]]
    elif a[0]=='leading': [leading(f) for f in a[1:]]
    elif a[0]=='profile': profile(a[1],[float(v) for v in a[2:]])
    elif a[0]=='horizon': [horizon(f) for f in a[1:]]
    elif a[0]=='scan':
        for f in a[1:]:
            try: scan(f)
            except Exception as e: print(f,'FAILED',repr(e),flush=True)
    else: sys.exit(__doc__)
