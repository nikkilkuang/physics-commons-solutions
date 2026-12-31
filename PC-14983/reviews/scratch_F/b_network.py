# Independent combinatorial model of the unfolding near a type X point of T'.
# Left/right rules were derived by hand from the cyclic orders at the six saddles
# (own derivation from the three-parabola picture), Dulac maps D_v(x)=C x^lambda, random constants.
import random, sys
from mpmath import mp, mpf, log, exp
mp.dps=700
arrows={'IS1':('I','S1'),'S1M':('S1','M'),'MI':('M','I'),"I'I":("I'",'I'),"S1I'":('S1',"I'"),
        'IS2':('I','S2'),"S2I'":('S2',"I'"),"I'M'":("I'","M'"),"M'S2":("M'",'S2')}
# rule[(v,incoming arrow)] = (left exit, right exit)
rule={('S1','IS1'):('S1M',"S1I'"),('S2','IS2'):("S2I'",None),('S2',"M'S2"):(None,"S2I'"),
      ('M','S1M'):('MI',None),("M'","I'M'"):(None,"M'S2"),
      ('I',"I'I"):('IS2','IS1'),('I','MI'):('IS1','IS2'),
      ("I'","S2I'"):("I'I","I'M'"),("I'","S1I'"):("I'M'","I'I")}
line={'S1M':1,"S1I'":1,"S2I'":1,'MI':2,"I'I":2,"I'M'":2,'IS1':3,'IS2':3,"M'S2":3}
class Net:
    def __init__(s,l,theta,rng):
        s.l=dict(zip((1,2,3),map(mpf,l)))
        # exponent of a saddle: one number per saddle; incoming line/outgoing line as in (3.2)
        s.lam={}
        base={'I':(2,3),'S1':(3,1),'M':(1,2),"I'":(1,2),'S2':(3,1),"M'":(2,3)}
        for v,(i,j) in base.items():
            s.lam[v]=s.l[i]/s.l[j]*(1+mpf(theta*(2*rng.random()-1)))
        s.C={}
        for (v,a),(L,R) in rule.items():
            for side,b in (('L',L),('R',R)):
                if b: s.C[(v,a,side)]=mpf(rng.uniform(0.3,3))
        s.g={a:mpf(0) for a in arrows}
    def D(s,v,a,side,x): return s.C[(v,a,side)]*x**s.lam[v]
    def Dinv(s,v,a,side,y): return (y/s.C[(v,a,side)])**(1/s.lam[v])
    def step(s,a,x):
        """orbit at left-coordinate x on arrow a -> (next arrow,x') or ('hit',v) or (None,None)"""
        v=arrows[a][1]; xi=x-s.g[a]
        if xi==0: return ('hit',v)
        L,R=rule[(v,a)]
        if xi>0:
            return (L, s.D(v,a,'L',xi)) if L else (None,None)
        return (R,-s.D(v,a,'R',-xi)) if R else (None,None)
    def back(s,a,x):
        """follow backwards: orbit at left coordinate x (w.r.t. outgoing separatrix of the tail) on arrow a"""
        v=arrows[a][0]
        if x==0: return ('hit',v)
        side='L' if x>0 else 'R'
        for (w,b),(L,R) in rule.items():
            if w==v and (L if side=='L' else R)==a:
                y=s.Dinv(v,b,side,abs(x))
                return (b, s.g[b]+(y if side=='L' else -y))
        return (None,None)
def prop5(net,eta):
    l=net.l; eta=mpf(eta)
    x1=exp(-eta/l[1]);x2=exp(-eta/l[2]);y1=exp(-eta/(2*l[2]));z1=exp(-eta/(2*l[1]))
    g=net.g
    g["S2I'"]=-x1
    u=net.D("I'","S2I'",'L',x1); g["I'I"]=u+x2
    g['IS1']=-net.D('I',"I'I",'R',x2)
    g['S1M']=mpf(0); g['MI']=y1; g['IS2']=-net.D('I','MI','R',y1)
    g["S1I'"]=-z1; g["I'M'"]=net.D("I'","S1I'",'L',z1); g["M'S2"]=mpf(0)
def follow(net,a,x,n):
    path=[(a,x)]
    for _ in range(n):
        r=net.step(a,x)
        if r[0] in ('hit',None): path.append(r); break
        a,x=r; path.append(r)
    return path
def followb(net,a,x,n):
    path=[(a,x)]
    for _ in range(n):
        r=net.back(a,x)
        if r[0] in ('hit',None): path.append(r); break
        a,x=r; path.append(r)
    return path
if __name__=='__main__':
    rng=random.Random(5)
    bad=0;cnt=0
    for trial in range(60):
        while True:
            l=[rng.uniform(0.5,5) for _ in range(3)]
            if l[2]**2>1.15*l[0]*l[1] and l[0]**2>1.15*l[1]*l[2]: break
        net=Net(l,0.004,rng); eta=60*max(l)
        prop5(net,eta)
        # check E: separatrix of S2 lands on S1
        p=follow(net,"S2I'",mpf(0),6)
        # numerical landing: compare position with gap on IS1
        a,x=p[1];a2,x2=p[2]
        assert (a,a2)==("I'I",'IS1'), p
        assert abs(x2-net.g['IS1'])<mpf(10)**(-600)
        # exact E : use positions relative to E on S2I' : E at 0. w: start on IS1 at 0
        def section_hits(path,arrow): return [x for (b,x) in path if b==arrow]
        w=follow(net,'IS1',mpf(0),60); w2=follow(net,'IS2',mpf(0),60)
        tw=section_hits(w,"S2I'")
        ok1=len(tw)>=3 and all(t>0 for t in tw) and all(tw[i+1]<tw[i] for i in range(len(tw)-1))
        seq=[b for b,_ in w]
        ok1=ok1 and seq[:6]==['IS1','S1M','MI','IS2',"S2I'","I'I"]
        seq2=[b for b,_ in w2]
        ok2=all(b in ('IS2',"S2I'","I'I") for b in seq2[:40])
        # reversed time: incoming separatrices of I' : along S2I' and S1I'
        wb=followb(net,"S2I'",net.g["S2I'"],60); wb2=followb(net,"S1I'",net.g["S1I'"],60)
        ti=[net.g['IS1']-x for x in section_hits(wb,'IS1')]
        ok3=len(ti)>=3 and all(t>0 for t in ti) and all(ti[i+1]<ti[i] for i in range(len(ti)-1))
        seqb=[b for b,_ in wb]; seqb2=[b for b,_ in wb2]
        ok3=ok3 and seqb[:6]==["S2I'","M'S2","I'M'","S1I'",'IS1',"I'I"]
        ok4=all(b in ("S1I'",'IS1',"I'I") for b in seqb2[:40])
        cnt+=1
        if not(ok1 and ok2 and ok3 and ok4):
            bad+=1; print('FAIL',l,ok1,ok2,ok3,ok4, seq[:12], seqb[:12], [float(log(t)) for t in tw[:4]])
    print('trials',cnt,'failures',bad)
