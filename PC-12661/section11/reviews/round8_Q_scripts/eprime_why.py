# why does the program's E' (561) differ from the value with exact d log b (586)?  Vary (i) the gradient, (ii) the selection of the elements.
import sys, numpy as np
sys.path.insert(0,'/workspace/section11/checks/coupled_system'); sys.dont_write_bytecode=True
import geom as G
dl,ja=0.25,1.0
a1,b1,a2,b2=0.059715871789770,0.470142064105115,0.797426985353087,0.101286507323456
L=np.array([[1/3]*3,[a1,b1,b1],[b1,a1,b1],[b1,b1,a1],[a2,b2,b2],[b2,a2,b2],[b2,b2,a2]]); wq=np.array([0.225]+[0.132394152788506]*3+[0.125939180544827]*3)
def rot(v): return np.c_[-v[:,1],v[:,0]]
for mesh,sol in (('w1/h0.17_s5_T2_m0.npz','w1/h0.17_s5_T2_sol0.npz'),('w1/h0.17_s5_T2_m1.npz','w1/h0.17_s5_T2_sol1.npz'),('w1/m2.npz','w1/sol2.npz')):
    d=np.load('/tmp/refQ_round8/'+mesh); p,t=d['p'],d['t']; s=np.load('/tmp/refQ_round8/'+sol); f,rho,logN=s['f'],s['rho'],s['logN']
    X=p[t]; e1=X[:,1]-X[:,0]; e2=X[:,2]-X[:,0]; det=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; ar=det/2
    B=np.stack([rot(X[:,2]-X[:,1]),rot(X[:,0]-X[:,2]),rot(X[:,1]-X[:,0])],axis=1)/det[:,None,None]
    gf=np.einsum('eij,ei->ej',B,f[t]); gr=np.einsum('eij,ei->ej',B,rho[t]); c0=X.mean(1); ins=G.rr(c0)<G.R
    bn=np.maximum(G.b(p),1e-12); U=np.log(np.maximum(rho,1e-12)/bn); gU=np.einsum('eij,ei->ej',B,U[t]); bc=np.maximum(G.b(c0),1e-12)
    sel=(bn[t].min(1)>=0.5*np.exp(-2*ja))&(G.rr(c0)<G.R/2)&(rho[t].mean(1)/bc>dl/2)
    out=np.zeros((2,2)); lay=0.0
    for k in range(7):
        x=np.einsum('i,eij->ej',L[k],X); w=wq[k]*ar; b=np.maximum(G.b(x),1e-12); m2=np.exp(2*G.mu(x)); rh=rho[t]@L[k]; N=np.exp(logN[t]@L[k]); ff=np.where(ins[:,None],gf,0)
        S2=N**2*(ff**2).sum(1)/m2; C=np.sqrt(1+S2); A=C[:,None,None]*np.eye(2)-np.einsum('ei,ej->eij',ff,ff)*(N**2/m2/C)[:,None,None]
        h=1e-6; gb=np.stack([(G.b(x+[h,0])-G.b(x-[h,0]))/(2*h),(G.b(x+[0,h])-G.b(x-[0,h]))/(2*h)],axis=1); dU=gr/np.maximum(rh,1e-12)[:,None]-gb/b[:,None]
        ok=(b>=0.5*np.exp(-2*ja))&(np.hypot(*x.T)<G.R/2)&(rh/b>dl/2)
        for i,g in enumerate((gU,dU)):
            e=2*np.pi*rh*np.einsum('ei,eij,ej->e',g,A,g)*w
            out[i,0]+=e[sel].sum(); out[i,1]+=e[ok].sum()
    print('nodes %6d  E-prime:  P1 gradient of log(rho/b): elements of the program %.1f, exact region %.1f |  exact d log b: elements of the program %.1f, exact region %.1f'%(len(p),out[0,0],out[0,1],out[1,0],out[1,1]))
