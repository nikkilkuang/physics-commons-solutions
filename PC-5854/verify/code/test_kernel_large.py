"""(I1) = PC-980 (R3) per level at LARGE angular level and frequency. Supplement of test_kernel_bound.py, which has only levels k <= 8 above the lowest one and |w| <= 4.
Quantity: sup of T^-(i+j) |d_y^i d_y'^j K| / (N w(y) w(y')) over [log(|d|/T), log(T/|w|)]^2, i,j = 0,1, T = 300 N^2, N = 1+l+|w|, d = 2w-m; 6001 points in y.
Printed: this ratio for K, for K_y or K_y' and for K_yy', and for K restricted to the core |k_r| <= 30 N.
  test_kernel_large.py m         N <= 360: |w| <= 60, levels k = 0,1,3,8,20,50,100,150 above the lowest one and the three levels next to the top of the potential barrier
                                 (lambda = min k_r^2, trapping; exists for w d > 0)
  test_kernel_large.py m N0 [s]  N ~ N0 (used: 1000 and 11500; Lemma A9 is for N >= N_*, with N_* >= 10^4 not given explicitly): levels l ~ N0 near the thresholds, levels next to the top of the barrier,
                                 and small lambda/N^2 (Case II of Lemma A9); s = 1, -1 or both
Method. Between the arms: own Runge-Kutta integrator (numba) with a logarithmic scale (barriers of height exp(+-10^5) occur). On the arms: for N <= 360 the end series, for
large N the WKB series of order 6; beyond the other end point the two end solutions with connection coefficients, so that the 300 N^2 oscillations of an arm need no steps.
Checks: the Wronskian of u_L, u_R is constant over the whole interval ('drift'), and the Wronskian of the two end solutions is 2 i kappa ('ends'; for WKB: size of the last term)."""
import sys,time,numpy as np
from itertools import chain
from numba import njit
from scipy.linalg import eigvals_banded
from scipy.integrate import cumulative_simpson
from radial import angular_matrix,coeffs
@njit(cache=False)
def _f(Y,u,sig,kap,kp,w,lam):
    q=np.exp(Y); k=kp*q+2*w+kap/q
    return -(k*k+2j*sig*(kp*q-kap/q)-lam)*u
@njit(cache=False)
def _integ(Y0,u,v,Yt,sig,kap,kp,w,lam,tol):
    """u' = v, v' = f u from Y0 to the increasing points Yt (Dormand-Prince 5(4)); at every point |u|+|v| = 1 and the scale is in S."""
    n=len(Yt); U=np.empty(n,np.complex128); V=np.empty(n,np.complex128); S=np.empty(n); Y=Y0; h=1e-6; sc=0.0
    a=(sig,kap,kp,w,lam)
    for i in range(n):
        while Y<Yt[i]:
            hh=h; last=False
            if Y+hh>=Yt[i]: hh=Yt[i]-Y; last=True
            a1=v; b1=_f(Y,u,*a)
            a2=v+hh*b1/5; b2=_f(Y+hh/5,u+hh*a1/5,*a)
            a3=v+hh*(3*b1/40+9*b2/40); b3=_f(Y+.3*hh,u+hh*(3*a1/40+9*a2/40),*a)
            a4=v+hh*(44*b1/45-56*b2/15+32*b3/9); b4=_f(Y+.8*hh,u+hh*(44*a1/45-56*a2/15+32*a3/9),*a)
            a5=v+hh*(19372*b1/6561-25360*b2/2187+64448*b3/6561-212*b4/729); b5=_f(Y+8*hh/9,u+hh*(19372*a1/6561-25360*a2/2187+64448*a3/6561-212*a4/729),*a)
            a6=v+hh*(9017*b1/3168-355*b2/33+46732*b3/5247+49*b4/176-5103*b5/18656); b6=_f(Y+hh,u+hh*(9017*a1/3168-355*a2/33+46732*a3/5247+49*a4/176-5103*a5/18656),*a)
            un=u+hh*(35*a1/384+500*a3/1113+125*a4/192-2187*a5/6784+11*a6/84); vn=v+hh*(35*b1/384+500*b3/1113+125*b4/192-2187*b5/6784+11*b6/84)
            a7=vn; b7=_f(Y+hh,un,*a)
            e1=hh*(71*a1/57600-71*a3/16695+71*a4/1920-17253*a5/339200+22*a6/525-a7/40); e2=hh*(71*b1/57600-71*b3/16695+71*b4/1920-17253*b5/339200+22*b6/525-b7/40)
            r=np.sqrt(abs(_f(Y,1.0+0j,*a))+1.0); er=(abs(e1)*r+abs(e2))/(tol*(abs(un)*r+abs(vn)))
            if er<=1.0:
                Y=Yt[i] if last else Y+hh
                u=un; v=vn; g=abs(u)+abs(v)
                if g>1e60 or g<1e-60: u/=g; v/=g; sc+=np.log(g)
            if not (last and er<=1.0): h=hh*min(4.0,max(.2,.9*(er+1e-12)**(-.2)))
            if not (h>1e-13): return U,V,S,False
        g=abs(u)+abs(v); u/=g; v/=g; sc+=np.log(g); U[i]=u; V[i]=v; S[i]=sc
    return U,V,S,True
