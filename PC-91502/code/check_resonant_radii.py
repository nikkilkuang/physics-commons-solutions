# Checks for Section 7.6 (Lemma 7.6, Proposition 7.7: resonant radii, axially symmetric far field). Floating point (mpmath, 30 digits); not used in the proof.
# (1) relations between growing and decaying coefficients of the principal-axis fields W_0, W_1, and the energy identity, for balls;
# (2) lines l_l(s) of static order-l fields: transmission conditions; (3) rational functions d_l at zeros of b_n;
# (4) the functions g_j are not identically zero: values at two sample points; (5) list of the lambda of Lemma 7.6 for small S;
# (6) lambda=1: two static fields common to all balls with b_{n-1}(s)=0 (Remark (3) after Proposition 7.7).
# usage: check_resonant_radii.py S LMAX
import mpmath as mp, sys, random
mp.mp.dps=30
import numpy as np
GL=[(mp.mpf(float(x)),mp.mpf(float(w))) for x,w in zip(*np.polynomial.legendre.leggauss(8))]   # only fixes an inner product
def b(n,s,d): return mp.besselj(n,s) if d==2 else mp.sqrt(mp.pi/(2*s))*mp.besselj(n+mp.mpf(1)/2,s)
def db(n,s,d): return n*b(n,s,d)/s-b(n+1,s,d)
def y(n,s,d): return mp.bessely(n,s) if d==2 else mp.sqrt(mp.pi/(2*s))*mp.bessely(n+mp.mpf(1)/2,s)
def dy(n,s,d): return n*y(n,s,d)/s-y(n+1,s,d)
def dfac(m):
    r=mp.mpf(1)
    while m>1: r*=m; m-=2
    return r
def pq(n,r,e,d):   # p_n, p_n', q_n, q_n' of Section 3.1
    if d==3:
        cp=dfac(2*n+1)/e**n; cq=-e**(n+1)/dfac(2*n-1)
        return cp*b(n,e*r,3),cp*e*db(n,e*r,3),cq*y(n,e*r,3),cq*e*dy(n,e*r,3)
    cp=2**n*mp.factorial(n)/e**n; P,dP=cp*b(n,e*r,2),cp*e*db(n,e*r,2)
    if n==0:
        el=mp.log(e/2)+mp.euler
        return P,dP,mp.pi/2*y(0,e*r,2)-el*P,mp.pi/2*e*dy(0,e*r,2)-el*dP
    cq=-mp.pi*e**n/(2**n*mp.factorial(n-1)); return P,dP,cq*y(n,e*r,2),cq*e*dy(n,e*r,2)
def inc(n,e,d):    # i_n: coefficient of p_n Z_n in exp(i e x_1)
    if d==3: return mp.mpc(0,1)**n*e**n/dfac(2*n-1)
    return (1 if n==0 else 2)*mp.mpc(0,1)**n*e**n/(2**n*mp.factorial(n))
def gam(n,e,d):
    if d==3: return e**(2*n+1)/(dfac(2*n-1)*dfac(2*n+1))
    return mp.pi*e**(2*n)/(4**n*mp.factorial(n)*mp.factorial(n-1))
def ball(lam,s,e,d,nmax):   # coefficients P_n(U), Q_n(U) of the total field of B_s
    out=[]
    for n in range(nmax+1):
        P,dP,Q,dQ=pq(n,s,e,d); B,dB=b(n,s,d),db(n,s,d)
        # outside: a p + c*(q + i gam p)  (d=2,n=0: q+(el-i pi/2)p), inside: v b
        if d==2 and n==0: g=mp.log(e/2)+mp.euler-mp.mpc(0,1)*mp.pi/2
        else: g=mp.mpc(0,1)*gam(n,e,d)
        a=inc(n,e,d); M=mp.matrix([[Q+g*P,-B],[dQ+g*dP,-lam*dB]]); rhs=mp.matrix([-a*P,-a*dP]); x=mp.lu_solve(M,rhs)
        out.append((a+g*x[0],x[0]))
    return out
