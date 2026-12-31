# "Honest" planar skeleton model for Prop. 5: on every arrow one section with coordinate y (positive = left of the flow),
# u_a = trace of W^u(source), s_a = trace of W^s(target)=0.  Passing a saddle v from arrow a at y>0 : exit to the left out-arrow at
# u_b + K*y^lambda ;  y<0 : right out-arrow at u_b - K*|y|^lambda ;  K random for every corner, lambda = (l_in/l_out)(1+theta_v).
import mpmath as mp, random, sys, math, itertools
from walks_core import left_out,right_out,left_in,right_in
ARR=[('S1','M'),('M','I'),('S1',"I'"),('I','S2'),("I'","M'"),("M'",'S2'),('I','S1'),("I'",'I'),('S2',"I'")]
LIN={('S1','M'):0,('S1',"I'"):0,('S2',"I'"):0,('M','I'):1,("I'",'I'):1,("I'","M'"):1,('I','S1'):2,('I','S2'):2,("M'",'S2'):2}
INL={'I':1,'S1':2,'M':0,"I'":0,'S2':2,"M'":1}; OUTL={'I':2,'S1':0,'M':1,"I'":1,'S2':0,"M'":2}
def side(a,x):
    """+1 if from arrow a=(v,w) the out-arrow w->x is on the left"""
    v,w=a
    if left_out(w,v)==('out',x): return 1
    assert right_out(w,v)==('out',x); return -1
class Model:
    def __init__(s,l,theta,K,eta,kap):
        s.l=[mp.mpf(t) for t in l]
        s.lam={v:s.l[INL[v]]/s.l[OUTL[v]]*(1+mp.mpf(theta[v])) for v in INL}
        s.K=K   # dict (v,sideIn,inarrow)->K
        s.u={a:mp.mpf(0) for a in ARR}
        l1,l2,l3=s.l
        x1=mp.exp(-eta/l1);x2=mp.exp(-eta/l2);y1=mp.exp(-kap*eta/l2);z1=mp.exp(-kap*eta/l1)
        a=('S2',"I'"); sg=side(a,'I'); s.u[a]=sg*x1
        # E on I'->I : y_E = u + sg*D(x1) = side((I',I),S1)*x2
        yE=side(("I'",'I'),'S1')*x2
        s.u[("I'",'I')]=yE-sg*s.D(a,sg,x1)
        sg2=side(("I'",'I'),'S1'); s.u[('I','S1')]=-sg2*s.D(("I'",'I'),sg2,x2)
        sg3=side(('M','I'),'S2'); s.u[('M','I')]=sg3*y1; s.u[('I','S2')]=-sg3*s.D(('M','I'),sg3,y1)
        sg4=side(('S1',"I'"),"M'"); s.u[('S1',"I'")]=sg4*z1; s.u[("I'","M'")]=-sg4*s.D(('S1',"I'"),sg4,z1)
    def D(s,a,sg,x): return s.K[(a,sg)]*mp.power(x,s.lam[a[1]])
    def Dinv(s,a,sg,y): return mp.power(y/s.K[(a,sg)],1/s.lam[a[1]])
    def fwd(s,a,y):
        """returns (arrow,y) or (None, reason)"""
        w=a[1]
        if y==0: return ('hit',w)
        if y>0: o=left_out(w,a[0]); sg=1
        else: o=right_out(w,a[0]); sg=-1
        if o[1] is None: return ('free',w)
        b=(w,o[1]); return (b,s.u[b]+sg*s.D(a,sg,abs(y)))
    def bwd(s,b,y):
        v=b[0]; d=y-s.u[b]
        if d==0: return ('hit',v)
        if d>0: i=left_in(v,b[1]); sg=1
        else: i=right_in(v,b[1]); sg=-1
        if i[1] is None: return ('free',v)
        a=(i[1],v); return (a,sg*s.Dinv(a,sg,abs(d)))
    def orbit(s,a,y,n,dir=1):
        r=[(a,y)]
        for _ in range(n):
            t=s.fwd(a,y) if dir>0 else s.bwd(a,y)
            if t[0] in ('hit','free'): r.append(t); break
            a,y=t; r.append(t)
        return r
def rnd_K(rng,C): return {(a,sg):mp.mpf(math.exp(rng.uniform(-math.log(C),math.log(C)))) for a in ARR for sg in (1,-1)}
def check(m,turns=4,tol=mp.mpf(10)**(-30)):
    """returns dict of booleans for (S0),(S2),(S3)"""
    g=[('I','S1'),('S1','M'),('M','I'),('I','S2'),('S2',"I'"),("I'",'I')]        # cyclic route of gamma
    gp=[('S2',"I'"),("M'",'S2'),("I'","M'"),('S1',"I'"),('I','S1'),("I'",'I')]    # backwards route of gamma'
    res={}
    # (S0): connections
    def conn(a,y0,path,target):
        y=y0; cur=a
        for b in path[1:]:
            t=m.fwd(cur,y)
            if t[0]!=b: return False
            cur,y=t
        return abs(y)<tol*abs(m.u[path[-1]]) if m.u[path[-1]]!=0 else y==0
    res['E']=conn(('S2',"I'"),m.u[('S2',"I'")],[('S2',"I'"),("I'",'I'),('I','S1')],'S1')
    res['E2']=conn(('M','I'),m.u[('M','I')],[('M','I'),('I','S2')],'S2')
    res['E3']=conn(('S1',"I'"),m.u[('S1',"I'")],[('S1',"I'"),("I'","M'")],"M'")
    # w forwards
    o=m.orbit(('I','S1'),m.u[('I','S1')],6*turns)
    res['w']=all(o[k][0]==g[k%6] for k in range(len(o))) and len(o)==6*turns+1
    if res['w']:
        yE=m.fwd(('S2',"I'"),m.u[('S2',"I'")])  # E on I'->I
        d=[abs(o[k][1]-yE[1]) for k in range(5,len(o),6)]
        res['w_conv']=all(d[k+1]<d[k]/2 for k in range(len(d)-1)); res['dw']=[float(-mp.log(t)) for t in d]
    o=m.orbit(('I','S2'),m.u[('I','S2')],3)   # w2 : I->S2->I'->(I'->I) on the f23 side of W^s(I)
    res['w2']=[t[0] for t in o[:3]]==[('I','S2'),('S2',"I'"),("I'",'I')] and o[3][0]==('I','S2')
    # w' backwards from I' along S2->I'
    o=m.orbit(('S2',"I'"),mp.mpf(0),6*turns,-1)
    res["w'"]=all(o[k][0]==gp[k%6] for k in range(len(o))) and len(o)==6*turns+1
    if res["w'"]:
        yE=m.fwd(('S2',"I'"),m.u[('S2',"I'")]); d=[abs(o[k][1]-yE[1]) for k in range(5,len(o),6)]
        res["w'_conv"]=all(d[k+1]<d[k]/2 for k in range(len(d)-1))
    o=m.orbit(('S1',"I'"),mp.mpf(0),3,-1)
    res["w2'"]=[t[0] for t in o[:3]]==[('S1',"I'"),('I','S1'),("I'",'I')] and o[3][0]==('S1',"I'")
    return res
