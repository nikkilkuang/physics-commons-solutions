# (A1),(A2), sigma and grad H^(a) for n-gons and Platonic solids by enumeration; own code
import numpy as np, itertools
gr=(1+5**.5)/2
cyc=lambda v:[v,(v[1],v[2],v[0]),(v[2],v[0],v[1])]
SOL={'tetra':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],'octa':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
 'cube':list(itertools.product((1,-1),repeat=3)),'icosa':[w for a in (1,-1) for b in (1,-1) for w in cyc((0,a,b*gr))],
 'dodeca':list(itertools.product((1,-1),repeat=3))+[w for a in (1,-1) for b in (1,-1) for w in cyc((0,a/gr,b*gr))]}
def rot(ax,t):
    ax=np.array(ax,float)/np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def gen(gs):
    G=[np.eye(3)]; 
    i=0
    while i<len(G):
        for g in gs:
            h=G[i]@g
            if not any(np.allclose(h,k,atol=1e-9) for k in G): G.append(h)
        i+=1
        assert len(G)<400
    return G
def symrot(P):
    # all rotations preserving P: map two independent vertices to ordered pairs
    P=np.array(P); a=P[0]; b=next(q for q in P if abs(abs(a@q)-1)>1e-6)
    F=lambda a,b:np.stack([a,b,np.cross(a,b)],1)
    out=[]
    for x in P:
        for y in P:
            if abs(x@y-a@b)<1e-9:
                g=F(x,y)@np.linalg.inv(F(a,b))
                if np.allclose(g@g.T,np.eye(3),atol=1e-8) and all(np.min(np.linalg.norm(P-g@q,axis=1))<1e-8 for q in P): out.append(g)
    return out
def check(name,P,G):
    P=np.array(P,float); P/=np.linalg.norm(P,axis=1)[:,None]; n=len(P)
    inv=all(np.min(np.linalg.norm(P-g@q,axis=1))<1e-8 for g in G for q in P)
    orb={int(np.argmin(np.linalg.norm(P-g@P[0],axis=1))) for g in G}
    fx=[]
    for p in P:
        st=[g for g in G if np.allclose(g@p,p,atol=1e-8)]
        M=np.concatenate([g-np.eye(3) for g in st]); fx.append(3-np.linalg.matrix_rank(M,tol=1e-6))
    d=np.linalg.norm(P[:,None]-P[None],axis=2)+np.eye(n)*1e9
    sig=(1/(2*d)).sum(1); beta=d.min()/8
    # gradient of H^(a) at q_a (R=1): -sum (pa-pb)/(2|..|^3)
    gH=np.array([-sum((P[a]-P[b])/(2*d[a,b]**3) for b in range(n) if b!=a) for a in range(n)])
    par=np.abs(np.cross(gH,P)).max(); rad=np.abs((gH*P).sum(1)+sig/2).max()
    rk=np.linalg.matrix_rank(P-P[0],tol=1e-8)
    m2=(beta/4)**6*sig[0]**2; D2=(sig[0]*m2)**(1/3)
    print('%-8s |G|=%3d inv=%s transitive=%s dim Fix(G_p)=%s sigma=%.6f (spread %.1e) beta=%.4f |grad x p|=%.1e  rad err=%.1e  affine rank=%d  m_max=%.2e  R+2 beta D at m_max,s=2: %.4f'%(name,len(G),inv,len(orb)==n,set(fx),sig[0],np.ptp(sig),beta,par,rad,rk,m2,(2+2*beta)*D2))
for n in list(range(3,13))+[17,24,60]:
    P=[(np.cos(2*np.pi*j/n),np.sin(2*np.pi*j/n),0) for j in range(n)]
    check('%d-gon'%n,P,gen([rot((0,0,1),2*np.pi/n),rot((1,0,0),np.pi)]))
for k,P in SOL.items(): 
    P=np.array(P,float); P/=np.linalg.norm(P,axis=1)[:,None]
    check(k,P,symrot(P))