@njit(cache=False)
def _endsol(sig,kap,kp,w,b,c0,c1,c2,z,F):
    """solution z^b e^(i kap/z)(1 + ...) at z -> 0 and its derivative in log z; terms t_n = a_n z^n; they first behave like (F/2)^n/n!, later like
    n!(z/2kap)^n; cut at the smallest later term. Returned errors: that term and 1e-16 times the largest term, both relative to the sum."""
    n=len(z); f=np.empty(n,np.complex128); g=np.empty(n,np.complex128); err=0.0
    for i in range(n):
        q=z[i]; t0=1.0+0j; tm=0j; tmm=0j; p=1.0+0j; dp=0j; best=1e300; top=1.0
        for j in range(400):
            t=((j*j+2*b*j+c0)*q*t0+c1*q*q*tm+c2*q**3*tmm)/(2j*kap*(j+1))
            if j>F and abs(t)>best: break
            p+=t; dp+=(j+1)*t; tmm=tm; tm=t0; t0=t; top=max(top,abs(t))
            if top>1e200: break
            if j>F:
                best=abs(t)
                if best<1e-17: break
        err=max(err,(best+1e-16*top)/max(abs(p),1e-300)); P=np.exp(b*np.log(q)+1j*kap/q); f[i]=P*p; g[i]=P*(dp+(b-1j*kap/q)*p)
    return f,g,err
def endsol(sig,kap,kp,w,lam,z,F):
    b,c0,c1,c2=coeffs(sig,kap,kp,w,lam); return _endsol(sig,kap,kp,w,complex(b),complex(c0),complex(c1),complex(c2),np.atleast_1d(np.asarray(z,float)),F)
def start(A,B,N):
    """largest point (up to a factor .8) at which the series of both end solutions A, B has relative error < 1e-11"""
    z=min(abs(A[1])*10/N**2,.5)
    while True:
        F=min(10.,N/2,N*N/20)
        if max(endsol(*A,z,F)[2],endsol(*B,z,F)[2])<1e-11: return z
        z*=.8; assert z>1e-12*abs(A[1])/N**2
def column(end,s,m,w,lam,ys,N,tol=1e-11):
    """u, u_y (each times exp(-S)), S: ingoing at the horizon (end = 'H') or outgoing at infinity (end = 'I')"""
    d=2*w-m; H=(float(s),d,w,w,lam); I=(-float(s),w,d,w,lam); A,B,dr,Y=(H,I,1,ys) if end=='H' else (I,H,-1,-ys[::-1])
    B2=(-B[0],-B[1],-B[2],-B[3],lam); A2=(-A[0],-A[1],-A[2],-A[3],lam); F=min(10.,N/2,N*N/20); za=start(A,A2,N); zb=start(B,B2,N); z=np.exp(Y); n=len(Y); u=np.empty(n,complex); v=u.copy(); S=np.zeros(n)
    i1=z<=za; i3=1/z<=zb; i2=~(i1|i3); u[i1],v[i1],e1=endsol(*A,z[i1],F) if i1.any() else (0,0,0.)
    f,g,e0=endsol(*A,za,F); c=abs(f[0])+abs(g[0]); Yt=np.append(Y[i2],-np.log(zb)); assert np.log(za)<Yt[0]
    U,V,L,ok=_integ(np.log(za),f[0]/c,g[0]/c,Yt,*map(float,A),tol); assert ok; u[i2]=U[:-1]; v[i2]=V[:-1]; S[i2]=L[:-1]+np.log(c)
    f1,g1,e2=endsol(*B,zb,F); f2,g2,e3=endsol(*B2,zb,F); W=2j*B[1]; dW=abs((f1*g2-g1*f2)[0]/W-1)
    al=(U[-1]*g2+V[-1]*f2)/W; be=-(f1*V[-1]+g1*U[-1])/W                      # derivative in log(1/z) = - derivative in log z
    if i3.any():
        p1,q1,e4=endsol(*B,1/z[i3],F); p2,q2,e5=endsol(*B2,1/z[i3],F); u[i3]=al*p1+be*p2; v[i3]=-(al*q1+be*q2); S[i3]=L[-1]+np.log(c)
    if dr<0: u,v,S=u[::-1],-v[::-1],S[::-1]
    return u,v,S,max(e0,e2,e3),dW
