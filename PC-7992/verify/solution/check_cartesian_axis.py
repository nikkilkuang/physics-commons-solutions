"""Third-jet and wave tests directly on the two 5D rotation axes in Kerr-Schild coordinates."""
from itertools import product, combinations_with_replacement
from math import prod, factorial
import numpy as np
import sympy as sp
from sympy.polys.rings import ring
import check_curvature_space as jet

prime=jet.p
R,*dx=ring('x1,x2,x3,x4',sp.GF(prime))
zero,one=R.zero,R.one
eta=[-1,1,1,1,1]
ids=range(5)
spatial=range(1,5)


def cut(z,n=4):
    return R.from_dict({a:v for a,v in z.items() if sum(a)<=n})


def inv(z):
    a=z.get((0,0,0,0),R.domain.zero)
    assert a
    u=one-z/a
    acc=one
    for _ in range(4):
        acc=one+cut(acc*u)
    return acc/a


def derivative(z,i):
    return z.diff(dx[i-1]) if i else zero


def geometry(axis,a=2,b=1,mass=12,r0=4):
    origin=([r0,a,0,0] if axis==1 else [0,0,r0,b])
    X=[v+d for v,d in zip(origin,dx)]
    radii=[X[0]**2+X[1]**2,X[2]**2+X[3]**2]
    B=a*a+b*b-sum(radii,zero)
    C=a*a*b*b-b*b*radii[0]-a*a*radii[1]
    z=R(r0*r0)
    for _ in range(3):
        z=cut(z-cut((z*z+B*z+C)*inv(2*z+B)))
    assert not cut(z*z+B*z+C)
    r=R(r0)
    for _ in range(3):r=cut((r+cut(z*inv(r)))/2)
    assert not cut(r*r-z)
    N=[]
    for i,spin in enumerate([a,b]):
        x,y=X[2*i:2*i+2]
        den=inv(z+spin*spin)
        N.extend([cut((r*x+spin*y)*den),cut((r*y-spin*x)*den)])
    assert not cut(sum((v*v for v in N),zero)-one)
    ns=[cut(radii[i]*inv(z+spin*spin)) for i,spin in enumerate([a,b])]
    sigma=z+b*b*ns[0]+a*a*ns[1]
    H=cut(mass*inv(sigma))
    l=[one,*N]
    g=[[cut(eta[i]*int(i==j)*one+H*l[i]*l[j]) for j in ids] for i in ids]
    gi=[[cut(eta[i]*int(i==j)*one-H*eta[i]*eta[j]*l[i]*l[j]) for j in ids] for i in ids]
    params=[]
    for da,db,dm in ((1,0,0),(0,1,0),(0,0,1)):
        dB=2*a*da+2*b*db
        dC=2*a*b*b*da+2*b*a*a*db-2*b*db*radii[0]-2*a*da*radii[1]
        dz=-cut((dB*z+dC)*inv(2*z+B))
        dr=cut(dz*inv(2*r))
        dN=[]; dns=[]
        for i,(spin,ds) in enumerate(((a,da),(b,db))):
            x,y=X[2*i:2*i+2]
            den=inv(z+spin*spin)
            change=dz+2*spin*ds
            dN.extend([cut((dr*x+ds*y-N[2*i]*change)*den),
                       cut((dr*y-ds*x-N[2*i+1]*change)*den)])
            dns.append(-cut(ns[i]*change*den))
        dsigma=dz+2*b*db*ns[0]+2*a*da*ns[1]+b*b*dns[0]+a*a*dns[1]
        dH=cut((dm-H*dsigma)*inv(sigma))
        dl=[zero,*dN]
        params.append([[cut(dH*l[i]*l[j]+H*(dl[i]*l[j]+l[i]*dl[j])) for j in ids] for i in ids])
    lo=[[[cut((derivative(g[b][e],a)+derivative(g[a][e],b)-derivative(g[a][b],e))/2,3)
          for e in ids] for b in ids] for a in ids]
    G=[[[cut(sum((gi[e][f]*lo[a][b][f] for f in ids),zero),3) for b in ids] for a in ids] for e in ids]
    Riem={}
    for a,b,c,d in product(ids,repeat=4):
        sign,n=jet.index(a,b,c,d)
        if not sign:
            Riem[a,b,c,d]=zero
            continue
        key=jet.slots[n][0]+jet.slots[n][1]
        if key not in Riem:
            i,j,k,m=key
            def d2(x,y,z,w):return derivative(derivative(g[x][y],z),w)
            linear=(d2(i,m,j,k)+d2(j,k,i,m)-d2(i,k,j,m)-d2(j,m,i,k))/2
            q=sum((lo[i][m][e]*G[e][j][k]-lo[i][k][e]*G[e][j][m] for e in ids),zero)
            Riem[key]=cut(linear+q,2)
        Riem[a,b,c,d]=sign*Riem[key]
    F=[[derivative(g[0][j],i)-derivative(g[0][i],j) for j in ids] for i in ids]
    tangent=[]
    for u,v in jet.pairs:
        form=np.zeros((5,5),dtype=int)
        form[u,v],form[v,u]=1,-1
        fgi=[[cut(sum((F[e][i]*gi[e][j] for e in ids),zero),2) for j in ids] for i in ids]
        S=[[cut(sum((fgi[i][e]*int(form[e,j])+int(form[e,i])*fgi[j][e] for e in ids),zero),2)
            for j in ids] for i in ids]
        scalar=cut(sum((gi[i][j]*S[j][i] for i in ids for j in ids),zero),2)
        col=[]
        for (a,b),(c,d) in jet.slots:
            core=2*(F[a][b]*int(form[c,d])+int(form[a,b])*F[c][d])
            core+=F[a][c]*int(form[b,d])+int(form[a,c])*F[b][d]
            core-=F[a][d]*int(form[b,c])+int(form[a,d])*F[b][c]
            trace=g[a][c]*S[b][d]-g[a][d]*S[b][c]-g[b][c]*S[a][d]+g[b][d]*S[a][c]
            col.append(cut(4*(core-trace)+scalar*(g[a][c]*g[b][d]-g[a][d]*g[b][c]),2))
        tangent.append(col)
    return g,gi,G,Riem,tangent,params