def wZ(n,d): return mp.mpf(1)/(2*n+1) if d==3 else (mp.mpf(1) if n==0 else mp.mpf(1)/2)   # mean square of Z_n
def test1(d,lam,s,e,nmax=7):
    PQ=ball(lam,s,e,d,nmax); R1,R2=mp.mpf(4),mp.mpf(6)
    # principal axes with respect to the L2 inner product on R1<|x|<R2
    def rad(n):
        S=[mp.mpf(0)]*3
        for x,w in GL:
            r=(R1+R2)/2+(R2-R1)/2*x; P,_,Q,_=pq(n,r,e,d); m=w*(R2-R1)/2*r**(d-1)*wZ(n,d)
            S=[S[0]+m*P*P,S[1]+m*P*Q,S[2]+m*Q*Q]
        return S
    G=[rad(n) for n in range(nmax+1)]
    def ip(u,v): return sum(g[0]*a*c+g[1]*(a*f+bb*c)+g[2]*bb*f for g,(a,bb),(c,f) in zip(G,u,v))
    re=[(x.real,z.real) for x,z in PQ]; im=[(x.imag,z.imag) for x,z in PQ]
    al=mp.atan2(2*ip(re,im),ip(re,re)-ip(im,im))/2
    ph=mp.expj(-al); A=[((ph*x).real,(ph*z).real) for x,z in PQ]; Bm=[((ph*x).imag,(ph*z).imag) for x,z in PQ]
    if ip(A,A)<ip(Bm,Bm): al+=mp.pi/2; ph=mp.expj(-al); A=[((ph*x).real,(ph*z).real) for x,z in PQ]; Bm=[((ph*x).imag,(ph*z).imag) for x,z in PQ]
    N0,N1=mp.sqrt(ip(A,A)),mp.sqrt(ip(Bm,Bm)); W0=[(x/N0,z/N0) for x,z in A]; W1=[(x/N1,z/N1) for x,z in Bm]
    err=[abs(ip(W0,W1))]
    for n in range(nmax+1):
        i=ph*inc(n,e,d); (P0,Q0),(P1,Q1)=W0[n],W1[n]
        if d==2 and n==0:
            el=mp.log(e/2)+mp.euler
            err+= [abs(N0*P0-(i.real+el*N0*Q0+mp.pi/2*N1*Q1)),abs(N1*P1-(i.imag+el*N1*Q1-mp.pi/2*N0*Q0))]
        else:
            g=gam(n,e,d); err+=[abs(N0*P0-(i.real-g*N1*Q1)),abs(N1*P1-(i.imag+g*N0*Q0))]
    # energy identity
    lhs=rhs=mp.mpf(0)
    for n in range(nmax+1):
        Qn=PQ[n][1]; w=(2*n+d-2)*wZ(n,d)
        if d==2 and n==0: lhs+=mp.pi/2*abs(Qn)**2; rhs+=-Qn.imag
        else: lhs+=w*gam(n,e,d)*abs(Qn)**2; rhs+=w*(mp.conj(inc(n,e,d))*Qn).imag
    return max(err),abs(lhs-rhs)/abs(lhs),N0,N1,[float(x[0]) for x in W1[:4]]
print('(1) principal axes: max error of the relations (*), relative error of the energy identity, N_0, N_1, P_l(W_1) for l=0..3')
for d in (2,3):
    for lam,s,e in ((0.7,1.9,1e-2),(2.3,3.1,1e-3),(1.0,2.2,1e-4)):
        r=test1(d,mp.mpf(lam),mp.mpf(s),mp.mpf(e)); print(' d',d,'lam',lam,'s',s,'eps',e,':',mp.nstr(r[0],3),mp.nstr(r[1],3),mp.nstr(r[2],6),mp.nstr(r[3],6),['%.3g'%t for t in r[4]])
# near the monopole resonance: b_1(s)=0 (d=2) resp. mu_0(s)=0 (d=3) with the radius tuned to maximal amplitude
print('    tuned resonances (N_1 small, W_1 of order 2):')
def tuned(d,e):
    lam=mp.mpf('0.7')
    if d==2: s0=mp.besseljzero(1,1); lo,hi=s0*(1-mp.mpf('0.3')),s0*(1+mp.mpf('0.3'))
    else: s0=mp.findroot(lambda s:b(0,s,3)+lam*s*db(0,s,3),1.5); lo,hi=s0*(1-mp.mpf('0.1')),s0*(1+mp.mpf('0.1'))
    f=lambda s:-abs(ball(lam,s,e,d,0)[0][1] if d==3 else ball(lam,s,e,d,0)[0][0])
    # golden section after a coarse scan
    gr=[lo+(hi-lo)*i/60 for i in range(61)]; v=[f(x) for x in gr]; i=min(range(61),key=lambda j:v[j]); a,c=gr[max(i-1,0)],gr[min(i+1,60)]
    for _ in range(70):
        u=a+(c-a)*mp.mpf('0.381966'); w=a+(c-a)*mp.mpf('0.618034')
        if f(u)<f(w): c=w
        else: a=u
    s=(a+c)/2; return s,test1(d,lam,s,e)
for d,e in ((2,1e-3),(3,1e-2)):
    s,r=tuned(d,mp.mpf(e)); print(' d',d,'eps',e,'s=',mp.nstr(s,10),mp.nstr(r[0],3),mp.nstr(r[1],3),'N_0',mp.nstr(r[2],6),'N_1',mp.nstr(r[3],6),['%.3g'%t for t in r[4]])
