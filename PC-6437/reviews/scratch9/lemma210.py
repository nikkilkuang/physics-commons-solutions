# Direct test of Lemma 2.10: metric delta + t h, h = k - tr(k)/2 delta, k = mu theta(s)/J ds^2, in the coordinates f(x)+s nu(x)
import mpmath as mp, random, sys
sys.argv=['x']
src=open('reviews/scratch9/collar_jets2.py').read().split('import sys')[0]
exec(src)
def test(seed,s0,kind):
    rng=random.Random(seed); rr=lambda s=1: mp.mpf(rng.uniform(-s,s))
    x,y,s=J.var(0),J.var(1),J.var(2,s0)
    def pw(a,n):
        r=J.k(1)
        for _ in range(n): r=r*a
        return r
    poly=lambda lo,hi,c: sum((pw(x,i)*pw(y,j)*rr(c) for i in range(hi+1) for j in range(hi+1) if lo<=i+j<=hi),J.k(0))
    z=poly(1,6,.5); f=[x,y,z]
    zx,zy=z.d(0),z.d(1); W=(zx*zx+zy*zy+1).sqrt(); nu=[-zx/W,-zy/W,J.k(1)/W]
    X=[f[i]+nu[i]*s for i in range(3)]
    dX=[[a.d(i) for a in X] for i in range(3)]
    G=[[dot(dX[i],dX[j]) for j in range(3)] for i in range(3)]      # flat metric in the coordinates (x,y,s)
    fx=[[a.d(i) for a in f] for i in range(2)]
    gam=[[dot(fx[i],fx[j]) for j in range(2)] for i in range(2)]
    A=[[dot([a.d(i) for a in nu],fx[j]) for j in range(2)] for i in range(2)]
    gi,det0=inv2(gam); _,dets=inv2([[G[0][0],G[0][1]],[G[1][0],G[1][1]]])
    Jac=(dets/det0).sqrt()
    mu=poly(0,4,.8)
    if kind=='lin': th=s*(-2); thpp=J.k(0)
    else: th=s*s*s*mp.mpf('1.7')+s*s*mp.mpf('.6')-s*2; thpp=s*mp.mpf('10.2')+mp.mpf('1.2')
    kss=mu*th/Jac
    # h = k - tr k/2 delta ; tr k = kss
    H=[[ -kss*mp.mpf('.5')*G[i][j] for j in range(3)] for i in range(3)]; H[2][2]=H[2][2]+kss
    lim=(mu*thpp/Jac).v()
    for t in ('1e-2','1e-4','1e-6'):
        t=mp.mpf(t); g=[[G[i][j]+H[i][j]*t for j in range(3)] for i in range(3)]
        R=scal(g,3)
        ex=''
        if s0==0:
            # second fundamental form at s=0 : lapse 1, shift 0
            II=[[ (g[i][j].d(2)*mp.mpf('.5')).v() for j in range(2)] for i in range(2)]
            err=max(abs(II[i][j]-A[i][j].v()-t/2*(mu*gam[i][j]).v()) for i in range(2) for j in range(2))
            ex='  lapse-1=%s  |II-A-t mu gam/2|=%s |g-gam|=%s'%(mp.nstr(g[2][2].v()-1,3),mp.nstr(err,3),mp.nstr(max(abs((g[i][j]-gam[i][j]).v()) for i in range(2) for j in range(2)),3))
        print(kind,'seed',seed,'s0',s0,'t',mp.nstr(t,2),' R/t=%s  mu theta\'\'/J=%s  (R/t-lim)/t=%s'%(mp.nstr(R/t,10),mp.nstr(lim,10),mp.nstr((R/t-lim)/t,6)),ex)
for sd in (1,2):
    test(sd,0,'lin'); test(sd,mp.mpf('.2'),'lin'); test(sd,mp.mpf('.2'),'gen')
