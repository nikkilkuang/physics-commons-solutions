# INTERVAL-ARITHMETIC CERTIFICATE (Arb via python-flint), used in solution/solution.md, Section 5 (Proposition 5.1).
# Claim checked: for 0<lambda<1, C>0 and radii r1<r2<r3<z_M (z_m = m-th positive zero of b_1) compatible with the same (A,C), the outer pair satisfies
#   (N3) U_n(r2)!=U_n(r3) for n=1 and all n>=3,  (N4) D_2(r2)!=D_2(r3),  (N5) g>r1,  and r1,r2,r3 are regular (b_n, mu_n, G_n != 0 for all n>=0).
# Method: for fixed (lambda,C) every interval (z_{m-1},z_m) contains exactly one radius sigma_m with C(sigma_m)=C. For every m1<m2<m3<=M the compact parameter
# range (lambda,C) given by the a priori bounds of Lemma 5.2 is covered by boxes; each box is discarded because two of the three values of A differ on it, or (small boxes) (N3)-(N5) are verified on the whole box.
# usage: cert_triples.py d M part nparts [prec]
import sys, time, itertools, hashlib
from flint import arb, ctx
from scipy.special import j0 as fj0, j1 as fj1
import numpy as np
from scipy.optimize import brentq
d,M,part,nparts=map(int,sys.argv[1:5]); ctx.prec=int(sys.argv[5]) if len(sys.argv)>5 else 90
p=d-2
def iv(a,b): return arb(a).union(arb(b))
def mr(c,h): return arb(c)+arb(0,h)                      # ball: centre c (exact float), radius h
# ---------- floating point guesses
def fb(s): return (fj0(s),fj1(s)) if d==2 else (np.sin(s)/s,(np.sin(s)-s*np.cos(s))/s**2)
def zfloat():
    g=(lambda s: fj1(s)) if d==2 else (lambda s: np.sin(s)-s*np.cos(s)); xs=np.arange(1.0,np.pi*(M+1.0),0.05); return [brentq(g,a,b,xtol=1e-14) for a,b in zip(xs[:-1],xs[1:]) if g(a)*g(b)<0][:M]
Z=[0.0]+zfloat(); assert len(Z)==M+1
LMIN=0.95*(0.63/Z[M] if d==2 else (0.708*(1-(Z[M-2]/Z[M-1])**3))**.5/Z[M])    # a priori lower bound for lambda (Lemma 5.2(ii)), with 5% safety
def fs(m,l,C):
    f=lambda s: l*(s*fb(s)[0]-(d-1)*fb(s)[1])*(s**d+C)-(s**d-(d-1)*C)*fb(s)[1]
    return brentq(f,(Z[m-1]+1e-9) if m>1 else 1e-3,Z[m]-1e-9,xtol=1e-14,rtol=1e-15)
# ---------- rigorous pieces
def B01(s): return (s.bessel_j(arb(0)),s.bessel_j(arb(1))) if d==2 else (s.sin()/s,(s.sin()-s*s.cos())/(s*s))
def check_zeros():
    # Z[1..7] are, up to 1e-9, all the zeros of b_1 in (0,Z[7]+1e-9]. Uses |b_1'|<=1, |b_1''|<=1 on R (integral representations) and b_1>0 on (0,1].
    for m in range(1,M+1):
        a,b=B01(arb(Z[m]-1e-9))[1],B01(arb(Z[m]+1e-9))[1]; assert (a*b)<0                    # a zero within 1e-9
        b0,b1=B01(arb(Z[m])); assert not (b0-(d-1)*b1/Z[m]+arb(0,0.011)).contains(0)          # b_1' != 0 within 0.011: only one zero there
    t=1.0; steps=0
    while t<Z[M]-0.01:
        near=[z for z in Z[1:] if abs(t-z)<0.0099]
        if near: t=near[0]+0.0101; continue
        v=float(abs(B01(arb(t))[1]).lower()); assert v>1e-5; t+=0.9*v; steps+=1               # b_1 != 0 on [t,t+0.9|b_1(t)|]
    return steps