# ---------- (2)-(5): Lemma 7.6
def dn(n,s,d): return s*db(n,s,d)/b(n,s,d)
def line(l,s,lam,d):   # (P,Q) of the order-l static field of B_s
    B,sB=b(l,s,d),s*db(l,s,d); p=d-2
    if d==2 and l==0: return B-lam*sB*mp.log(s),lam*sB
    return (l+p)*B+lam*sB,(l*B-lam*sB)*s**(2*l+p)
random.seed(5); e2=mp.mpf(0)
for d in (2,3):
    for l in range(0,5):
        s,lam=mp.mpf(random.uniform(0.5,9)),mp.mpf(random.uniform(0.1,4)); P,Q=line(l,s,lam,d); p=d-2
        if d==2 and l==0: u,du=P+Q*mp.log(s),Q
        else: u,du=P*s**l+Q*s**(-l-p),l*P*s**l-(l+p)*Q*s**(-l-p)
        e2=max(e2,abs(u*lam*s*db(l,s,d)-du*b(l,s,d))/(abs(u*lam*s*db(l,s,d))+abs(du*b(l,s,d))))
print('(2) transmission conditions for the lines, max relative error',mp.nstr(e2,3))
def zeros(n,d,m): 
    nu=n+(mp.mpf(1)/2 if d==3 else 0); return [mp.besseljzero(nu,i) for i in range(1,m+1)]
def r_rat(n,l,x,d):   # d_l at a zero of b_n as a rational function of x=zeta^2
    if l<n:
        r=mp.mpf(n-1)
        for i in range(n-2,l-1,-1): r=i-x/(r+i+d-1)
        return r
    r=-mp.mpf(n+d-1)
    for i in range(n+1,l): r=x/(i-r)-(i+d-1)
    return r
e3=mp.mpf(0); Zt={}
for d in (2,3):
    for n in range(0,7):
        Zt[d,n]=zeros(n,d,6)
        for l in range(0,9):
            if l==n: continue
            for z in Zt[d,n][:4]:
                u,v=dn(l,z,d),r_rat(n,l,z*z,d); e3=max(e3,abs(u-v)/(1+abs(u)))
print('(3) d_l(zeta)=rational function of zeta^2 at zeros of b_n (n<=6, l<=8), max relative error',mp.nstr(e3,3))
def PQs(n,l,s,d):    # P(s),Q(s): lambda eliminated by c_n b_n+lam s b_n'=0
    c=n+d-2; Bn,dBn,B,dB=b(n,s,d),db(n,s,d),b(l,s,d),db(l,s,d)
    if d==2 and l==0: return B*dBn+c*Bn*dB*mp.log(s),-c*Bn*dB
    p=d-2; return (l+p)*B*dBn-c*dB*Bn,(l*B*dBn+c*dB*Bn)*s**(2*l+p)
def sigma(n,j,s,d,Z):  # j-th later point with the same value of d_n; Z = zeros of b_n
    t=dn(n,s,d); m=sum(1 for z in Z if z<s); a,c=Z[m+j-1]+mp.mpf(10)**-12,Z[m+j]-mp.mpf(10)**-12
    for _ in range(80):
        x=(a+c)/2
        if dn(n,x,d)>t: a=x
        else: c=x
    return (a+c)/2
mn=[]
for d in (2,3):
    for n in range(0 if d==3 else 1,5):
        Z=Zt[d,n]
        for l in range(0,7):
            if l==n: continue
            for j in (1,2):
                best=mp.mpf(0)
                for s in (Z[0]-mp.mpf('0.2'),Z[1]-mp.mpf('0.35')):
                    x=sigma(n,j,s,d,Z); P,Q=PQs(n,l,s,d); P2,Q2=PQs(n,l,x,d)
                    if d==2 and l==0: u,v=P/Q,P2/Q2
                    else: u,v=Q/P,Q2/P2
                    best=max(best,abs(u-v)/(abs(u)+abs(v)))
                mn.append((float(best),d,n,l,j))
