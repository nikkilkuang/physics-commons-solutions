# Independent combinatorial/metric model of section 4: arrows with sections, saddles with maps D(x)=C x^lambda.
# coordinate s>0 = left of the arrow; W^s(end) at s=0, W^u(start) at s=b[a].
import mpmath as mp, random, sys
mp.mp.dps=6000
A=['IS1','S1M','MI','JI','S1J','IS2','S2J','JN','NS2']   # J=I', N=M'
end={'IS1':'S1','S1M':'M','MI':'I','JI':'I','S1J':'J','IS2':'S2','S2J':'J','JN':'N','NS2':'S2'}
Lt={'IS1':'S1M','S1M':'MI','MI':'IS1','JI':'IS2','S1J':'JN','IS2':'S2J','S2J':'JI','JN':None,'NS2':None}
Rt={'IS1':'S1J','S1M':None,'MI':'IS2','JI':'IS1','S1J':'JI','IS2':None,'S2J':'JN','JN':'NS2','NS2':'S2J'}
linein={'IS1':3,'S1M':1,'MI':2,'JI':2,'S1J':1,'IS2':3,'S2J':1,'JN':2,'NS2':3}
# corners: (incoming arrow, 'L'/'R')
class Net:
    def __init__(s,l,delta,rng,Cmax=2.0,b=None):
        s.l=l
        # one exponent per saddle:  I: 2->3, S1: 3->1, M:1->2, J:1->2, S2:3->1, N:2->3
        lim={'I':(2,3),'S1':(3,1),'M':(1,2),'J':(1,2),'S2':(3,1),'N':(2,3)}
        s.lam={v:mp.mpf(l[i-1])/l[j-1]+mp.mpf(rng.uniform(-delta,delta)) for v,(i,j) in lim.items()}
        s.C={(a,t):mp.mpf(rng.uniform(1/Cmax,Cmax)) for a in A for t in 'LR'}
        s.b={a:mp.mpf(0) for a in A}
    def D(s,a,t,x): return s.C[(a,t)]*mp.power(x,s.lam[end[a]])
    def Dinv(s,a,t,y): return mp.power(y/s.C[(a,t)],1/s.lam[end[a]])
    def fwd(s,a,x):
        if x==0: return ('CONN',None)
        t='L' if x>0 else 'R'; n=(Lt if t=='L' else Rt)[a]
        if n is None: return ('OUT',None)
        d=s.D(a,t,abs(x)); return (n, s.b[n]+(d if x>0 else -d))
    def bwd(s,a,x):
        d=x-s.b[a]
        if d==0: return ('CONN',None)
        t='L' if d>0 else 'R'
        for p in A:
            if (Lt if t=='L' else Rt)[p]==a:
                y=s.Dinv(p,t,abs(d)); return (p, y if d>0 else -y)
        return ('OUT',None)
def setup_sigma(net,eta):
    l1,l2,l3=net.l; e=lambda q: mp.exp(-mp.mpf(eta)/q)
    x1=e(l1); x2=e(l2); y1=e(2*l2); z1=e(2*l1)
    b=net.b
    b['S2J']=x1
    b['JI']=-x2-net.D('S2J','L',x1)
    b['IS1']=net.D('JI','R',x2)
    b['S1M']=mp.mpf(0)
    b['MI']=-y1
    b['IS2']=net.D('MI','R',y1)
    b['S1J']=z1
    b['JN']=-net.D('S1J','L',z1)
    b['NS2']=mp.mpf(0)
    return dict(x1=x1,x2=x2,y1=y1,z1=z1)
def follow(net,a,x,n,fw=True):
    path=[(a,x)]
    for _ in range(n):
        a2,x2=(net.fwd if fw else net.bwd)(a,x)
        path.append((a2,x2))
        if a2 in('OUT','CONN'): break
        if abs(x2)<TINY: break
        a,x=a2,x2
        if abs(x)>1: path.append(('INT',x)); break
    return path
TINY=mp.mpf(10)**(-2500)
gamma=['S2J','JI','IS1','S1M','MI','IS2']; gammap=['S2J','JI','IS1','S1J','JN','NS2']
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    ntest=0; fails=[]
    while ntest<60:
        l=[rng.uniform(0.5,5) for _ in range(3)]
        if not (l[2]**2>1.3*l[0]*l[1] and l[0]**2>1.3*l[1]*l[2] and l[0]>1.3*l[1] and l[2]>1.3*l[1]): continue
        ntest+=1
        net=Net(l,0.002,rng); eta=60*max(l)
        setup_sigma(net,eta)
        # walks of E, E1.. : E from S2: start S2J at b
        def itin(a): 
            p=follow(net,a,net.b[a],12); return [q[0] for q in p]
        E=itin('S2J'); E1=[q[0] for q in follow(net,'S1M',mp.mpf(0),3)]
        E2=itin('MI'); E3=itin('S1J')
        ok = E[:3]==['S2J','JI','IS1'] 
        # check numerically closing (value at last section is 0 up to rounding)
        pE=follow(net,'S2J',net.b['S2J'],2); ok=ok and abs(pE[2][1])<mp.mpf(10)**(-5000)
        pE2=follow(net,'MI',net.b['MI'],1); ok=ok and pE2[1][0]=='IS2' and abs(pE2[1][1])<mp.mpf(10)**(-5000)
        pE3=follow(net,'S1J',net.b['S1J'],1); ok=ok and pE3[1][0]=='JN' and abs(pE3[1][1])<mp.mpf(10)**(-5000)
        # w : from I along IS1
        w=follow(net,'IS1',net.b['IS1'],22)
        seq=[q[0] for q in w]
        want=(['IS1','S1M','MI','IS2']+gamma*6)[:len(seq)]
        okw=(seq==want)
        # distance to E on S2J decreasing
        dist=[q[1]-net.b['S2J'] for q in w if q[0]=='S2J']
        okw=okw and all(dist[i]>0 for i in range(len(dist))) and all(dist[i+1]<dist[i] for i in range(len(dist)-1)) and len(dist)>=1
        w2=follow(net,'IS2',net.b['IS2'],60); s2=[q[0] for q in w2]
        okw2=all(q in ('IS2','S2J','JI','INT') for q in s2) and all(q[1]>0 for q in w2)
        # backward: incoming separatrices of I'=J : W^s(J) on S2J at s=0 and on S1J at s=0
        wp=follow(net,'S2J',mp.mpf(0),22,fw=False); sp_=[q[0] for q in wp]
        want=(['S2J','NS2','JN','S1J']+['IS1','JI','S2J','NS2','JN','S1J']*6)[:len(sp_)]
        okwp=(sp_==want)
        # distance to E on IS1: E at s=0; int gamma' = right side
        dist=[-q[1] for q in wp if q[0]=='IS1']
        okwp=okwp and all(t>0 for t in dist) and all(dist[i+1]<dist[i] for i in range(len(dist)-1)) and len(dist)>=1
        wp2=follow(net,'S1J',mp.mpf(0),60,fw=False); s2p=[q[0] for q in wp2]
        okwp2=all(q in ('S1J','IS1','JI','INT') for q in s2p)
        if not (ok and okw and okw2 and okwp and okwp2):
            fails.append((l,ok,okw,okw2,okwp,okwp2,seq[:12],s2[:12],sp_[:12],s2p[:12]))
    print("tests",ntest,"fails",len(fails))
    for f in fails[:5]: print(f)
