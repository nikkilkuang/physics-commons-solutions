# Prop. 6 in the honest model: g1=..=g4=0, connection E broken by e (e>0: W^s(S1) on the side of int gamma of W^u(S2)).
# N(e)  = number of intersections of w with the section I->S1 lying on the int-gamma side of W^s(S1) before w passes S1 on the other side
# N'(e) = the analogous number for w' backwards at S2.   Jumps of N (N') = points of B (B').
import random, math, sys, mpmath as mp
from multiprocessing import Pool
from honest import *
from honest_run import sample_l
class ModelE(Model):
    def __init__(s,l,theta,K,eta,kap,e):
        Model.__init__(s,l,theta,K,eta,kap)
        sg2=side(("I'",'I'),'S1'); s.sg2=sg2
        s.u[('I','S1')]+=sg2*e      # E = W^u(S2) passes the section I->S1 at y=sg2*e , W^s(S1) at y=0
def counts(m,nmax):
    # w
    a=('I','S1'); y=m.u[a]; n=0; endw=None
    side_in=-m.sg2
    while n<nmax:
        if y*side_in>0: n+=1
        else: endw='out'; break
        ok=True
        for b in [('S1','M'),('M','I'),('I','S2'),('S2',"I'"),("I'",'I'),('I','S1')]:
            t=m.fwd(a,y)
            if t[0]!=b: ok=False; break
            a,y=t
        if not ok: endw='left route at '+str((a,b)); break
    # w' backwards: section S2->I', W^u(S2) at u ; w' starts at y=0 (W^s(I'))
    a=('S2',"I'"); y=mp.mpf(0); k=0; endp=None
    s0=1 if (0-m.u[a])>0 else -1
    while k<nmax:
        if (y-m.u[('S2',"I'")])*s0>0: k+=1
        else: endp='out'; break
        ok=True
        for b in [("M'",'S2'),("I'","M'"),('S1',"I'"),('I','S1'),("I'",'I'),('S2',"I'")]:
            t=m.bwd(a,y)
            if t[0]!=b: ok=False; break
            a,y=t
        if not ok: endp='left route'+str((a,b)); break
    return n,k,endw,endp
def job(seed):
    rng=random.Random(seed); 
    while True:
        l,mg=sample_l(rng,'bulk')
        lam=l[2]**2/(l[0]*l[1]); lamp=l[0]**2/(l[1]*l[2])
        if lam<4 and lamp<4: break
    C=3; theta={v:0 for v in INL}; K=rnd_K(rng,C); kap=mp.mpf('0.5'); eta=mp.mpf(max(30/mg,80))
    x2l=float(eta)
    top=2000.0
    mp.mp.dps=int(top/2.3*2.2)+150
    # scan s=ln(1/e) geometrically
    rows=[]; s=float(eta)/l[2]+8
    while s<top:
        m=ModelE(l,theta,K,eta,kap,mp.exp(-mp.mpf(s))); rows.append((s,)+counts(m,60)); s*=1.05
    neg=[]
    for s in (float(eta)/l[2]+8,2*float(eta)/l[2]+20,4*float(eta)/l[2]+20):
        m=ModelE(l,theta,K,eta,kap,-mp.exp(-mp.mpf(s))); neg.append(counts(m,8 if lam>1.3 else 8))
    return seed,l,lam,lamp,rows,neg
if __name__=='__main__':
    n=int(sys.argv[1])
    with Pool(90) as p: R=p.map(job,range(n),chunksize=1)
    mono=0;unit=0;negok=0
    for r in R:
        seed,l,lam,lamp,rows,neg=r
        N=[x[1] for x in rows]; Np=[x[2] for x in rows]
        mono+=all(b>=a for a,b in zip(N,N[1:])) and all(b>=a for a,b in zip(Np,Np[1:]))
        negok+=all(q[0]==8 and q[1]==8 for q in neg)
        # slope of N against ln s in the asymptotic part
        s1=[x for x in rows if x[1]>=1]; 
        A=[(math.log(x[0]),x[1],x[2]) for x in rows]
        dN=(A[-1][1]-A[len(A)//3][1]); dNp=(A[-1][2]-A[len(A)//3][2]); dl=A[-1][0]-A[len(A)//3][0]
        if seed<12: print('l=(%.2f,%.0f,%.2f) ln lam %.3f |ln lam\'| %.3f : N from %d to %d, N\' from %d to %d ; slope*lnlam: %.2f %.2f ; N\'/N at the end %.2f , phi=%.2f ; ends %s; e<0: %s'%(*l,math.log(lam),math.log(lamp),N[0],N[-1],Np[0],Np[-1],dN/dl*math.log(lam),dNp/dl*math.log(lamp),Np[-1]/max(N[-1],1),math.log(lam)/math.log(lamp),set(x[3] for x in rows)|set(x[4] for x in rows),neg))
    print('samples',n,'N and N\' monotone in ln(1/e):',mono,' e<0: no sparkling connection (counts saturate):',negok)
