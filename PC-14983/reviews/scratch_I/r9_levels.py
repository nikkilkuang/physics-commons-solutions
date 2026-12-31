# Model test of Prop.5 (3),(4): exact power laws D_v(x)=K_v x^lambda_v(1+theta) , logarithmic arithmetic with mpmath; random l in Lambda
import random
from mpmath import mp, mpf
mp.prec=300
random.seed(5)
def dplus(K,lam,x,t):   # K((x+t)^lam-x^lam)
    return K*x**lam*mp.expm1(lam*mp.log1p(t/x))
def dminus(K,lam,x,t):  # K(x^lam-(x-t)^lam), 0<t<x
    return -K*x**lam*mp.expm1(lam*mp.log1p(-t/x))
def inL(l): return l[2]**2>l[0]*l[1] and l[0]**2>l[1]*l[2]
def run(l,eta,dth,verbose=False):
    l1,l2,l3=[mpf(t) for t in l]
    th=lambda: 1+mpf(random.uniform(-dth,dth)); K=lambda: mp.exp(random.uniform(-3,3))
    lam={'S1':l3/l1*th(),'S2':l3/l1*th(),'M':l1/l2*th(),'N':l2/l3*th(),'I':l2/l3*th(),'J':l1/l2*th()}
    # separate constants for each corner used
    C={k:K() for k in ('S1a','S1b','S2a','S2b','M','N','I12','Io','J23','Jo')}
    D=lambda c,x: C[c]*x**lam[{'S1a':'S1','S1b':'S1','S2a':'S2','S2b':'S2','M':'M','N':'N','I12':'I','Io':'I','J23':'J','Jo':'J'}[c]]
    Dinv=lambda c,y: (y/C[c])**(1/lam[{'S1a':'S1','S1b':'S1','S2a':'S2','S2b':'S2','M':'M','N':'N','I12':'I','Io':'I','J23':'J','Jo':'J'}[c]])
    eta=mpf(eta)
    nm={'S1a':'S1','S1b':'S1','S2a':'S2','S2b':'S2','M':'M','N':'N','I12':'I','Io':'I','J23':'J','Jo':'J'}
    Dp=lambda c,x,t: dplus(C[c],lam[nm[c]],x,t); Dm=lambda c,x,t: dminus(C[c],lam[nm[c]],x,t)
    Ip=lambda c,x,t: dplus(C[c]**(-1/lam[nm[c]]),1/lam[nm[c]],x,t); Im=lambda c,x,t: dminus(C[c]**(-1/lam[nm[c]]),1/lam[nm[c]],x,t)
    x1,x2,y1,z1=mp.exp(-eta/l1),mp.exp(-eta/l2),mp.exp(-eta/2/l2),mp.exp(-eta/2/l1)
    # --- gamma side: t = distance from E on S2J into int gamma
    def from_IS1(s):   # s = distance from E on I->S1, int gamma side; go through S1,M,(I outer),S2 ; return distance on S2J or None
        a=D('M',D('S1a',s))           # distance from E2 on M->I towards I
        if a>=y1: return None
        b=Dm('Io',y1,a)     # distance from E2 on I->S2
        return D('S2a',b)
    def R(t):
        a=Dp('J23',x1,t)   # distance from E on J->I towards I
        if a>=x2: return ('trapped',a)
        b=Dm('I12',x2,a)
        c=from_IS1(b)
        return ('ret',c)
    # w
    t=from_IS1(D('I12',x2)); ok=t is not None
    if not ok: return False,'w first'
    seq=[t]
    for k in range(6):
        r=R(t)
        if r[0]!='ret' or r[1] is None or not r[1]<t: return False,('w later',k,r[0])
        t=r[1]; seq.append(t)
    # R(t)<t on the whole domain
    # t_max: Dp('J23',x1,t)=x2
    tm=Ip('J23',D('J23',x1),x2)
    for k in range(1,60):
        t=tm*mp.exp(-mpf(k)**2*eta/(200*l1)) if k>1 else tm*mpf('0.999999')
        r=R(t)
        if r[0]!='ret' or r[1] is None or not r[1]<t: return False,('R(t)<t fails',k)
    # w2
    s=D('Io',y1); t=D('S2a',s); a=Dp('J23',x1,t)
    if not a>x2: return False,'w2 not trapped'
    # --- gamma' side, reversed time.  inverse maps
    # E at reversed: on I->S1 at distance X1=D(I12,x2) from I-unstable ; on J->I at distance X2=D(J23,x1) from J-unstable; E3 on J->N at distance Y1=D(Jo,z1) from J-unstable
    X1=D('I12',x2);X2=D('J23',x1);Y1=D('Jo',z1)
    rI=lambda y:Dinv('I12',y); rJ=lambda y:Dinv('J23',y); rJo=lambda y:Dinv('Jo',y)
    def from_S2J(s):   # reversed: from section S2J (distance from E on int gamma' side) through S2 (corner f2), N, J outer, S1
        a=Dinv('N',Dinv('S2b',s))        # distance from E3 on J->N towards J
        if a>=Y1: return None
        b=Im('Jo',Y1,a)              # distance from E3 on S1->J
        return Dinv('S1b',b)             # distance from E on I->S1
    def Rr(t):
        a=Ip('I12',X1,t)
        if a>=X2: return ('trapped',a)
        b=Im('J23',X2,a)
        return ('ret',from_S2J(b))
    t=from_S2J(rJ(X2))
    if t is None: return False,"w' first"
    for k in range(6):
        r=Rr(t)
        if r[0]!='ret' or r[1] is None or not r[1]<t: return False,("w' later",k,r[0])
        t=r[1]
    s=rJo(Y1); t=Dinv('S1b',s); a=Ip('I12',X1,t)
    if not a>X2: return False,"w'2 not trapped"
    return True,''
cnt=0;bad=0
while cnt<60:
    l=[random.uniform(0.3,3) for _ in range(3)]
    if not inL(l): continue
    A=min(l[2]**2/(l[0]*l[1])-1,l[0]**2/(l[1]*l[2])-1,(l[2]/l[1]-1)/2,(l[0]/l[1]-1)/2)
    if A<0.05: continue
    cnt+=1
    ok,msg=run(l,1500,0.002)
    if not ok: bad+=1; print([round(t,3) for t in l],msg)
print('tested',cnt,'failures',bad)
# outside Lambda: expected failure
cnt=0;fl=0
while cnt<20:
    l=[random.uniform(0.3,3) for _ in range(3)]
    if inL(l) or min(abs(l[2]**2/(l[0]*l[1])-1),abs(l[0]**2/(l[1]*l[2])-1))<0.05: continue
    cnt+=1; ok,msg=run(l,1500,0.002); fl+=(not ok)
print('outside Lambda: failures',fl,'of',cnt)