mn.sort(); print('(4) relative difference of the order-l response at s and sigma_j(s), larger of two sample points; smallest values',[('%.3g'%a,)+tuple(t) for a,*t in mn[:5]])
# (5) lambda of Lemma 7.6 with both radii <= S (double precision): zeros of the normalized determinant w of the two lines along the resonance curves.
#     Sign changes, and local minima of |w| that are zeros of even order (w<1e-10 after refinement). A list for illustration, not a proof of completeness.
from scipy.special import jv,jvp,spherical_jn
from scipy.optimize import brentq,minimize_scalar
S=float(sys.argv[1]) if len(sys.argv)>1 else 8.0; LM=int(sys.argv[2]) if len(sys.argv)>2 else 8
bb=lambda n,s,d: jv(n,s) if d==2 else spherical_jn(n,s)
dd=lambda n,s,d: jvp(n,s) if d==2 else spherical_jn(n,s,True)
def lin(l,s,lam,d):
    B,sB=bb(l,s,d),s*dd(l,s,d); p=d-2
    if d==2 and l==0: return B-lam*sB*np.log(s),lam*sB
    return (l+p)*B+lam*sB,(l*B-lam*sB)*s**(2*l+p)
def zer(f,S): 
    x=np.linspace(1e-3,S+8,4000); v=f(x); return [brentq(f,x[i],x[i+1],xtol=1e-13) for i in range(len(x)-1) if v[i]*v[i+1]<0]
def wrel(l,r,r2,lam,d):
    a,c=lin(l,r,lam,d),lin(l,r2,lam,d); R=r2**(2*l+d-2); return (a[0]*c[1]-c[0]*a[1])/R/(np.hypot(a[0],a[1]/R)*np.hypot(c[0],c[1]/R))
for d in (2,3):
    found=[]
    if d==2:                                        # n=0: r,r' are zeros of b_1 (for every lambda); quadratic equation for lambda
        Z=[z for z in zer(lambda s:bb(1,s,2),S) if z<=S]
        for i in range(len(Z)):
            for j in range(i+1,len(Z)):
                for l in range(1,LM+1):
                    (B,G),(B2,G2)=[(bb(l,s,2),s*dd(l,s,2)) for s in (Z[i],Z[j])]; m,q=Z[j]**(2*l)-Z[i]**(2*l),Z[j]**(2*l)+Z[i]**(2*l)
                    for x in np.roots([-G*G2*m,l*(G*B2-B*G2)*q,l*l*B*B2*m]):
                        if abs(x.imag)<1e-12 and x.real>1e-9: found.append((0,l,i+1,j+1,round(float(x.real),3)))
    for n in range(0 if d==3 else 1,int(S)+2):
        Z=zer(lambda s:bb(n,s,d),S); Zp=([0.0] if n==0 else [])+zer(lambda s:dd(n,s,d),S); c=n+d-2
        rho=lambda m,lam: brentq(lambda s:c*bb(n,s,d)+lam*s*dd(n,s,d),max(Zp[m],1e-9),Z[m],xtol=1e-14)
        lams=np.tan(np.pi/2*np.linspace(0.002,0.998,1500)); B=[m for m in range(len(Z)) if Zp[m]<=S]; rad={m:np.array([rho(m,x) for x in lams]) for m in B}
        for m in B:
            for m2 in B:
                if m2<=m: continue
                for l in range(0,LM+1):
                    if l==n: continue
                    f=lambda x: wrel(l,rho(m,x),rho(m2,x),x,d); w=np.array([wrel(l,r,r2,x,d) if r2<=S else np.nan for r,r2,x in zip(rad[m],rad[m2],lams)])
                    for i in range(1,len(lams)-1):
                        if np.isnan(w[i-1:i+2]).any(): continue
                        if w[i]*w[i+1]<0: found.append((n,l,m+1,m2+1,round(brentq(f,lams[i],lams[i+1],xtol=1e-13),3)))
                        elif abs(w[i])<min(abs(w[i-1]),abs(w[i+1])) and abs(w[i])<1e-3 and w[i-1]*w[i]>0 and w[i]*w[i+1]>0:
                            o=minimize_scalar(lambda x:abs(f(x)),bounds=(lams[i-1],lams[i+1]),method='bounded',options={'xatol':1e-12})
                            if o.fun<1e-10: found.append((n,l,m+1,m2+1,round(float(o.x),3)))
    print('(5) d',d,'S',S,': n-resonant pairs of radii <= S with a second common order l <=',LM,':',len(found),'values; (n,l,branch,branch,lambda):',found)
# (6) lambda=1: at every zero s of b_{n-1} the lines are P=0 in order n and Q=0 in order n-2
e6=mp.mpf(0)
for d in (2,3):
    for n in range(2,8):
        for s in zeros(n-1,d,4):
            P,Q=line(n,s,mp.mpf(1),d); P2,Q2=line(n-2,s,mp.mpf(1),d); e6=max(e6,abs(P/Q)*s**(2*n+d-2),abs(Q2/P2))
print('(6) lambda=1, b_{n-1}(s)=0, n=2..7: orders n and n-2 have the common fields rho^-(n+p) Z_n, rho^(n-2) Z_{n-2}; max error',mp.nstr(e6,3))
