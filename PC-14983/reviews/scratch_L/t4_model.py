# R13: one-dimensional map model of a neighbourhood of Sk(alpha'), sides taken from the explicit field (graph.json)
# Purpose: independent test of all statements about sides, corners, order of passages, sign of eps in Props 5, 6.
import json, random, sys
from mpmath import mp, mpf, exp, log
mp.dps=1200
gr=json.load(open('reviews/scratch_L/graph.json'))
cyc=gr['cyc']; arrows=[tuple(a) for a in gr['arrows']]; line={(a,b):ln for a,b,ln in arrows}
def nbr(v,lab,step):
    k=[i for i,t in enumerate(cyc[v]) if (t[0],t[1])==lab][0]; return cyc[v][(k+step)%4]
class Model:
    def __init__(s,l,delta=0.0,seed=0,Kspread=1.0):
        rnd=random.Random(seed); s.l=l; s.lam={}; s.K={}
        for v in cyc:
            li=[t[2] for t in cyc[v] if t[0] in('from','free in')][0]; lj=[t[2] for t in cyc[v] if t[0] in('to','free out')][0]
            s.lam[v]=mpf(l[li-1])/l[lj-1]+mpf(rnd.uniform(-delta,delta)); 
            # different constants for the 4 corners of a saddle
            s.K[v]={k:exp(mpf(rnd.uniform(-Kspread,Kspread))) for k in range(4)}
        s.b={(a,b):mpf(0) for a,b,_ in arrows}
    def D(s,v,k,x): return s.K[v][k]*x**s.lam[v]
    def Dinv(s,v,k,x): return (x/s.K[v][k])**(1/s.lam[v])
    # orbit on arrow a=(u,w), coordinate c relative to separatrix of w (left positive)
    def step(s,a,c):
        u,w=a
        if c==0: return ('hit',w)
        k=[i for i,t in enumerate(cyc[w]) if (t[0],t[1])==('from',u)][0]
        if c>0: out=cyc[w][(k-1)%4]; corner=(k-1)%4; r=s.D(w,corner,c)
        else: out=cyc[w][(k+1)%4]; corner=k; r=-s.D(w,corner,-c)
        if out[0]=='free out': return ('free',w)
        a2=(w,out[1]); return ('on',a2,r+s.b[a2],r)   # coordinate rel. to sep of target ; r rel. to sep of w
    def back(s,a,r):   # r: coordinate relative to separatrix of u (start) ; backward step
        u,w=a
        if r==0: return ('hit',u)
        k=[i for i,t in enumerate(cyc[u]) if (t[0],t[1])==('to',w)][0]
        if r>0: inn=cyc[u][(k+1)%4]; corner=k; c=s.Dinv(u,corner,r)
        else: inn=cyc[u][(k-1)%4]; corner=(k-1)%4; c=-s.Dinv(u,corner,-r)
        if inn[0]=='free in': return ('free',u)
        a2=(inn[1],u); return ('on',a2,c,c-s.b[a2])  # c rel. to incoming sep of u ; rel. to sep of start of a2
    def side(s,arrow,tri):
        # sign (left=+1) of the side of the arrow on which the triangle lies
        u,w=arrow; k=[i for i,t in enumerate(cyc[w]) if (t[0],t[1])==('from',u)][0]
        tri=set(tri)
        L=cyc[w][(k-1)%4]; R=cyc[w][(k+1)%4]
        sL=L[0]=='to' and L[1] in tri; sR=R[0]=='to' and R[1] in tri
        assert sL!=sR, (arrow,tri,L,R); return 1 if sL else -1
T={'f1':('I','S1','M'),'f12':("I'",'I','S1'),'f23':('I','S2',"I'"),'f2':("I'","M'",'S2')}
def corner_index(v,a,b):
    # index k of the corner between ray k and ray k+1 (ccw) containing rays a and b
    for k in range(4):
        r1=tuple(cyc[v][k][:2]); r2=tuple(cyc[v][(k+1)%4][:2])
        if {r1,r2}=={a,b}: return k
    raise ValueError
