# Independent model of run (a): three parabolas g1=0, g2=x^2-3x, g3=2x^2-10x+10, residues l=(3/2,1,17/10), nine monomials in y' (coefficients from sp_a.json).
import json
from j_ode import *
MON9=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
EDGE={"S1M":('S1','M',1),"S1I'":('S1',"I'",1),"S2I'":('S2',"I'",1),"MI":('M','I',2),"I'I":("I'",'I',2),"I'M'":("I'","M'",2),"IS1":('I','S1',3),"IS2":('I','S2',3),"M'S2":("M'",'S2',3)}
G=[(0,0,0),(0,-3,1),(10,-10,2)]
def g(i,x): a,b,c=G[i]; return a+b*x+c*x*x
def pmul(A,B):
    R={}
    for (a,b),c in A.items():
        for (d,e),f in B.items(): R[(a+d,b+e)]=R.get((a+d,b+e),0)+c*f
    return R
def base(l):
    f=[{(0,1):fmpq(1),(0,0):fmpq(-g_[0]),(1,0):fmpq(-g_[1]),(2,0):fmpq(-g_[2])} for g_ in G]; P={};Q={}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]; pr=pmul(f[j],f[k]); dg={(0,0):fmpq(G[i][1]),(1,0):fmpq(2*G[i][2])}
        for k_,v in pr.items(): P[k_]=P.get(k_,0)+l[i]*v
        for k_,v in pmul(dg,pr).items(): Q[k_]=Q.get(k_,0)+l[i]*v
    return P,Q
class ModelA:
    def __init__(s,l=(fmpq(3,2),fmpq(1),fmpq(17,10))):
        s.l=l; s.P0,s.Q0=base(l); r5=arb(5).sqrt(); s.xv={'M':arb(0),'S1':(5-r5)/2,'I':arb(2),"I'":arb(3),'S2':(5+r5)/2,"M'":arb(5)}
        s.par={'M':0,'S1':0,'I':1,"I'":0,'S2':0,"M'":1}; s.sec={}
        for e,(a,b,i) in EDGE.items():
            xm=((s.xv[a]+s.xv[b])/2).mid(); ym=g(i-1,xm); w=min([abs(g(k,xm)-ym) for k in range(3) if k!=i-1],key=lambda z:float(z))/2; s.sec[e]=(xm,(ym-w).mid(),(ym+w).mid())
    def field(s,p):
        Q={k:arb(v) for k,v in s.Q0.items()}
        for m,c in zip(MON9,p): Q[m]=Q.get(m,arb(0))+c
        s.F=Field(s.P0,Q); s.S={v:saddle(s.F,s.xv[v].mid(),g(s.par[v],s.xv[v]).mid()) for v in s.xv}; s.O=Orbit(s.F); return s
    def sepsec(s,e,kind):
        """position on section e of the outgoing separatrix of its start ('u') or of the incoming separatrix of its end ('s')"""
        a,b,_=EDGE[e]; d=1 if float(s.xv[b])>float(s.xv[a]) else -1
        if kind=='u': r=s.O.go(*separatrix(s.F,s.S[a],'u',d),1,{e:s.sec[e]})
        else: r=s.O.go(*separatrix(s.F,s.S[b],'s',-d),-1,{e:s.sec[e]})
        assert r[0]==e,(e,kind,r[:3]); return r[1]
    def follow(s,x,y,sg,n):
        out=[]
        for i in range(n):
            r=s.O.go(x,y,sg,s.sec); out.append((r[0],r[1]))
            if r[0] in('exit','max'): break
            x,y=s.sec[r[0]][0],r[1]
        return out
def mlog(z): z=abs(z); return -float(z.log()) if z>0 else float('inf')
