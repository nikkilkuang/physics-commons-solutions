# item 2: solve (S2) and the frozen form of (S1) once more with own assembly (7-point rule, metric inverse, exact b, mu; N from (4.3) at the quadrature points)
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
sys.argv=[sys.argv[0]]+sys.argv[1:]; exec(open('/tmp/refQ_round8/my/resid.py').read().split("n=len(p); r1=np.zeros(n)")[0])
n=len(p); gam=(p[:,0]<1e-7)|(np.abs(G.dc(p))<1e-7); sig=(np.abs(G.d1(p))<1e-7)|(np.abs(G.d2(p))<1e-7); rn=G.rr(p)
def assemble(f,rho,which):
    gf=np.einsum('eij,ei->ej',B,f[t]); gr=np.einsum('eij,ei->ej',B,rho[t]); K=np.zeros((len(t),3,3)); F=np.zeros((len(t),3))
    lN=np.log(Nfun(p,np.maximum(G.b(p),1e-12),rho/np.maximum(G.b(p),1e-12),Ep)); gl=np.einsum('eij,ei->ej',B,lN[t])
    for k in range(7):
        x=np.einsum('i,eij->ej',L[k],X); w=wq[k]*ar; b=np.maximum(G.b(x),1e-12); m2=np.exp(2*G.mu(x)); rh=rho[t]@L[k]; ff=np.where(inside[:,None],gf,0)
        N=np.where(inside,Nfun(x,b,rh/b,Ep),dl)
        if which=='rho':
            q=np.einsum('ei,ej->eij',ff,ff)*(N**2)[:,None,None]; q[:,0,0]+=m2; q[:,1,1]+=m2; Aq=np.linalg.inv(q)*np.sqrt(np.linalg.det(q))[:,None,None]; K+=np.einsum('eik,ekl,ejl,e->eij',B,Aq,B,w)
        else:
            S2=N**2*(ff**2).sum(1)/m2; C=np.sqrt(1+S2); W=np.sqrt(1+S2/c); kk=c/(c+S2); Kt=np.zeros(len(x)); nf=np.hypot(*ff.T)+1e-300
            for z,a in ((2.0,0.8),(-1.6,0.6)):
                vv=x-np.array([0,z]); rr=np.hypot(*vv.T); Kt+=(1/a+eps1/2)*(1-G.smooth((rr-a-0.1)/0.4))*(3*((ff*vv).sum(1)/nf/rr)**2-1)
            w=w*inside; K+=np.einsum('eik,ejk,e->eij',B,B,b*N/W*w)-np.einsum('i,ej,e->eij',L[k],np.einsum('ejk,ek->ej',B,gl),b*N/W*kk*w)+np.einsum('i,j,e->eij',L[k],L[k],b*m2*C/W*kap*w)
            F+=np.einsum('i,e->ei',L[k],b*m2*C/W*(1-kk)*Kt*w)
    I_=np.repeat(t,3,axis=1).ravel(); J_=np.tile(t,(1,3)).ravel(); FF=np.zeros(n); np.add.at(FF,t,F); return sp.csr_matrix((K.ravel(),(I_,J_)),shape=(n,n)),FF
def dsolve(K,F,mask,val):
    u=np.where(mask,val,0.0); fr=~mask; u[fr]=sla.splu(K[fr][:,fr].tocsc()).solve((F-K@u)[fr]); return u
def solve_rho(f,rho):
    K,F=assemble(f,rho,'rho'); ed=np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1); u,cn=np.unique(ed,axis=0,return_counts=True); e=u[cn==1]; e=e[(rn[e]>G.ROUT-1e-6).all(1)]; Le=np.hypot(*(p[e[:,0]]-p[e[:,1]]).T); R=G.ROUT
    K=K+sp.csr_matrix((np.r_[Le/3,Le/3,Le/6,Le/6]/R,(np.r_[e[:,0],e[:,1],e[:,0],e[:,1]],np.r_[e[:,0],e[:,1],e[:,1],e[:,0]])),shape=(n,n)); g=2*p[:,0]/R; np.add.at(F,e[:,0],Le*(g[e[:,0]]/3+g[e[:,1]]/6)); np.add.at(F,e[:,1],Le*(g[e[:,1]]/3+g[e[:,0]]/6)); return dsolve(K,F,gam,0.0)
def solve_f(f,rho):
    K,F=assemble(f,rho,'f'); used=np.zeros(n,bool); used[t[inside]]=True; return dsolve(K,F,sig|(rn>=G.R-1e-6)|~used,np.where(sig,T,0.0))
f0,r0=f.copy(),rho.copy(); F1,R1=f0,r0
import time; t0=time.time()
for it in range(int(sys.argv[4])):
    R_=solve_rho(F1,R1); Fn=solve_f(F1,R_); d=(np.abs(Fn-F1).max(),np.abs(R_-R1)[rn<G.R].max()); F1=F1+.6*(Fn-F1); R1=R1+.6*(R_-R1)
    if it in (0,5,15,30) or time.time()-t0>42: print('  step',it+1,'increments %.1e %.1e'%d,flush=True)
    if time.time()-t0>42 or sum(d)<1e-7: break
i=np.argmin(G.de(p)); print('nodes',n,'own discretization after',it+1,'steps (last increments %.1e %.1e)'%d); print('  max|f_own-f_prog| = %.2e, max|rho_own-rho_prog|/R on B_R = %.2e, Y(e): own %.4f, program %.4f; max rho/R own %.4f, program %.4f'%(np.abs(F1-f0).max(),np.abs(R1-r0)[rn<G.R].max()/G.R,R1[i]/G.b(p[i:i+1])[0],r0[i]/G.b(p[i:i+1])[0],R1[rn<=G.R+1e-6].max()/G.R,r0[rn<=G.R+1e-6].max()/G.R))