def setup(m,eta):
    l1,l2,l3=m.l; eta=mpf(eta)
    x1,x2,y1,z1=exp(-eta/l1),exp(-eta/l2),exp(-eta/(2*l2)),exp(-eta/(2*l1))
    b=m.b
    s=m.side(('S2',"I'"),T['f23']); b[('S2',"I'")]=s*x1
    # I'->I : side of f23 and of f12
    s23=m.side(("I'",'I'),T['f23']); s12=m.side(("I'",'I'),T['f12'])
    d1=m.D("I'",corner_index("I'",('from','S2'),('to','I')),x1)
    # E coordinate rel sep I' = s23*d1 ; rel sep I = s12*x2 ; gap = sep I' - sep I = s12*x2 - s23*d1
    b[("I'",'I')]=s12*x2-s23*d1
    s12b=m.side(('I','S1'),T['f12']); d2=m.D('I',corner_index('I',('from',"I'"),('to','S1')),x2)
    b[('I','S1')]=-s12b*d2
    b[('S1','M')]=mpf(0)
    so=-m.side(('M','I'),T['f1']); b[('M','I')]=so*y1
    so2=-m.side(('I','S2'),T['f23']); d3=m.D('I',corner_index('I',('from','M'),('to','S2')),y1); b[('I','S2')]=-so2*d3
    so3=-m.side(('S1',"I'"),T['f12']); b[('S1',"I'")]=so3*z1
    so4=-m.side(("I'","M'"),T['f2']); d4=m.D("I'",corner_index("I'",('from','S1'),('to',"M'")),z1); b[("I'","M'")]=-so4*d4
    b[("M'",'S2')]=mpf(0)
def fwd(m,v,w,n,eps=None):
    a=(v,w); c=m.b[a]; path=[(a,c)]
    for _ in range(n):
        r=m.step(a,c)
        if abs(c)<mpf(10)**(-mp.dps*0.8): r=('hit',a[1])
        if r[0]!='on': path.append(r); break
        a,c=r[1],r[2]; path.append((a,c))
    return path
def bwd(m,v,w,n):   # incoming separatrix of w along arrow (v,w), backwards
    a=(v,w); r=-m.b[a]; path=[(a,r)]
    for _ in range(n):
        q=m.back(a,r)
        if abs(r)<mpf(10)**(-mp.dps*0.8): q=('hit',a[0])
        if q[0]!='on': path.append(q); break
        a,r=q[1],q[3]; path.append((a,r))
    return path
def walk(p): return [ (q[0][0] if isinstance(q[0],tuple) else q) for q in p]
if __name__=='__main__':
    from itertools import product
    for l,eta in (((3,1,4),40),((1.5,1,1.7),160),((4,1,3),40),((2.2,1,1.6),160)):
        res=[]
        for seed in range(6):
            m=Model([mpf(q) for q in l],delta=0.004,seed=seed,Kspread=1.0); setup(m,eta)
            # connections
            E=fwd(m,'S2',"I'",6); E1=fwd(m,'S1','M',4); E2=fwd(m,'M','I',4); E3=fwd(m,'S1',"I'",4); E4=fwd(m,"M'",'S2',4)
            w=fwd(m,'I','S1',60); w2=fwd(m,'I','S2',60); wp=bwd(m,'S2',"I'",60); wp2=bwd(m,'S1',"I'",60)
            res.append((E[-1],len(E)-1,E1[-1],E2[-1],E3[-1],E4[-1]))
            sh=lambda p:' '.join(walk(p)[k] if isinstance(walk(p)[k],str) else str(walk(p)[k]) for k in range(len(p)))
            if seed==0:
                print('l',l,'eta',eta); print(' E',sh(E),'| E1',sh(E1),'| E2',sh(E2),'| E3',sh(E3),'| E4',sh(E4))
                print('  w ',sh(w)[:260]); print('  w2',sh(w2)[:160]); print("  w' (backwards)",[q[0][1] if isinstance(q[0],tuple) else q for q in wp][:30]); print("  w'2 (backwards)",[q[0][1] if isinstance(q[0],tuple) else q for q in wp2][:16])
        print(' ends:',set((str(r[0]),r[1],str(r[2]),str(r[3]),str(r[4]),str(r[5])) for r in res))