def fexact(s,l,C): b0,b1=B01(s); return l*(s*b0-(d-1)*b1)*(s**d+C)-(s**d-(d-1)*C)*b1
def ders(s,l,C):
    # sigma_l, sigma_C (implicit differentiation of l*d_1(s)=w(s,C)), using l*d_1=w on the solution
    sd=s**d; q=sd+C; w=d*sd/q-(d-1); d1=w/l; gs=l*((d-1)-s*s-p*d1-d1*d1)/s-d*d*s**(d-1)*C/(q*q)
    if not gs<0: return None
    return -d1/gs, -(d*sd/(q*q))/gs
def Aval(s,l,C):
    if d==2: x=s*s; return x.log()/2+(2/(x+C)-(1-l)/x)/(l*l)
    c=s**3; return 1/s-(3/(c+C)-2*(1-l)/c)/(l*l)
def Agrad(s,l,C,sl,sC):
    if d==2:
        x=s*s; q=x+C; As=1/s+(2*s/(l*l))*((1-l)/(x*x)-2/(q*q)); AC=-2/(l*l*q*q); Al=-2*(2/q-(1-l)/x)/l**3+1/(l*l*x)
    else:
        c=s**3; q=c+C; As=-1/(s*s)+(9*s*s/(q*q)-6*(1-l)/s**4)/(l*l); AC=3/(l*l*q*q); Al=2*(3/q-2*(1-l)/c)/l**3-2/(l*l*c)
    return As*sl+Al, As*sC+AC
def branch(m,lc,hl,Cc,hC):
    # verified enclosure of sigma_m on the box, of A at the centre, and of the gradient of A on the box; None if not verified
    s0=fs(m,lc,Cc); w=1e-11*max(1.0,s0); L0,C0=arb(lc),arb(Cc)
    if not (fexact(arb(s0-w),L0,C0)*fexact(arb(s0+w),L0,C0)<0): return None
    sc=arb(s0-w).union(arb(s0+w)); L,C=mr(lc,hl),mr(Cc,hC); g=ders(sc,L0,C0)      # sc contains both points of the sign change (floats s0-w, s0+w are rounded)
    if g is None: return None
    R=1.3*(float(abs(g[0]).upper())*hl+float(abs(g[1]).upper())*hC)+2*w
    for _ in range(4):
        S=mr(s0,R)
        if not (S>Z[m-1]+1e-9 and S<Z[m]-1e-9): return None
        G=ders(S,L,C)
        if G is not None:
            N=sc+G[0]*arb(0,hl)+G[1]*arb(0,hC)
            if S.contains_interior(N): return N,Aval(sc,L0,C0),Agrad(N,L,C,G[0],G[1])
        R*=1.7
    return None
NN=max(300,int(12*Z[M])); N0=NN-40
def udown(s):
    # u_n = s b_{n+1}/b_n for n=0..NN by the downward recursion u_n=s^2/(2n+d-u_{n+1}); start: 0<u_n<=2s^2/(2n+d) if 4s^2<=(2n+d)(2n+d+2)
    s2=s*s; assert 4*s2<=(2*NN+d)*(2*NN+d+2) and s<NN
    u=[None]*(NN+1); u[NN]=iv(0,(2*s2/(2*NN+d)).upper())
    for n in range(NN-1,-1,-1):
        q=2*n+d-u[n+1]
        if q.contains(0): return None
        u[n]=s2/q
    return u