def _mul(f,g,n): return np.array([sum(f[i]*g[j-i] for i in range(j+1)) for j in range(n)])
def _div(f,g,n):
    h=[]
    for j in range(n): h.append((f[j]-sum(h[i]*g[j-i] for i in range(j)))/g[0])
    return np.array(h)
def wkb(E,Y,J=6):
    """u'/u for the pure end solution at the end E: solution of r' + r^2 + Q = 0 by its WKB series r_0 + ... + r_J (Taylor jets), Q = k^2 + 2i sig k' - lam; returned as r - (-ik), and the size of r_J/r_0"""
    sig,kap,kp,w,lam=E; a=kp*np.exp(Y); c=kap*np.exp(-Y); n=J+1; fac=np.cumprod(np.append(1.,np.arange(1.,n)))
    k=np.array([(a+(-1)**j*c)/fac[j]+(2*w if j==0 else 0) for j in range(n)]); kd=np.array([(a-(-1)**j*c)/fac[j] for j in range(n)]); Q=_mul(k,k,n)+2j*sig*kd; Q[0]=Q[0]-lam
    s=[np.sqrt(Q[0]+0j)]
    for j in range(1,n): s.append((Q[j]-sum(s[i]*s[j-i] for i in range(1,j)))/(2*s[0]))
    r=[-1j*np.sign(kap)*np.array(s)]; D=lambda f: f[1:]*np.arange(1,len(f)).reshape(-1,1)
    for j in range(J):
        q=D(r[j]); l=len(q)
        for i in range(1,j+1): q=q+_mul(r[i],r[j+1-i],l)
        r.append(_div(-q,2*r[0],l))
    small=(Q[0]-k[0]**2)/(np.sqrt(Q[0]+0j)+np.sign(kap)*k[0])                 # sqrt(Q) - |k| without cancellation
    return -1j*np.sign(kap)*small+sum(x[0] for x in r[1:]),np.max(abs(r[J][0]/r[0][0]))
