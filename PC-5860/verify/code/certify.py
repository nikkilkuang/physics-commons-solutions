"""CERTIFIED arithmetic test (ball arithmetic: Arb via python-flint), solution.md, Lemma 7.2 and Proposition 7.3.
For a resonance (l0,n0) and D digits zt of it, the script proves, with all roundings and truncations enclosed:
 (1) there is z with |z-zt|<=10^-(D-15) and gamma_l0(z)=n0;
 (2) for this z lower bounds for n*dist(n,{gamma_l}) (n!=n0) and n*dist(n,alpha*N), valid for ALL integers 1<=n<=10^X; also for multiples n=k*n0.
Ingredients (units theta=alpha*d; kh_l=(gamma_l+1/2)/alpha; Rh=Rbar/alpha^2; nome nn; c_k=k nn^k/(1-nn^k)):
 A  the kh_l^2 are the eigenvalues of -d^2+(15/4)csc^2+Rh-30 sum c_k cos(2k theta) on (0,pi); hence |kh_l^2-(l+1/2)^2-Rh|<=w:=30 sum|c_k|.
 B  residual theorem: A selfadjoint, |(A-mu)v|<=eps|v| => A has an eigenvalue in [mu-eps,mu+eps].
 C  |kh-Rh/(2kh)-(l+1/2)|<=C/kh^3 for kh=kh_l>=k1 (Lemma 7.2(b)).
 D  all (p,q), Q<=q<2Q, |p-alpha q|<=c/Q are r(p_i,q_i)+s(p_{i-1},q_{i-1}), |s|<=c+2, for the convergents with q_i<=Q<q_{i+1}.
usage: certify.py l0,n0 digitsfile D X [part: root|galerkin|enum|all] [L]"""
import os; os.environ.setdefault("OMP_NUM_THREADS","2"); os.environ.setdefault("OPENBLAS_NUM_THREADS","2")
import sys, time, math, numpy as np
from flint import arb, acb, arb_mat, ctx
if not __debug__: sys.exit('certify.py: do not use python -O, the certificate consists of assert statements')
half=arb(1)/2; KM=40                                                              # KM: number of Fourier coefficients c_k that are summed explicitly
up=lambda x: arb(x).upper()                                                       # upper end point (exact number)
dec=lambda x,n=4: arb(x).str(n,radius=False)
def params(z): lam=3*(1-z)/(3+z); return lam,lam*z/3,z-lam
def constants(z):
    """lambda,q,E,alpha,Rbar,nome"""
    lam,q,E=params(z); K=acb(-q).elliptic_k().real; Ec=acb(-q).elliptic_e().real; al=arb.pi()/(2*E.sqrt()*K)
    R=(4-4*q-3*lam-E/4+arb(15)/4*(1+q-2*Ec/K))/E
    nn=(-arb.pi()*acb(1+q).elliptic_k().real/K).exp() if q<0 else -(-arb.pi()*acb(1/(1+q)).elliptic_k().real/(1+q).sqrt()/K).exp()
    return lam,q,E,al,R,nn
cs=lambda nn,kmax: [k*nn**k/(1-nn**k) for k in range(1,kmax+1)]
def tail(nn,kmax,beta=arb(0)):
    """bound for sum_{k>kmax} |c_k| (2k)^m cosh(2k beta), m=0,1,2: <= sum 4k^3 x^k/(1-|nn|), x=|nn|exp(2 beta); ratio of successive terms <=1/2"""
    x=abs(nn)*(2*beta).exp(); k=kmax+1; assert x*(arb(k+1)/k)**3<half; return up(8*k**3*x**k/(1-abs(nn)))
