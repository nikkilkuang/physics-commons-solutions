# distances from the reference orbits E, E_1, E_2 (and reversed-time analogues) followed in logarithmic form with the exact maps K x^lambda :
#  (b) ln( D(x0+t)-D(x0) ), (c) ln( D(x0)-D(x0-t) ), (a) ln(D(t)) ; l arbitrarily close to the boundary of Lambda
import random, math, sys, mpmath as mp
from multiprocessing import Pool
mp.mp.dps=60
def fb(lx0,lt,lam,lk):   # away from v
    q=mp.exp(lt-lx0); return lk+lam*lx0+mp.log(mp.expm1(lam*mp.log1p(q)))
def fc(lx0,lt,lam,lk):   # between reference and v ; needs lt<lx0
    q=mp.exp(lt-lx0); return lk+lam*lx0+mp.log(-mp.expm1(lam*mp.log1p(-q)))
def run(l,theta,lk,eta,kap,turns,rev=False):
    """forward: l=(l1,l2,l3).  returns list of levels eta_a (first the entry of w), and check of w2.  In reversed time call with l reversed."""
    l1,l2,l3=[mp.mpf(t) for t in l]
    lamI=l2/l3*(1+theta['I']); lamJ=l1/l2*(1+theta['J']); lamS=l3/l1*(1+theta['S']); lamM=l1/l2*(1+theta['M']); lamT=l3/l1*(1+theta['T'])
    x1=-eta/l1; x2=-eta/l2; y1=-kap*eta/l2       # logs of the distances
    # 'offset' errors for the reversed situation: the references are at level eta+O(1)+theta*eta
    x1+=theta['dx1']*eta+lk['dx1']; x2+=theta['dx2']*eta+lk['dx2']; y1+=theta['dy1']*eta+lk['dy1']
    def turn_from_IS1(lt):       # distance from E on I->S1 (f1 side) -> distance from E on S2->I'
        a=lk['S']+lamS*lt; d=lk['M']+lamM*a         # S1, M
        if not d<y1: return None
        e=fc(y1,d,lamI,lk['Io']); return lk['T']+lamT*e   # I outer corner, S2
    def turn_from_S2J(lt):
        b=fb(x1,lt,lamJ,lk['J'])                    # I' away
        if not b<x2: return None
        return fc(x2,b,lamI,lk['If'])               # I , f12 corner, between E and I
    # w : on I->S1 at distance D_I(x2) from E
    lv=[]
    t=lk['If']+lamI*x2
    for _ in range(turns):
        t=turn_from_IS1(t)
        if t is None: return 'w misses the outer passage of I',lv
        lv.append(-l1*t)
        t=turn_from_S2J(t)
        if t is None: return 'w not in the domain (0,t_max)',lv
    # w2 : at distance D_I(y1) from E2 on I->S2
    s=lk['T']+lamT*(lk['Io']+lamI*y1); b=fb(x1,s,lamJ,lk['J'])
    if not b>x2: return 'w2 not trapped',lv
    # the largest orbit of the domain : entry with b slightly less than x2 (level just above eta)
    # invert fb: exp(b)= K x0^lam ((1+q)^lam-1)
    bb=x2-mp.mpf(10)**(-20)
    q=mp.expm1(mp.log1p(mp.exp(bb-lk['J']-lamJ*x1))/lamJ); ta=x1+mp.log(q)
    c=fc(x2,bb,lamI,lk['If']); g=turn_from_IS1(c)
    if g is None or not g<ta: return 'boundary orbit t_max not moved inwards',lv
    if not all(b>a for a,b in zip(lv,lv[1:])): return 'levels not increasing',lv
    dl=[b-a for a,b in zip(lv,lv[1:])]
    if not all(b>a for a,b in zip(dl,dl[1:])): return 'increments not growing (limit cycle, not gamma)',lv
    return 'ok',lv
def job(seed):
    rng=random.Random(seed)
    # l near the boundary: choose log-coordinates; margins mA=ln(l3^2/l1l2), mB=ln(l1^2/l2l3)
    mA=10**rng.uniform(-4,0.3); mB=10**rng.uniform(-4,0.3)
    # ln l1=(mA+2mB)/3 , ln l3=(2mA+mB)/3 with l2=1
    l=(math.exp((mA+2*mB)/3),1.0,math.exp((2*mA+mB)/3))
    out=[]
    for rev in (False,True):
        L=l if not rev else (l[2],l[1],l[0]); mar=min(mA,mB)
        C=rng.choice([1.5,5,20]); th=0.01*mar
        theta={k:mp.mpf(rng.uniform(-th,th)) for k in 'IJSMT'}
        lk={k:mp.mpf(rng.uniform(-math.log(C),math.log(C))) for k in ('S','M','T','J','If','Io')}
        for k in ('dx1','dx2','dy1'): theta[k]=mp.mpf(rng.uniform(-th,th)) if rev else mp.mpf(0); lk[k]=mp.mpf(rng.uniform(-math.log(C),math.log(C))) if rev else mp.mpf(0)
        eta=60*(1+math.log(C))/mar
        out.append(run(L,theta,lk,mp.mpf(eta),mp.mpf('0.5'),40)[0])
    return l,mA,mB,out
if __name__=='__main__':
    n=int(sys.argv[1])
    with Pool(90) as p: R=p.map(job,range(n),chunksize=8)
    from collections import Counter
    print('samples',n,' forward:',Counter(r[3][0] for r in R),' reversed:',Counter(r[3][1] for r in R))
    print('smallest margins:',sorted((round(r[1],6),round(r[2],6)) for r in R)[:3])
