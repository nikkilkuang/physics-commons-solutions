# exact / Arb check of the output of test_arith
import sys, random
from flint import arb, fmpq, ctx
ctx.prec=300
random.seed(7)
def q(h):
    f=float.fromhex(h); n,d=f.as_integer_ratio(); return fmpq(n,d)
def A(L): return [q(t) for t in L]
def val(a,eps,e): return a[0]+sum((a[i]*eps[i] for i in range(1,7)),fmpq(0))+e*a[7]
def rq(): 
    if random.random()<0.4: return fmpq(random.choice([-1,1]))
    return fmpq(random.randint(-10**6,10**6),10**6)
def f2(op,x,y):
    if op=='add': return x+y
    if op=='sub': return x-y
    if op=='mul': return x*y
    X=arb(x)
    if op=='inv': return 1/X
    if op=='sqrt': return X.sqrt()
    if op.startswith('powm'): return 1/X.sqrt()**int(op[4:])
    if op=='sin': return X.sin()
    if op=='cos': return X.cos()
cnt={}; bad=0; worst={}
for line in sys.stdin:
    t=line.split(); op=t[0]
    if op=='ROUND':
        print('directed rounding effective (constants and volatiles):',t[1]); bad+= t[1]!='1'; continue
    cnt[op]=cnt.get(op,0)+1
    if op=='PI':
        a=[q(x) for x in t[1:]]; p=arb.pi(); assert arb(a[0])<p<arb(a[1]) and arb(a[2])<p/2<arb(a[3]); continue
    if op[0] =='I' or op=='AfromI':
        a=[q(x) for x in t[1:]]
        if op=='Irange':
            r=sum((abs(x) for x in a[1:8]),fmpq(0)); lo,hi=a[8],a[9]; g=lo<=a[0]-r and a[0]+r<=hi; w=float(((hi-lo)-2*r).p)/float(((hi-lo)-2*r).q); 
            if not g: bad+=1; print('BAD',line)
            continue
        if op=='AfromI':
            g=a[2]-a[9]<=a[0] and a[1]<=a[2]+a[9] and all(x==0 for x in a[3:9])
            if not g: bad+=1; print('BAD',line)
            continue
        xl,xh,yl,yh,lo,hi=a
        for _ in range(4):
            u=fmpq(random.randint(0,1000),1000) if random.random()<.5 else fmpq(random.randint(0,1)); v=fmpq(random.randint(0,1))
            x=xl+u*(xh-xl); y=yl+v*(yh-yl)
            r={'Iadd':lambda:arb(x+y),'Isub':lambda:arb(x-y),'Imul':lambda:arb(x*y),'Idiv':lambda:arb(x/y),'Isqr':lambda:arb(x*x),'Isqrt':lambda:arb(x).sqrt(),'Isin':lambda:arb(x).sin(),'Icos':lambda:arb(x).cos()}[op]()
            if not (arb(lo)<=r+arb(0,1e-60) and r-arb(0,1e-60)<=arb(hi)) : 
                if not (arb(lo)<=r and r<=arb(hi)): bad+=1; print('BAD',line)
        if op in('Isin','Icos'):
            w=float.fromhex(t[6])-float.fromhex(t[5]); worst[op]=max(worst.get(op,0),w)
        continue
    if any('nan' in x for x in t[17:25]): cnt['no claim (nan)']=cnt.get('no claim (nan)',0)+1; continue
    a=A(t[1:9]); b=A(t[9:17]); r=A(t[17:25])
    same = a==b and op=='mul'
    for _ in range(3):
        eps=[fmpq(0)]+[rq() for _ in range(6)]; ea=rq(); eb=ea if same else rq()
        x=val(a,eps,ea); y=val(b,eps,eb)
        z=f2(op,x,y); w=r[0]+sum((r[i]*eps[i] for i in range(1,7)),fmpq(0))
        d=abs(z-w) if isinstance(z,fmpq) else abs(z-arb(w))
        if isinstance(d,fmpq): g=d<=r[7]
        else: g= bool(d<=arb(r[7]))
        if not g: bad+=1; print('BAD',op,line)
print(cnt); print('violations:',bad,' max width of point sin/cos:',worst)