def conditions(r1,r2,r3,l,C):
    # returns (ok, info)
    dat=[]; info={}
    for s in (r2,r3,r1):
        sd=s**d; w=d*sd/(sd+C)-(d-1); s2=s*s; ld0=-l*l*s2/(w+l*(d-1)); F=1/(p+ld0); Y0=ld0*F; X=(sd+C)/s**(d-1); Y1=d*s-(d-1)*X; u=udown(s)
        if u is None: return False,'pole'
        mu=[n+p+l*(n-u[n]) for n in range(NN+1)]; Num=[l*s2*X+(1-l)*(Y1*(n-u[n])+(n+p)*X) for n in range(NN+1)]; Den=[l*s2*F+(1-l)*Y0*(n-u[n]) for n in range(NN+1)]
        for n in range(NN+1):
            if mu[n].contains(0): return False,'mu%d'%n
            if Den[n].contains(0): return False,'G%d'%n
        dat.append((s,s2,F,Y0,X,Y1,u,mu,Num,Den))
    a,b=dat[:2]; worst=(1e9,0)
    for n in [1]+list(range(3,N0+1)):
        x=a[0]*a[7][n-1]*a[8][n]*b[7][n]*b[9][n-1]; y=b[0]*b[7][n-1]*b[8][n]*a[7][n]*a[9][n-1]; q=x-y
        if q.contains(0): return False,'U%d'%n
        rel=float(abs(q).lower())/float((abs(x)+abs(y)).upper()); worst=min(worst,(rel,n))
    info['minrelDU']=worst
    # tail n>=N0: nu=1/n in [0,1/N0]; n*u_n in ... u_n in [0, s^2 nu] (2n+d>2n)
    K=48
    for k in range(K):
        nu=iv(arb(k)/(K*N0),arb(k+1)/(K*N0)); v=[]
        for (s,s2,F,Y0,X,Y1,u,mu,Num,Den) in dat:
            un=iv(0,1)*s2*nu; um=iv(0,1)*s2*nu/(1-nu)
            m0=(1+l)+p*nu-l*un*nu; m1=(1+l)+(p-1-l)*nu-l*um*nu; Nn=l*s2*X*nu+(1-l)*(Y1*(1-un*nu)+(1+p*nu)*X); Dn=l*s2*F*nu+(1-l)*Y0*(1-nu-um*nu)
            if m0.contains(0) or m1.contains(0) or Dn.contains(0): return False,'tailreg'
            v.append(s*m1*Nn/(m0*Dn))
        if (v[0]-v[1]).contains(0): return False,'tailU'
    ld=[l*(2-t[6][2]) for t in dat[:2]]; x=a[0]**(4+p)*(2-ld[0])*b[7][2]; y=b[0]**(4+p)*(2-ld[1])*a[7][2]
    if (x-y).contains(0): return False,'D2'
    info['relDD2']=float(abs(x-y).lower())/float((abs(x)+abs(y)).upper())
    s,t=a[0],b[0]; g2=s*s*t*t/C if d==2 else arb(2)/3*s*s*t*t*(s*s+s*t+t*t)/(C*(s+t))
    if not g2>r1*r1: return False,'g'
    info['g/r1']=float((g2/(r1*r1)).sqrt().lower())
    return True,info
def bounds(m1,m2):
    z=Z[m2-1]; lmax=(1+(1+2*z*z)**.5)/z**2 if d==2 else (3+(9+3*z*z)**.5)/z**2
    lmax=min(lmax*1.0001,0.999); Cm=lambda l: Z[m1]**d*((1+l)/(1-l) if d==2 else (1+2*l)/(2*(1-l)))*1.0001
    return lmax,Cm,(0.3 if m1==1 else 0.0)
