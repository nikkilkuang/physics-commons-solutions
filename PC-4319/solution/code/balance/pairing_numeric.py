"""Numerical value of the obstruction integral  J(m,s) = int < Ein(gt)+3 gt , eta_a T_a >_gt Vt dmu  for the explicit glued
metric gt, compared with the predicted leading term -16 pi V_a M_a gamma, gamma = -R + sigma m/R^2.
Usage: python3 pairing_numeric.py CONFIG   (tri, square, pent, tetra, octa, cube, ico)"""
import sys, numpy as np, itertools
from jets import *
ld=np.longdouble
def config(name):
    g=(1+np.sqrt(ld(5)))/2
    if name in('tri','square','pent'):
        n={'tri':3,'square':4,'pent':5}[name]; P=[(np.cos(2*np.pi*k/n),np.sin(2*np.pi*k/n),0) for k in range(n)]
    elif name=='tetra': P=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    elif name=='octa': P=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    elif name=='cube': P=list(itertools.product((1,-1),repeat=3))
    elif name=='ico': P=[p for a in(1,-1) for b in(g,-g) for p in((0,a,b),(a,b,0),(b,0,a))]
    P=np.array(P,dtype=ld); return P/np.sqrt((P**2).sum(1))[:,None]
def setup(P,m,s,theta=ld(1)/2):
    n=len(P); sig=sum(1/(2*np.sqrt(((P[0]-P[b])**2).sum())) for b in range(1,n))
    R=(sig*m)**(ld(1)/3)*s; c=sig/R; mu=m
    for _ in range(200): mu=m*(1-R*R/4)*(1-mu*c)**3/(1+mu*c)     # fixes the surface gravity 1/(4m)
    return dict(P=P,m=m,s=s,R=R,c=c,mu=mu,sig=sig,r1=m**theta,mp=mu/(1-mu*c),mm=mu/(1+mu*c),V0=(1-R*R/4)/(1+R*R/4),Phi=1+R*R/4)
def metric(S,X):
    """jets of (N,u) of the glued metric and of the pure inner Schwarzschild metric about q_0; X = points"""
    x=Jet.coords(X); Q=S['P']*S['R']; r2=sum((xi*xi for xi in x),Jet.const(0,len(X)))
    Phi=1+r2*ld(.25); V0=(1-r2*ld(.25))/Phi
    H=Jet.const(0,len(X)); rho0=None
    for a,q in enumerate(Q):
        d=[x[i]-q[i] for i in range(3)]; rho=(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]).pow(ld(.5)); H=H+ld(.5)/rho
        if a==0: rho0=rho
    psi=1+S['mp']*H; ph=1-S['mm']*H
    No=V0*ph/psi; uo=psi*Phi.pow(-ld(.5))
    A=1/(1-S['mu']*S['c']); h=S['mu']*ld(.5)/rho0
    ui=A*S['Phi']**(-ld(.5))*(1+h); B=S['V0']*(1-S['mu']*S['c'])/(1+S['mu']*S['c']); Ni=B*(1-h)/(1+h)
    chi=smoothstep(rho0*(1/S['r1']))
    N=(chi*Ni*Ni+(1-chi)*No*No).pow(ld(.5)); u=(chi*ui.pow(4)+(1-chi)*uo.pow(4)).pow(ld(.25))
    return N,u,Ni,ui,rho0,A*A/S['Phi'],B
def J(S,nr=24,nth=16,nph=16):
    P=S['P']; e3=P[0]; t=np.array([0,0,1],dtype=ld) if abs(e3[2])<.9 else np.array([1,0,0],dtype=ld)
    e1=t-e3*(t@e3); e1/=np.sqrt(e1@e1); e2=np.cross(e3,e1)
    sep=min(np.sqrt(((P[0]-P[b])**2).sum()) for b in range(1,len(P)))*S['R']
    Rout=sep/2; r1=S['r1']; edges=[r1,1.25*r1,1.5*r1,1.75*r1,2*r1]
    k=max(1,int(np.ceil(np.log2(float(Rout/(4*r1)))))) if Rout>4*r1 else 1
    edges+=list(2*r1*(Rout/2/(2*r1))**(np.arange(1,k+1)/ld(k)))+[Rout*ld(.75),Rout]
    gx,gw=np.polynomial.legendre.leggauss(nr); tx,tw=np.polynomial.legendre.leggauss(nth); ph=2*np.pi*np.arange(nph)/nph
    ann=out=ld(0)
    for lo,hi in zip(edges[:-1],edges[1:]):
        rr=lo+(hi-lo)*(gx+1)/2; wr=(hi-lo)/2*gw
        RR,TT,PP=np.meshgrid(rr,tx.astype(ld),ph.astype(ld),indexing='ij'); W=(wr[:,None,None]*tw[None,:,None]*(2*np.pi/nph)*RR**2).ravel()
        st=np.sqrt(1-TT**2); Z=(RR*st*np.cos(PP))[...,None]*e1+(RR*st*np.sin(PP))[...,None]*e2+(RR*TT)[...,None]*e3
        X=(Z.reshape(-1,3)+P[0]*S['R']); N,u,Ni,ui,rho,a2,B=metric(S,X)
        Et,E=einstein(N,u)
        x=Jet.coords(X); z=sum(((x[i]-P[0][i]*S['R'])*e3[i] for i in range(3)),Jet.const(0,len(X)))
        M=S['mu']*a2; phi=a2*z*(1+S['mu']**2*ld(.25)/(rho*rho))              # harmonic function whose gradient is the translation
        Tt,T=hess4(phi,Ni,ui); eta=smoothstep(rho*(2/Rout)).f
        dens=(Et*Tt/N.f**4+np.einsum('nij,nij->n',E,T)/u.f**8)*N.f*u.f**6*eta*W
        if hi<=2*r1*(1+ld(1e-12)): ann+=dens.sum()
        else: out+=dens.sum()
    gam=-S['R']+S['sig']*S['m']/S['R']**2; pred=-16*ld(np.pi)*B*M*gam
    return ann,out,pred
if __name__=='__main__':
    for name in sys.argv[1:]:
        P=config(name); print(f'# {name}: n={len(P)}'); ok=True
        for m in(1e-6,1e-9,1e-12,1e-15):
            row=[]
            for s in(.5,.8,1.0,1.25,2.0):
                S=setup(P,ld(m),ld(s)); a,o,p=J(S); D=(S['sig']*S['m'])**(ld(1)/3)
                row.append((float((a+o)/(S['m']*D)),float(p/(S['m']*D)))); x,y=row[-1]
                ok&=abs(x-y)<=.5*m**(1/3)*(abs(y) if s!=1 else 16*np.pi)      # stronger than the relative error O(m^(1/6)) of Proposition 8.2
            print(f'm={m:.0e} r1/D={float(S["r1"]/D):.3f} | J/(mD) vs predicted: '+'  '.join(f'{x:+9.3f}/{y:+9.3f}' for x,y in row),flush=True)
        print('deviation at most 0.5 m^(1/3) of the predicted value (of 16 pi for s = 1):','OK' if ok else 'FAILED')