def packs(z,v):
    out=np.zeros(6,dtype='int64')
    for a,c in z.items():
        n=sum(a)
        if n>2:continue
        out[(0,1,3)[n]]+=int(c)*prod(int(x)**int(y) for x,y in zip(v,a))
    return out%prime


def shift(mat,i):
    out=np.zeros_like(mat)
    for m,alpha in enumerate(jet.mon):
        if sum(alpha)<4:out[:,jet.ai[tuple(alpha+jet.unit[i])]]+=mat[:,m]
    return out%prime


def gaugemap(g,params):
    arrays=[np.array(a,dtype=int) for a in jet.mon]
    out=np.zeros((840,633),dtype='int64')
    def coef(z,al):
        return int(z.get(tuple(al[1:]),0)) if al[0]==0 and min(al)>=0 else 0
    for j,al in enumerate(arrays):
        if sum(al)>3:break
        fac=prod(factorial(a) for a in al)
        for k,be in enumerate(arrays):
            df=al-be
            if min(df)<-1:continue
            for n,(a,b) in enumerate(jet.metric_slots):
                for i in ids:
                    z=(df[i]+1)*coef(g[a][b],df+jet.unit[i]) if min(df)>=0 else 0
                    if be[a]:z+=be[a]*coef(g[i][b],df+jet.unit[a])
                    if be[b]:z+=be[b]*coef(g[a][i],df+jet.unit[b])
                    out[15*j+n,5*k+i]=fac*z%prime
        for n,(a,b) in enumerate(jet.metric_slots):
            out[15*j+n,-3:]=[fac*coef(h[a][b],al)%prime for h in params]
    return out


def observable_coefficients(gi,G,Riem,tangent):
    idir=np.eye(4,dtype=int)
    paths={(i,):idir[i-1] for i in spatial}
    paths.update({(i,j):idir[i-1]+idir[j-1] for i in spatial for j in spatial if i<j})
    field={}
    for key,v in paths.items():
        I=np.moveaxis(np.array([[packs(z,v) for z in row] for row in gi]),-1,0)
        gamma=np.moveaxis(np.array([[[packs(z,v) for z in row] for row in m] for m in G]),-1,0)
        R0={ix:packs(z,v) for ix,z in Riem.items()}
        Phi=np.moveaxis(np.array([[packs(z,v) for z in col] for col in tangent]),-1,0).transpose(0,2,1)
        W,ric=jet.raw_symbols(I,gamma,R0)
        used,_=jet.pivots(jet.weyl_coordinates(I))
        C=jet.annihilator(Phi[:,used,:])
        assert C.shape[1]==25
        q=jet.mm(C,W[:,used].reshape(6,35,-1)).reshape(6,25,len(jet.mon),15)
        field[key]=np.concatenate((ric,q),axis=1)
    return I,field


def verify(axis):
    g,gi,G,Riem,tangent,params=geometry(axis)
    I,field=observable_coefficients(gi,G,Riem,tangent)
    u=field[1,][0]
    first=[np.zeros_like(u)]+[field[i,][1] for i in spatial]
    old=np.vstack((u.reshape(40,-1),*((first[i]+shift(u,i)).reshape(40,-1) for i in ids)))%prime
    rows,cols=jet.pivots(old[:,:840])
    assert len(rows)==210
    assert np.array_equal(old[rows][:,cols]@jet.invert(old[rows][:,cols])%prime,np.eye(210,dtype='int64'))
    gp=gaugemap(g,params)
    assert not np.any(old[:,:840]@gp%prime)
    gauge_rank=len(jet.pivots(gp[:,:630])[0])
    allrank=len(jet.pivots(gp)[0])
    eq=[];wave=np.zeros_like(u[15:])
    for i,j in combinations_with_replacement(ids,2):
        if i==0:sec=np.zeros_like(u)
        elif i==j:sec=2*field[i,][3]
        else:sec=field[i,j][3]-field[i,][3]-field[j,][3]
        second=(sec+shift(first[i],j)+shift(first[j],i)+shift(shift(u,i),j))%prime
        eq.append(second[:15].reshape(15,-1))
        wave+=(1+int(i!=j))*I[0,i,j]*second[15:]
    old=np.vstack((old,*eq))%prime
    rr,cc=jet.pivots(old)
    assert len(rr)==410
    wave=wave.reshape(25,-1)%prime
    coeff=wave[:,cc]@jet.invert(old[rr][:,cc])%prime
    assert not np.any((coeff@old[rr]-wave)%prime)
    print(f'Cartesian rotation axis {axis}: gauge rank {gauge_rank}, with parameter jets {allrank}; measured+Ricci third-jet rank 210; all 25 wave rows reduce to the 410 old rows modulo {prime}.')


if __name__=='__main__':
    for rotation_axis in (1,2):
        verify(rotation_axis)