def cover(tr):
    m1,m2,m3=tr; lmax,Cm,C0=bounds(m1,m2); n0=12; stack=[]; Cx=Cm(lmax)
    for i in range(n0):
        for j in range(n0):
            la,lb=LMIN+(lmax-LMIN)*i/n0,LMIN+(lmax-LMIN)*(i+1)/n0; ca,cb=C0+(Cx-C0)*(j/n0)**1.5,C0+(Cx-C0)*((j+1)/n0)**1.5
            stack.append((la,lb,ca,cb))
    cnt=dict(boxes=0,excl=0,sub=0,out=0); found=[]
    while stack:
        la,lb,ca,cb=stack.pop(); cnt['boxes']+=1
        if ca>Cm(lb)*1.0001: cnt['out']+=1; continue                  # outside the a priori range of C
        lc,Cc=.5*(la+lb),.5*(ca+cb); hl,hC=.5*(lb-la)*(1+1e-12)+4e-16,.5*(cb-ca)*(1+1e-12)+4e-16*(1+Cc)   # slack > rounding error of the centres
        H=[]; 
        for m in tr:
            r=branch(m,lc,hl,Cc,hC)
            if r is None: break
            H.append(r)
        if len(H)==3:
            ex=False; gr=[0,0]
            for i,j in ((0,1),(1,2),(0,2)):
                dl=H[i][2][0]-H[j][2][0]; dC=H[i][2][1]-H[j][2][1]; f=H[i][1]-H[j][1]+dl*arb(0,hl)+dC*arb(0,hC)
                if not f.contains(0): ex=True; break
                gr[0]=max(gr[0],float(abs(dl).upper())*hl); gr[1]=max(gr[1],float(abs(dC).upper())*hC)
            if ex: cnt['excl']+=1; continue
            if hl<3e-7 and hC<3e-6*(1+Cc):
                ok,info=conditions(H[0][0],H[1][0],H[2][0],mr(lc,hl),mr(Cc,hC))
                if ok: found.append((lc,Cc,hl,hC,[h[0] for h in H],info)); continue
                if hl<1e-13: print('FAILED',tr,lc,Cc,info,flush=True); return None
            if gr[0]>=gr[1]: stack+=[(la,lc,ca,cb),(lc,lb,ca,cb)]
            else: stack+=[(la,lb,ca,Cc),(la,lb,Cc,cb)]
        else:
            if hl<1e-13: print('FAILED (branch)',tr,lc,Cc,flush=True); return None
            if (lb-la)/lmax>(cb-ca)/max(Cc,.02*Cx): stack+=[(la,lc,ca,cb),(lc,lb,ca,cb)]
            else: stack+=[(la,lb,ca,Cc),(la,lb,Cc,cb)]
        cnt['sub']+=1
    return cnt,found
if __name__=="__main__":
    t0=time.time(); assert check_zeros()>0
    print('code md5 %s  d=%d M=%d part %d of %d precision %d bits'%(hashlib.md5(open(__file__,'rb').read()).hexdigest(),d,M,part,nparts,ctx.prec),flush=True)
    if part==0: print('d=%d M=%d zeros of b_1 verified: '%(d,M),' '.join('%.8f'%z for z in Z[1:]),' LMIN=%.6f NN=%d'%(LMIN,NN),flush=True)
    for idx,tr in enumerate(itertools.combinations(range(1,M+1),3)):
        if idx%nparts!=part: continue
        t=time.time(); res=cover(tr)
        if res is None: print('d=%d triple %s: NOT CERTIFIED'%(d,tr),flush=True); continue
        cnt,found=res
        if not found: print('d=%d %s: no matched triple; boxes %d  time %.1f'%(d,tr,cnt['boxes'],time.time()-t),flush=True); continue
        lam=[f[0] for f in found]; CC=[f[1] for f in found]; spread=max(max(lam)-min(lam),(max(CC)-min(CC))/(1+max(CC)))
        i0=found[len(found)//2]; inf=[f[5] for f in found]
        print('d=%d %s: verified boxes %d (spread %.1e) lambda=%.7f C=%.5f r=(%s) | min rel dU %.3g (n=%d) rel dD2 %.3g g/r1 %.3g | boxes %d time %.1f'%(d,tr,len(found),spread,i0[0],i0[1],', '.join('%.6f'%float(r.mid()) for r in i0[4]),
              *min(x['minrelDU'] for x in inf),min(x['relDD2'] for x in inf),min(x['g/r1'] for x in inf),cnt['boxes'],time.time()-t),flush=True)
