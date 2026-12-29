# item 2/1f: E' on the next refinement (own evaluation with exact d log b); Picard steps of the program, at most 45 s
import sys, time, numpy as np; sys.path.insert(0,'/workspace/section11/checks/coupled_system'); sys.dont_write_bytecode=True
import geom as G, solve as S, refine_tests as RT
t0=time.time(); s=S.Dom('/tmp/refQ_round8/w1/h0.17_s5_T2_m1.npz'); d=np.load('/tmp/refQ_round8/w1/h0.17_s5_T2_sol1.npz'); par=S.params(T=2.0); Ep=float(d['Ep'])
p,t,(f,rho)=RT.refine(s.p,s.t,[d['f'],d['rho']]); np.savez('/tmp/refQ_round8/w1/m2.npz',p=p,t=t); s=S.Dom('/tmp/refQ_round8/w1/m2.npz'); f[s.sig]=2.0
it=0
while time.time()-t0<44:
    fn,rn,logN,ww,A,S2=S.step(s,par,f,rho,Ep,2.0,0.0); df,dr=np.abs(fn-f).max(),np.abs(rn-rho)[s.inn].max(); f+=.6*(fn-f); rho+=.6*(rn-rho); Ep=S.Eprime(s,par,rho,A); it+=1
np.savez('/tmp/refQ_round8/w1/sol2.npz',f=f,rho=rho,logN=logN,Ep=Ep); print('nodes',s.n,'steps',it,'increments %.1e %.1e'%(df,dr),"E' of the program %.2f"%Ep,'time %.0f'%(time.time()-t0))