def column_wkb(end,s,m,w,lam,ys,N,tol=1e-11):
    """as column(), for large N: arms |kap|/z >= Kc N by WKB of order 6, so that no steps are needed for |k| between ~10 N and 600 N^2"""
    Kc=12. if N<500 else 6.; d=2*w-m; H=(float(s),d,w,w,lam); I=(-float(s),w,d,w,lam); A,B,dr,Y=(H,I,1,ys) if end=='H' else (I,H,-1,-ys[::-1])
    neg=lambda E:(-E[0],-E[1],-E[2],-E[3],E[4]); za=abs(A[1])/(Kc*N); zb=abs(B[1])/(Kc*N); ya,yb=np.log(za),-np.log(zb); n=len(Y)
    u=np.empty(n,complex); v=u.copy(); S=np.zeros(n); i1=Y<=ya; i3=Y>=yb; i2=~(i1|i3); err=[0.]
    ik=lambda E,X:-1j*(E[2]*np.exp(X)+2*E[3]+E[1]*np.exp(-X)); full=lambda E,X: wkb(E,X)[0]+ik(E,X)
    def arm(E,X,x0):                                                         # X increasing, <= x0: u'/u and log(u/u(x0)) of the pure solution
        h=np.linspace(X[0],x0,4*len(X)+1); q,e=wkb(E,h); err.append(e); G=np.append(X,x0)
        c=np.interp(G,h,cumulative_simpson(q.real,x=h,initial=0))+1j*np.interp(G,h,cumulative_simpson(q.imag,x=h,initial=0))
        g=c-1j*(E[2]*np.exp(G)+2*E[3]*G-E[1]*np.exp(-G)); return full(E,X),(g-g[-1])[:-1]
    r0=full(A,np.array([ya]))[0]
    if i1.any(): r,g=arm(A,Y[i1],ya); S[i1]=g.real; u[i1]=np.exp(1j*g.imag); v[i1]=r*u[i1]
    Yt=np.append(Y[i2],yb); U,V,L,ok=_integ(ya,1+0j,complex(r0),Yt,*map(float,A),tol); assert ok; u[i2]=U[:-1]; v[i2]=V[:-1]; S[i2]=L[:-1]
    if i3.any():
        X=-Y[i3][::-1]; rp,gp=arm(B,X,-yb); rm,gm=arm(neg(B),X,-yb); a,b=full(B,np.array([-yb]))[0],full(neg(B),np.array([-yb]))[0]
        du=-V[-1]; al=(du-b*U[-1])/(a-b); be=(a*U[-1]-du)/(a-b); q=al*np.exp(gp)+be*np.exp(gm); u[i3]=q[::-1]; v[i3]=-(al*rp*np.exp(gp)+be*rm*np.exp(gm))[::-1]; S[i3]=L[-1]
    if dr<0: u,v,S=u[::-1],-v[::-1],S[::-1]
    return u,v,S,max(err),0.
def band(m,s,w,n):
    """A(w) on levels l = max(|m|,1)+(0..n-1) as a banded matrix (cos: l+-1, sin^2: l+-2)"""
    l0=max(abs(m),1); l=np.arange(l0,l0+n+2,dtype=float); a=np.append(0,np.sqrt(np.maximum((l[1:]**2-m*m)*(l[1:]**2-s*s),0)/(4*l[1:]**2-1))/l[1:]); g=-m*s/(l*(l+1)); a1=np.append(a[1:],0)
    x2=g*g+a*a+a1*a1; b=np.zeros((3,n)); b[0]=((l+.5)**2+w*w*(1-x2)+2*s*w*g-2*m*w)[:n]; b[1]=(-w*w*a1*(g+np.append(g[1:],0))+2*s*w*a1)[:n]; b[2,:-1]=(-w*w*a1[:-1]*a1[1:])[:n-1]
    return b
@njit(cache=False)
def count(b,t):
    """number of eigenvalues < t (inertia of the LDL^T factorization)"""
    n=b.shape[1]; c=0; d1=1.0; d2=1.0; p1=0.0; p2=0.0; q2=0.0                # p1 = L(i,i-1), p2 = L(i,i-2), q2 = L(i+1,i-1)
    for i in range(n):
        d=b[0,i]-t-p1*p1*d1-p2*p2*d2; c+=d<0
        r1=(b[1,i]-q2*d1*p1)/d; r2=b[2,i]/d; d2=d1; d1=d; p2=q2; p1=r1; q2=r2
    return c
def eig_big(m,s,w,ks,n):
    b=band(m,s,w,n); return {k:float(eigvals_banded(b,lower=True,select='i',select_range=(k,k))[0]) for k in ks}
def eigs(m,s,w,n): return np.linalg.eigvalsh(angular_matrix(m,s,w,n))
def test(m,s,k,w,lam,C2=300.,ny=6001,column=column):
    N=1+max(abs(m),1)+k+abs(w); T=C2*N*N; d=2*w-m; a0,b0=np.log(abs(d)/T),np.log(T/abs(w)); ys=np.linspace(a0,b0,ny)
    uL,dL,SL,e1,w1=column('H',s,m,w,lam,ys,N); uR,dR,SR,e2,w2=column('I',s,m,w,lam,ys,N)
    W=uL*dR-dL*uR; LW=np.log(abs(W))+SL+SR; i=ny//2; drift=np.max(abs(W/W[i]*np.exp(SL+SR-SL[i]-SR[i])-1))
    wt=np.log(1+np.minimum(np.abs(ys),np.minimum(ys-a0,b0-ys))); lg=lambda f,S: np.log(abs(f)+1e-300)+S-wt
    def sup(p,q,c=slice(None)): return np.exp(np.max(np.maximum.accumulate(p[c])+q[c])-LW[i])/N          # sup over y <= y'
    a,b,da,db=lg(uL,SL),lg(uR,SR),lg(dL,SL),lg(dR,SR); kr=np.abs(w*np.exp(ys)+2*w+d*np.exp(-ys)); c=kr<=30*N
    return sup(a,b),max(sup(da,b),sup(a,db))/T,sup(da,db)/T**2,(sup(a,b,c) if c.any() else 0.),drift,max(e1,e2,w1,w2)
