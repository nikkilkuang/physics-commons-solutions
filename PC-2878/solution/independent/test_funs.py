import sys,random
from flint import arb,fmpq,ctx
ctx.prec=200; random.seed(5)
def q(h): n,d=float.fromhex(h).as_integer_ratio(); return fmpq(n,d)
def rq(): return fmpq(random.choice([-1,1])) if random.random()<.4 else fmpq(random.randint(-10**6,10**6),10**6)
def val(a,e,x): return a[0]+sum((a[i]*e[i] for i in range(1,7)),fmpq(0))+x*a[7]
def lin(a,e): return a[0]+sum((a[i]*e[i] for i in range(1,7)),fmpq(0))
bad=0;cnt={};nan={}
def Dfun(D):
    N=1-2*D+D**2+2*D**3-D**4; g=(3-3*D+D**2)/N; c=D**3*g; iR=((1+D+D**2)/N)**(arb(1)/3); R=1/iR; return g,c,R,R.sqrt(),(1-D)*iR,2*(iR+R*R*(arb(1)/2+D**2*g))
for l in sys.stdin:
    t=l.split(); op=t[0]
    if 'nan' in l: nan[op]=nan.get(op,0)+1; continue
    cnt[op]=cnt.get(op,0)+1
    if op in('pow','sq','cb'):
        m=int(t[1]); kn=q(t[2]); a=[q(x) for x in t[3:11]]; r=[q(x) for x in t[11:19]]
        for _ in range(4):
            e=[0]+[rq() for _ in range(6)]; x=val(a,e,rq())
            if x<kn or x<0 or (op=='pow' and x<=0): continue
            X=arb(x); f={'pow':lambda:1/X.sqrt()**m,'sq':lambda:X.sqrt(),'cb':lambda:X**(arb(1)/3)}[op](); 
            if not abs(f-arb(lin(r,e)))<=arb(r[7])+arb(0,1e-40): 
                if not (abs(f-arb(lin(r,e)))-arb(r[7])<1e-40): bad+=1; print('BAD',l)
    elif op=='D':
        D0,D1=q(t[1]),q(t[2]); v=[[q(x) for x in t[3+8*i:11+8*i]] for i in range(7)]
        for _ in range(3):
            u=random.choice([fmpq(0),fmpq(1),fmpq(random.randint(0,1000),1000)]); D=D0+u*(D1-D0); e1=(D-v[0][0])/v[0][1] if v[0][1]!=0 else fmpq(0); e=[0,e1,0,0,0,0,0]
            assert abs(e1)<=1
            for f,a in zip(Dfun(arb(D)),v[1:]):
                if not abs(f-arb(lin(a,e)))-arb(a[7])<1e-40: bad+=1; print('BAD D',l[:80])
    elif op=='K':
        if t[3]=='0': continue
        k0,k1=q(t[1]),q(t[2]); lo,hi,GL=arb(q(t[4])),arb(q(t[5])),arb(q(t[6]))
        for _ in range(2):
            K=arb(k0+fmpq(random.randint(0,1000),1000)*(k1-k0)); c=1-K**3; bp=lambda R:R-1/R**2+c*(2-K*R)*R/(1-K*R)**2; a,b=arb('0.2'),(arb(1) if not K>arb('0.999') else 1/K-arb('1e-9'))
            for _ in range(170):
                m=arb(((a+b)/2).mid()); 
                if bp(m)>0: b=m
                else: a=m
            R=(a+b)/2; G=2*(1/R+R**2/2+c*R**2/(1-K*R))
            if not(lo<=R+arb('1e-30') and R<=hi+arb('1e-30') and GL<=G+arb('1e-30')): bad+=1; print('BAD K',l,R,G)
    elif op=='Q':
        r0,r1,c0,c1,D0,D1,L=[float.fromhex(x) for x in t[1:]]
        for _ in range(6):
            r=random.uniform(r0,r1); C=random.choice([c0,c1,random.uniform(c0,c1)]); D=min(random.uniform(D0,D1),1-r); 
            if D<D0: continue
            N=1-2*D+D**2+2*D**3-D**4; c=D**3*(3-3*D+D*D)/N; De=1+2*r*C+r*r; S2=1-C*C; Q2=c*(C*(1-De**-1.5)/r+De**-1.5*(1-3*S2/De))
            if Q2<L-1e-12: bad+=1; print('BAD Q',l,Q2,L)
    elif op=='exp':
        if not arb(q(t[1])).exp()<=arb(q(t[2])): bad+=1; print('BAD exp')
print(cnt,'no claim:',nan,'violations:',bad)