# ---------- low spectrum: orthonormal Gegenbauer basis (eigenfunctions of -d^2+(15/4)csc^2), exact band matrix, double precision vectors, residuals in ball arithmetic
def low(z,L):
    """enclosures of gamma_2..gamma_L, with proof that the labels are right"""
    ctx.prec=160; lam,q,E,al,R,nn=constants(z); Rh=R/al**2; nb=16; c=cs(nn,nb); tr=30*tail(nn,nb); w=up(30*sum(map(abs,c),arb(0))+tr); N=L+40; M=N+4*nb; B=2*nb
    lb=arb(5)/2; b=[half*((j+1)*(j+2*lb)/((j+lb)*(j+lb+1))).sqrt() for j in range(M)]                                      # <j+1|cos theta|j>
    zero=lambda:{o:[arb(0)]*M for o in range(-B,B+1)}
    def jmul(T,m):                                                                # J*T for a matrix T of bandwidth m<B given by diagonals T[o][j]=T_{j+o,j}
        S=zero()
        for o in range(-m,m+1):
            for j in range(M):
                i=j+o
                if 0<=i<M:
                    x=T[o][j]
                    if i+1<M: S[o+1][j]+=b[i]*x
                    if i>=1: S[o-1][j]+=b[i-1]*x
        return S
    T0=zero(); T0[0]=[arb(1)]*M; T1=jmul(T0,0); W=zero()                          # Chebyshev polynomials T_k(J)=cos(k theta)
    for k in range(2,B+1):
        T2=jmul(T1,k-1); T2={o:[2*x-y for x,y in zip(T2[o],T0[o])] for o in T2}; T0,T1=T1,T2
        if k%2==0: W={o:[x-30*c[k//2-1]*y for x,y in zip(W[o],T2[o])] for o in W}
    A=arb_mat(N+B,N)                                                              # rows 0..N+B-1 of the first N columns: all non-zero entries, not affected by the truncation at M
    for j in range(N):
        for o in range(-B,B+1):
            if j+o>=0: A[j+o,j]=W[o][j]+((j+lb)**2+Rh if o==0 else 0)
    An=np.array([[float(A[i,j]) for j in range(N)] for i in range(N)]); ev,V=np.linalg.eigh((An+An.T)/2); V=V[:,:L-1]; ev=ev[:L-1]
    AV=A*arb_mat(N,L-1,[arb(float(x)) for x in V.ravel()]); kh2=[]
    for i in range(L-1):
        s=arb(0); nv=arb(0); mu=arb(float(ev[i]))
        for r in range(N+B):
            v=arb(float(V[r,i])) if r<N else arb(0); s+=(AV[r,i]-mu*v)**2; nv+=v*v
        kh2.append(mu+arb(0,1)*up((s/nv).sqrt()+tr))
    assert all(a<b_ for a,b_ in zip(kh2,kh2[1:]))                                 # disjoint enclosures, each contains an eigenvalue ...
    for l in range(int(float(w))+2,L+1): assert abs(kh2[l-2]-(l+half)**2-Rh)<w+half and 2*l>2*w+1    # ... and for large l the label is l, by A (the values (l'+1/2)^2, l'!=l, differ by at least 2l from (l+1/2)^2); hence all labels are right
    return [al*x.sqrt()-half for x in kh2],al,R,Rh,w,nn
# ---------- (1) the resonance: Frobenius polynomial y=sum a_k u^(k+1), u=1-x, with exact coefficients, at exact z1 and exact n1; residual of the ODE in ball arithmetic
def odecoef(z,n):
    """p0*(H_z-E n(n+1))y=sum_j a_{j-1} sum_i (c0_i-j(c1_i+(j-1)c2_i)) u^(j+i);  p0=u g(u)"""
    lam,q,E=params(z); mu=E*n*(n+1); g=[2*(1+q),-(1+5*q),4*q,-q]
    def mul(a,b):
        r=[arb(0)]*(len(a)+len(b)-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b): r[i+j]+=u*v
        return r
    dp=[g[0],2*g[1],3*g[2],4*g[3]]; K=4*(1+q)**2; c0=[arb(0)]+mul(g,[4-2*q-2*lam-mu,-4*q,2*q]); c0[0]+=K; c0[1]-=2*K; c0[2]+=K
    c2=mul(g,g); c1=mul(g,dp); L=max(map(len,(c0,c1,c2))); pad=lambda a:a+[arb(0)]*(L-len(a)); return pad(c0),pad(c1),pad(c2),L,q,lam,mu
def frob(z,n,T):
    c0,c1,c2,L,*_=odecoef(z,n); a=[arb(1)]
    for k in range(1,T):
        s=arb(0)
        for i in range(1,min(L,k+1)): m=k-i+1; s+=a[k-i]*(c0[i]-m*(c1[i]+(m-1)*c2[i]))
        m=k+1; a.append((-s/(c0[0]-m*(c1[0]+(m-1)*c2[0]))).mid())
    return a
bc=lambda a,par: sum(a,arb(0)) if par else -sum(((k+1)*x for k,x in enumerate(a)),arb(0))                                   # y (odd case) or y_x (even case) at x=0
def residual(a,z,n,par):
    """eps such that H_z has an eigenvalue within eps of E n(n+1).  Test function: y minus bc*psi, psi=(1-x)^2 resp. x(1-x)^2, continued to [-1,1] by parity"""
    c0,c1,c2,L,q,lam,mu=odecoef(z,n); T=len(a); tot=arb(0)
    for m in range(2,T+L):                                                        # the coefficient of u^1 vanishes identically: c0_0=c1_0=4(1+q)^2
        r=arb(0)
        for i in range(max(0,m-T),min(L,m)): j=m-i; r+=a[j-1]*(c0[i]-j*(c1[i]+(j-1)*c2[i]))
        tot+=up(abs(r))                                                           # |(H-mu)y|<=tot/(1-|q|) on [0,1], since g(u)>=1-|q|
    aq=up(abs(q)); d=up(abs(bc(a,par))); nrm=arb(3).sqrt()*abs(sum((x/(k+3) for k,x in enumerate(a)),arb(0)))              # |y|_{L2(0,1)}>=sqrt3|int y u du|
    Cpsi=20*(1+aq)+2*abs(lam)+abs(mu)+4*(1+aq)**2/(1-aq); assert nrm>d; return up((tot/(1-aq)+d*Cpsi)/(nrm-d))
def root(l0,n0,zt,D,G,verbose=True):
    """G: enclosures from low() for z=zt+-10^-40, used for the label"""
    ctx.prec=int(3.33*D)+80; par=l0%2; dz=arb(10)**(-(D-15)); sg=[]; q=float(params(zt)[1]); R=min(2.0,(1+1/q)**.5 if q>0 else (-1/q)**.5-1); T=int(ctx.prec*math.log(2)/math.log(R))+60
    h=arb(10)**(-(D//2)); slope=(bc(frob(zt,arb(n0)+h,T),par)-bc(frob(zt,arb(n0),T),par))/h
    for z1 in ((zt-dz).mid(),(zt+dz).mid()):
        n1=(n0-bc(frob(z1,arb(n0),T),par)/slope).mid(); eps=residual(frob(z1,n1,T),z1,n1,par); E=params(z1)[2]; gap=E*(n1*(n1+1)-n0*(n0+1))
        g1=((n1+half)**2+arb(0,1)*eps/E).sqrt()-half                              # some gamma_l(z1) lies in g1
        assert abs(gap)>eps and [i+2 for i,g in enumerate(G) if g.overlaps(g1)]==[l0]; sg.append(1 if gap>0 else -1)
        if verbose: print('   z=zt%s10^-%d: residual %s, gamma_%d-n0 = %s'%('-' if z1<zt else '+',D-15,dec(eps,3),l0,dec(n1-n0,5)),flush=True)
    assert sg[0]*sg[1]<0
def root_galerkin(l0,n0,zt,D,G,verbose=True):
    """the same statement by the residual theorem in the Gegenbauer basis (any z in (z_*,3), moderate D); in one parity class T_2=cos(2 theta) is tridiagonal"""
    ctx.prec=int(3.33*D)+80; dz=arb(10)**(-(D-15)); sg=[]; par=l0%2; i0=(l0-2)//2; lb=arb(5)/2; v=None
    nb=20; x0=abs(float(constants(zt)[5]))
    while math.log10(8*(nb+1)**3)+(nb+1)*math.log10(x0)>-(D+5): nb+=1
    nv=nb+i0+12; bq=lambda j: arb((j+1)*(j+2*lb)/((j+lb)*(j+lb+1)))/4 if j>=0 else arb(0)                                 # b_j^2
    n=nv+nb+1; dg=[2*(bq(2*i+par-1)+bq(2*i+par))-1 for i in range(n)]; of=[2*(bq(2*i+par)*bq(2*i+par+1)).sqrt() for i in range(n)]
    def T2(t): m=len(t); return [(dg[i]*t[i] if i<m else 0)+(of[i-1]*t[i-1] if i>=1 else 0)+(of[i]*t[i+1] if i+1<m else 0) for i in range(m+1)]
    for z1 in ((zt-dz).mid(),(zt+dz).mid()):
        lam,q,E,al,R,nn=constants(z1); Rh=R/al**2; c=cs(nn,nb); tr=30*tail(nn,nb); dia=[(2*i+par+lb)**2+Rh for i in range(n)]
        def W(v):
            t0=v; t1=T2(v); r=[-30*c[0]*x for x in t1]
            for k in range(1,nb):
                y=T2(t1); t0,t1=t1,[2*y[i]-(t0[i] if i<len(t0) else 0) for i in range(len(y))]; r=[-30*c[k]*t1[i]+(r[i] if i<len(r) else 0) for i in range(len(t1))]
            return r
        v=v or [arb(1) if i==i0 else arb(0) for i in range(nv)]
        while True:                                                               # fixed-point iteration for an approximate eigenvector, v[i0]=1
            w=W(v); mu=(dia[i0]+w[i0]).mid(); u=[arb(1) if i==i0 else (w[i]/(mu-dia[i])).mid() for i in range(nv)]; ch=max(float(abs(x-y)) for x,y in zip(u,v)); v=u
            if ch<10.0**-min(D+3,300): break
        w=W(v); eps=up((sum(((((dia[i]-mu)*v[i] if i<nv else 0)+w[i])**2 for i in range(len(w))),arb(0))/sum((x*x for x in v),arb(0))).sqrt()+tr)
        kh2=mu+arb(0,1)*eps; g1=al*kh2.sqrt()-half; df=kh2-((n0+half)/al)**2      # sign of gamma_l0(z1)-n0
        assert not df.overlaps(arb(0)) and [i+2 for i,g in enumerate(G) if g.overlaps(g1)]==[l0]; sg.append(1 if df>0 else -1)
        if verbose: print('   (Galerkin) z=zt%s10^-%d: residual %s, gamma_%d-n0 = %s'%('-' if z1<zt else '+',D-15,dec(eps,3),l0,dec((g1-n0).mid(),5)),flush=True)
    assert sg[0]*sg[1]<0
# ---------- explicit constant in C
def wkb(al,R,nn,k1):
    best=None; Rh=abs(R/al**2)
    for i in range(3,19):
        be=arb(i)/10
        if not abs(nn)*(2*be).exp()<arb(4)/10: continue
        c=cs(nn,KM); t=tail(nn,KM,be); sh=be.sinh(); co=be.cosh()/sh; F=[30*sum((abs(x)*(2*(k+1))**m*(2*(k+1)*be).cosh() for k,x in enumerate(c)),arb(0))+30*t for m in (0,1,2)]
        q0=Rh+arb(15)/4/sh**2+F[0]; q1=arb(15)/2*co/sh**2+F[1]; q2=arb(15)/4*(6/sh**4+4/sh**2)+F[2]                      # sup of |Q|,|Q'|,|Q''| on the line Im theta=beta
        ze=1-q0/(2*k1**2)
        if not ze>half: continue
        a=(q0**2/4+3*q1**2/(16*k1**2*ze**2)+q2/(4*ze))*(arb.pi()*q0/k1).exp()/(k1**3*ze); x=up(k1**3*((a*arb.pi()).exp()-1)/2); best=x if best is None or x<best else best
    return best
# ---------- (2) enumeration of all lattice points close to the line p=alpha q
def convergents(al,Qmax):
    P=[(1,0)]; x=al; h0,k0,h1,k1=0,1,1,0
    while True:
        t=x.floor().unique_fmpz(); assert t is not None; t=int(t); h0,h1,k0,k1=h1,t*h1+h0,k1,t*k1+k0; P.append((h1,k1))
        if k1>Qmax: return P
        x=1/(x-t)
def keep(d,key,v,n): 
    if key not in d or v<d[key][0]: d[key]=(v,n)
def enum(zt,n0,D,X,N1,C,k1,best):
    ctx.prec=int(3.33*D)+80; lam,q,E,al,R,nn=constants(zt+arb(0,1)*arb(10)**(-(D-15))); lead=float(al); top=10**X; cc=float(abs(2*R))+1; c=max(cc,1.0)/lead*1.02; S=int(c)+3
    Q=1; Qmax=2*top*10**6//int(lead*10**6)+2; P=convergents(al,2*Qmax); e=[p-al*arb(k) for p,k in P]; i=1; cnt=0; Rh=abs(R/al**2)
    while Q<=Qmax:
        while P[i+1][1]<=Q: i+=1
        (pi,qi),(pj,qj)=P[i],P[i-1]; ei,ej=e[i],e[i-1]; cQ=arb(c)/arb(Q)
        for s in range(-S,S+1):
            m=-s*ej/ei; rad=cQ/abs(ei)                                            # |r e_i+s e_{i-1}|<=c/Q and Q<=r q_i+s q_{i-1}<2Q
            lo=max(int((m-rad).floor().lower().floor().unique_fmpz()),-(-(Q-s*qj)//qi)); hi=min(int((m+rad).ceil().upper().ceil().unique_fmpz()),(2*Q-1-s*qj)//qi)
            for r in range(lo,hi+1):
                p=r*pi+s*pj; k=r*qi+s*qj
                if p<1: continue
                cnt+=1; d=r*ei+s*ej                                               # d=p-alpha k
                if p<=top:                                                        # n=p, m=k
                    v=(abs(d)*p).lower(); keep(best,'am',v,p)
                    if p%n0==0: keep(best,'am_n0',v/n0,p//n0)
                n=(p-1)//2
                if p%2 and k%2 and N1<n<=top:                                     # p=2n+1, k=2l+1
                    km=arb(p-1)/(2*al); assert km>k1
                    v=((abs(d*p-2*R)-2*al*p*C/km**3)*n/(2*p)/(1+Rh/(2*km**2))).lower(); keep(best,'ga',v,n)
                    if n%n0==0: keep(best,'ga_n0',v/n0,n//n0)
        Q*=2
    return cnt
def certify(l0,n0,zt,D,X,L=400,part='all',verbose=True,method=root):
    """returns dict key -> (certified lower bound, where): 'ga': n dist(n,{gamma_l}), 'am': n dist(n,alpha N), '_n0': k|k n0-...|, k>=2 resp. k>=1"""
    say=(lambda *a: print(*a,flush=True)) if verbose else (lambda *a: None); ctx.prec=160; z=zt+arb(0,1)*arb(10)**(-40); G,al,R,Rh,w,nn=low(z,L); assert G[l0-2].overlaps(arb(n0))
    if part in ('root','all'): method(l0,n0,zt,D,G,verbose); say('(1) proved: gamma_%d(z)=%d for some z with |z-zt|<=10^-%d'%(l0,n0,D-15))
    if part=='root': return None
    ctx.prec=160; N1=int(float(G[-1]))-1; k1=(arb(N1)+half)/al; C=wkb(al,R,nn,k1); best={}
    assert al*((L+arb(3)/2)**2+Rh-w).sqrt()-half>N1+1 and (abs(Rh)+w)/k1+C/k1**3<half            # gamma_l>N1+1 for l>L ; the integer in Lemma 7.2(b) is l
    say('   gamma_2..gamma_%d enclosed, largest radius %.1e; w=%s; N1=%d; C=%s for kh>=%s'%(L,max(float(g.rad()) for g in G),dec(w),N1,dec(C),dec(k1)))
    for n in range(1,N1+1):
        if n!=n0:
            v=min((abs(n-g)*n).lower() for g in G); keep(best,'ga',v,n)
            if n%n0==0: keep(best,'ga_n0',v/n0,n//n0)
    say('   n<=N1: n*dist(n,{gamma_l})>=%s (n=%d); k*dist(k n0,{gamma_l})>=%s (k=%d)'%(dec(best['ga'][0]),best['ga'][1],dec(best['ga_n0'][0]),best['ga_n0'][1]))
    cnt=enum(zt,n0,D,X,N1,arb(C),k1,best); assert all(float(v[0])*(n0 if k.endswith('_n0') else 1)<.2 for k,v in best.items())   # pairs that are not enumerated have n*dist>=0.25, i.e. k*dist(k n0,.)>=0.25/n0
    say('   %d lattice points enumerated'%cnt); return best
def rd(x):                                                                        # float, rounded down to 4 significant digits
    x=float(x); k=3-math.floor(math.log10(x)); return math.floor(x*10**k*(1-1e-12))/10**k
if __name__=='__main__':
    l0,n0=map(int,sys.argv[1].split(',')); D,X=int(sys.argv[3]),int(sys.argv[4]); part=sys.argv[5] if len(sys.argv)>5 else 'all'; L=int(sys.argv[6]) if len(sys.argv)>6 else 400
    ctx.prec=int(3.33*D)+80; zt=arb(open(sys.argv[2]).read().strip()[:D+2]).mid(); t0=time.time(); print('resonance (l0,n0)=(%d,%d), %d digits'%(l0,n0,D))
    b=certify(l0,n0,zt,D,X,L,'root' if part=='galerkin' else part,method=root_galerkin if part=='galerkin' else root)
    if b:
        f=lambda k:(rd(b[k][0]),len(str(b[k][1]))-1); print('(2) proved for this z: for all integers 1<=n<=10^%d'%X)
        print('    n*dist(n,{gamma_l:l>=2}) >= %.3e  (n!=%d; attained near n~10^%d)'%(f('ga')[0],n0,f('ga')[1])); print('    n*dist(n,alpha*{1,2,..}) >= %.3e  (attained near n~10^%d)'%f('am'))
        print('    and for all k with k*n0<=10^%d:'%X); print('    k*dist(k*n0,{gamma_l})   >= %.3e  (k>=2; attained near k~10^%d)'%f('ga_n0')); print('    k*dist(k*n0,alpha*{1,2,..}) >= %.3e  (attained near k~10^%d)'%f('am_n0'))
    print('time %.0fs'%(time.time()-t0))