def top(w,d): return (2*abs(w)+2*np.sqrt(w*d))**2                            # min k_r^2 for w d > 0
def small(m):
    """N <= 360: series at both ends"""
    for w in sorted({1e-6,-1e-6,1e-2,-1e-2,.3*max(m,1),m/2+1e-6,m/2-1e-6,m/2+1e-2,m/2-1e-2,1.,-1.,4.,-4.,12.,-12.,30.,-30.,60.,-60.},key=lambda w:(abs(w),w)):
        if 2*w==m or (m==0 and w<0): continue                                 # w = m/2 is the excluded threshold; (m,w) -> (-m,-w) is a symmetry
        rows=[]; note=''
        for s in (1,-1):
            ev=eigs(m,s,w,int(300+6*abs(w))); ks={0,1,3,8,20,50,100,150}
            if w*(2*w-m)>0:
                kt=int(np.argmin(abs(ev[:len(ev)-80]-top(w,2*w-m))))
                if kt>0: ks|={kt-1,kt,kt+1}; note='  barrier top at k = %d'%kt
            rows+=[test(m,s,k,w,ev[k])+(1+max(m,1)+k+abs(w),) for k in sorted(ks)]
        yield w,rows,note
def large(m,s,N0):
    """N ~ N0: arms by WKB; levels l ~ N0 near the thresholds, at the top of the barrier, and small lam/N^2 (Case II of Lemma A9)"""
    thr=[1e-6,m/2-1e-6 if m else -1e-6]; thr=thr if N0<5000 else thr[:1] if s>0 else thr[1:]      # long barriers: slow for large N0, so one threshold for each s
    W=[(w,[N0]) for w in thr+[1.3*s]]+[(.21*N0,'top'),(-.21*N0,'top'),(.5*N0*s,[N0//2]),(.9*N0,[0,N0//10])]
    for w,ks in W:
        note=''; n=int(N0*(1.1 if isinstance(ks,list) and abs(w)<2 else 1.6))
        if ks=='top': hi=count(band(m,s,w,n),top(w,2*w-m)); ks=[hi-1,hi]; note='  barrier top between k = %d and %d'%(hi-1,hi)
        ev=eig_big(m,s,w,ks,n); yield w,[test(m,s,k,w,ev[k],column=column_wkb)+(1+max(m,1)+k+abs(w),) for k in ks],note
if __name__=='__main__':
    m=int(sys.argv[1]); t0=time.time(); big=np.zeros(6); cnt=0; Ns=[]
    a=sys.argv; S=(int(a[3]),) if len(a)>3 else (1,-1)
    for w,rows,note in (small(m) if len(a)==2 else chain(*[large(m,s,int(a[2])) for s in S])):
        r=np.array(rows); row=r[:,:6].max(axis=0); cnt+=len(r); Ns+=list(r[:,6]); big=np.maximum(big,row)
        print('m=%d w=%+12.6f N=%.0f..%.0f: sup ratios |K| %.4g  |K_y|/T %.4g  |K_yy\'|/T^2 %.4g  core |K| %.3g  Wronskian drift %.1e, ends %.1e%s'%(m,w,min(r[:,6]),max(r[:,6]),*row,note),flush=True)
    ok=big[4]<.05 and big[5]<1e-9 and max(big[:3])<2000                    # accurate, and the ratios of the size expected from Lemma A8(e) (2 C_2 = 600 times a factor O(1))
    print('m=%d cases %d, N from %.0f to %.0f: WORST |K| %.4g |K_y|/T %.4g |K_yy\'|/T^2 %.4g core %.3g, Wronskian drift %.1e, ends %.1e: %s, %.0f s'%(m,cnt,min(Ns),max(Ns),*big,'accurate, bounded' if ok else 'FAIL',time.time()-t0))
