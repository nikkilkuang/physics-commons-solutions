# B5/B6 for *inputs*: f in C^2, invariant (function of w^3, |w|^2 on the slice), NOT constant on sigma, not zero on r=R; N in C^1.
import numpy as np, sys, time
import geom as G, solve as S, refine_tests as RT
def finput(p,amp=0.35,om=3.0):
    r=G.rr(p); base=1.2*(1-G.smooth((r-3)/12))+0.3
    osc=amp*(np.sin(om*p[:,1])*np.cos(0.8*p[:,0]**2/(1+0.3*p[:,0]**2)))
    d=np.maximum(G.de(p),1e-15); chi=1-G.smooth((d-0.3)/0.5); v=(p-G.E)      # near e: invariant C^2 function on the slice
    loc=1.55+0.8*d**(2/3)*0.5+0.4*v[:,0]-0.3*v[:,1]                            # |w|^2 and Re(c w^3)
    return (1-chi)*(base+osc)+chi*loc
def pert(p): return np.cos(5*p[:,1])*np.exp(-0.05*G.rr(p)**2)*G.smooth((G.de(p)-0.05)/0.5)
def Nin(p,par): # a C^1 coupling field equal to delta near the axis and far out
    return par.delta+1.2*G.smooth((G.b(p)-np.exp(-2*par.ja))/0.5)*(1-G.smooth((G.rr(p)-2.8)/2.4))*(1+0.3*np.sin(2*p[:,0]+p[:,1]))
def run(s,par,f):
    f=np.where(s.inn,f,0); Nc=Nin(s.c,par); A,g,S2,CS=S.Amat(s,f,Nc); return S.rhobar(s,A),A,CS
par=S.params(); res=[]
for m in sys.argv[1:]:
    s=S.Dom(m); f=finput(s.p); rho,A,CS=run(s,par,f); gn=RT.nodal_grad(s,rho); Da=(s.bn>=0.5*np.exp(-2*par.ja))&(s.rn<=G.R/2); em=np.exp(-G.mu(s.p)); ga=gn*em[:,None]
    # one sided conormal / normal derivative on sigma cap D_a, and oscillation of f there
    sg=s.sig&Da; c=np.where(G.d1(s.p[sg])[:,None]<1e-6,np.array([[0,G.Z1]]),np.array([[0,G.Z2]])); nu=s.p[sg]-c; nu/=np.hypot(nu[:,0],nu[:,1])[:,None]; dn=(gn[sg]*nu).sum(1); dtg=gn[sg][:,0]*(-nu[:,1])+gn[sg][:,1]*nu[:,0]
    # Hoelder-1/2 quotient of the recovered gradient along edges inside D_a (slice metric)
    e=np.unique(np.sort(np.vstack([s.t[:,[0,1]],s.t[:,[1,2]],s.t[:,[2,0]]]),axis=1),axis=0); e=e[Da[e].all(1)]
    far=(G.de(s.p[e]).min(1)>0.15) if False else (np.minimum(G.de(s.p[e[:,0]]),G.de(s.p[e[:,1]]))>0.15); L=np.hypot(*(s.p[e[:,0]]-s.p[e[:,1]]).T); hq=(np.hypot(*(gn[e[:,0]]-gn[e[:,1]]).T)/np.sqrt(L))[far].max()
    print('nodes %6d: max C_S=%.2f  osc f on Sigma=%.2f  0<=rho<=%.4f R  sup_Da|grad rho|_q=%.4f  Hoelder-1/2 quotient=%.3f  on sigma: max|d_nu rho|=%.3f, max|d_tau rho|=%.3f  |grad rho|_q at e=%.4f'%(s.n,CS.max(),np.ptp(f[s.sig]),rho[s.inn].max()/G.R,np.hypot(ga[Da,0],ga[Da,1]).max(),hq,np.abs(dn).max(),np.abs(dtg).max(),np.hypot(*ga[np.argmin(G.de(s.p))])))
    for n in (4,8,16,32,64):
        rn,_,_=run(s,par,f+pert(s.p)/n); g2=RT.nodal_grad(s,rn-rho)*em[:,None]; print('     f_n=f+pert/%d: sup_Da|rho_n-rho|=%.3e  sup_Da|grad(rho_n-rho)|=%.3e   times n: %.3f'%(n,np.abs(rn-rho)[Da].max(),np.hypot(g2[Da,0],g2[Da,1]).max(),n*np.hypot(g2[Da,0],g2[Da,1]).max()))
    res.append((s,gn,Da))
for (a,ga_,Da),(b_,gb,_) in zip(res[:-1],res[1:]):
    n=a.n; k=Da&(G.de(a.p)>0.15); same=np.hypot(*(a.p-b_.p[:n]).T)<1e-9; k&=same; d=np.hypot(*(ga_-gb[:n]).T)
    print('gradient difference between meshes at the common nodes of D_a: max %.4f, on sigma max %.4f, median %.5f'%(d[k].max(),d[k&a.sig].max(),np.median(d[k])))
    q=np.quantile(d[k],[.9,.99,.999]); idx=np.where(k)[0][np.argsort(-d[k])[:6]]; print('   quantiles 90/99/99.9%%: %.4f %.4f %.4f'%tuple(q))
    for i in idx: print('   worst: (%.3f,%.3f) diff %.4f  dist to e %.3f, to Gamma_c %.3f, to Sigma %.3f, b=%.3f, r=%.2f, local h=%.3f'%(*a.p[i],d[i],G.de(a.p[i:i+1])[0],G.dc(a.p[i:i+1])[0],min(G.d1(a.p[i:i+1])[0],G.d2(a.p[i:i+1])[0]),a.bn[i],a.rn[i],np.sqrt(a.a[(a.t==i).any(1)].mean())))
