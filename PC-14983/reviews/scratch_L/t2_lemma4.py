# R13: independent check of Lemma 4: positions from random explicit (S,G,d), then enumeration of theta graphs
import numpy as np, itertools, random
rng=np.random.default_rng(5)
def poly(cs,ls):
    G=np.zeros(3); H=np.zeros(3)
    for i in range(3):
        o=[cs[j] for j in range(3) if j!=i]
        q=np.array([1,-(o[0]+o[1]),o[0]*o[1]])
        G+=ls[i]*q; H+=2*cs[i]*ls[i]*q
    return G,H
def index_quad(P2,Q2,n=4000):
    th=np.linspace(0,2*np.pi,n+1); X=np.cos(th);Y=np.sin(th)
    f=lambda q:q[0]*X*X+q[1]*X*Y+q[2]*Y*Y
    a=np.unwrap(np.arctan2(f(Q2),f(P2))); return int(round((a[-1]-a[0])/(2*np.pi)))
stats={}
tables={}
bad=0; tried=0; good=0
for it in range(200000):
    cs=np.sort(rng.uniform(-2,2,3)); 
    if min(np.diff(cs))<0.2: continue
    ls=rng.uniform(0.3,4,3); d=10**rng.uniform(-2,0.3)
    G,H=poly(cs,ls)
    S=rng.normal(size=3)*10**rng.uniform(-1.5,1.0)
    tried+=1
    # quadratic parts at p,q in (x,y): z=x(x-d); near p z=-d x, y = -c d x ; P2=z^2 G(y/z)
    def quad(poly3,sg): # z=sg*d*x : z^2*(g0 (y/z)^2+g1 (y/z)+g2)=g0 y^2+g1 y z+g2 z^2
        g0,g1,g2=poly3; return np.array([g2*d*d,g1*sg*d,g0])  # x^2, xy, y^2
    Pp,Qp=quad(G,-1),quad(S,-1)
    Sq=S+d*H
    Pq,Qq=quad(G,1),quad(Sq,1)
    if index_quad(Pp,Qp)!=-2 or index_quad(Pq,Qq)!=-2: continue
    good+=1
    # invariant slopes m: Q2(1,m)-m P2(1,m)=0
    def slopes(P2,Q2):
        r=np.roots([-P2[2],Q2[2]-P2[1],Q2[1]-P2[0],Q2[0]]); 
        assert np.all(abs(r.imag)<1e-6), r
        return np.sort(r.real)
    mp_,mq=slopes(Pp,Qp),slopes(Pq,Qq)
    # name: at p c=-m/d, so rho_1<rho_2<rho_3 <-> m decreasing ; at q c=m/d
    seps={}
    for j in range(3):
        m=mp_[2-j]; v=lambda s:(s*1.0,s*m)
        xd=Pp[0]+Pp[1]*m+Pp[2]*m*m
        for s,nm in ((1,'R'),(-1,'L')):
            # outgoing iff xdot*s>0
            seps[('p',nm+str(j+1))]=(s,s*m,'out' if xd*s>0 else 'in')
        m=mq[j]; xd=Pq[0]+Pq[1]*m+Pq[2]*m*m
        for s,nm in ((1,'R'),(-1,'L')):
            seps[('q',nm+str(j+1))]=(s,s*m,'out' if xd*s>0 else 'in')
    xi=np.array([np.polyval(S,c)+d*c*np.polyval(G,c) for c in cs])
    for i in range(3):
        key=(i+1,int(np.sign(xi[i])))
        row={}
        for (pt,nm),(sx,sy,io) in seps.items():
            # h_i = y-c_i z, z ~ -d x at p, +d x at q
            h=sy-cs[i]*((-d if pt=='p' else d)*sx)
            row[(pt,nm)]=(io,'a' if h>0 else 'b')
        tables.setdefault(key,set()).add(tuple(sorted(row.items())))
    # cyclic orders
    for pt in 'pq':
        o=sorted([nm for (q,nm) in seps if q==pt],key=lambda nm:np.arctan2(seps[(pt,nm)][1],seps[(pt,nm)][0])%(2*np.pi))
        k=o.index('R1'); o=o[k:]+o[:k]
        stats.setdefault(pt,set()).add(tuple(o))
    if good>=4000: break
print('tried',tried,'index -2 at both points',good)
print('cyclic orders (ccw):',stats)
for key in sorted(tables): print(key,'number of different tables',len(tables[key]))
# enumeration
Nsurv=0; comb=0
order={'p':list(stats['p'])[0],'q':list(stats['q'])[0]}
for key in sorted(tables):
    T=dict(list(tables[key])[0]); sgn=key[1]
    surv=[]
    for ip in range(6):
        for iq in range(6):
            ap=[order['p'][(ip+k)%6] for k in range(3)]; aq=[order['q'][(iq+k)%6] for k in range(3)]
            for flip in (0,1):   # both pairings of the outer ones (planar one is the reversed one)
                bq=aq if flip==0 else aq[::-1]
                comb+=1
                okk=True
                for u,v in zip(ap,bq):
                    a=T[('p',u)]; b=T[('q',v)]
                    if a[0]==b[0]: okk=False; break
                    st,en=(a,b) if a[0]=='out' else (b,a)
                    if sgn>0 and st[1]=='a' and en[1]=='b': okk=False; break
                    if sgn<0 and st[1]=='b' and en[1]=='a': okk=False; break
                if okk: surv.append((ap,bq))
    print(key,'surviving',surv); Nsurv+=len(surv)
print('combinations',comb,'surviving',Nsurv)
for k in ((1,1),(2,1)):
    T=dict(list(tables[k])[0]); print(k,[ (nm,)+T[('p',nm)] for nm in ('R1','R2','R3','L1','L2','L3')],[ (nm,)+T[('q',nm)] for nm in ('R1','R2','R3','L1','L2','L3')])
