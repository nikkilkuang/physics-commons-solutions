"""STEP X12 (rigorous).  The periodic function of the peak curvature law (9.3) is not constant.  For two phase cells k (all S0 in 2 pi[k,k+1]/256) the orbit through Y(+A1,S0) is followed as
in fate.py (same enclosures, majorants and tubes), and in every time step the exact |h_r(u,0)|=|H_eta/q|(t,0)/sigma~(t) is enclosed.  Unit of length: sigma~(t=0)=1; for t>=0 sigma~=e^{-mu t},
for t<0 sigma~(t)>=e^{-mu t} because B kappa_1>0.  With P=sup_u|h_r(u,0)|:   max over the steps of the lower bounds <= P <= max(all upper bounds, bound for t<-2pi, bound after the last cone
(dispersal.py)).   varpi~(ln A1-nu S0)=-ln P+ln sigma~_0(S0)-gamma ln A1+gamma nu S0 (scale: modulation.py, amplitude +A1).
usage: modulation_peak.py mA.npz resA.json correction.json fate_past.npz mNpos.npz mNpos_res.json fate_pos.pkl dispersal.json out.json k_max k_min"""
import sys,os,json,pickle,time; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,fate,modulation as M; from fate import *; from multiprocessing import Pool
def bounds(en,XE,f_):
    """interval of |H_eta|/q at eta=0 over the step, for the exact solution; f_: factor"""
    z,q=en['Z'],en['q']; zl,zh=z.lo[0]-XE[2][0],z.hi[0]+XE[2][0]; ql,qh=q.lo[0]-XE[0][0],q.hi[0]+XE[0][0]; assert ql>0; a=0. if zl<=0<=zh else min(abs(zl),abs(zh)); return a/qh*f_[0]*(1-1e-10),max(abs(zl),abs(zh))/ql*f_[1]*(1+1e-10)
def trace(k):
    A,w0,N=fate.G['A'],fate.G['w0'],fate.G['Np']; mu=A.mu; t0=time.time(); W,_,Dp=fate.G['past'][k]; e=np.linspace(0,B0,W.shape[1]+1); h=A.de; out=[]; i1=np.where((A.E[1:]>=1-1e-9)&(A.E[:-1]<=1+1e-9))[0]
    for j in range(A.G):                                                                    # stage A, t in [-2pi,0]
        A0,A1_=[A.A1*np.exp(A.nu*(-2*np.pi+i*h)) for i in(j,j+1)]; en=A.enclose(k+j,(A0,A1_)); e,W,e1=move(e,W,mu*h,w0); W,XE,Dp,K=step(en,W,Dp,e,e1,A.E,mu*h,mu,h,A.epsA(k+j)*(A1_/A.A1)**2,True); e=e1; assert K.Bk.lo[i1].min()>0; t1=-2*np.pi+(j+1)*h; out.append((t1-h,t1,0.,bounds(en,XE,(0.,np.exp(mu*min(t1,0.))))[1]))
        if np.diff(e).max()>1.3*w0: e,W=remesh(e,W,w0)
    W=W+np.array([[fate.G['delta'][c]] for c in 'qHZ']); lo,hi=k/A.G,(k+1)/A.G; hf,ns0,nN=.5,1,400; w1=B0/nN*1.05; hN=A.de*hf; e,W=remesh(e,W,w1); Dp=np.full(nN,Dp.max())
    for ib in N.chain(lo,hi):                                                               # stage N (as fate.stageN)
        pn=N.panel(ib); R=pn['R']; W=W+np.array([[R['jump_q']],[R['jump_H']],[R['jump_z']]]); ns=max(int(np.ceil(pn['Lt']/hN)),ns0); h=pn['Lt']/ns; eps=np.array([R['eps_q'],R['eps_H'],R['eps_z']])
        for j in range(ns):
            en=N.enclose(pn,lo,hi,-1+2*j/ns,-1+2*(j+1)/ns); e,W,e1=move(e,W,mu*h,w1); W,XE,Dp,K=step(en,W,Dp,e,e1,N.E,mu*h,mu,h,eps,False,ea=(R['e_g'],R['e_k'])); e=e1; a,b=pn['t0']+j*h,pn['t0']+(j+1)*h; out.append((a,b,*bounds(en,XE,(np.exp(mu*a),np.exp(mu*b)))))
            if np.diff(e).max()>1.3*w1: e,W=remesh(e,W,w1)
    o=np.array(out); return k,float(o[:,2].max()),float(o[:,3].max()),o[o[:,2].argmax(),:2].tolist(),float(o[o[:,1]<=1e-12,3].max()),float(o[-1,1]),time.time()-t0
if __name__=='__main__':
    a=sys.argv; J=json.load(open(a[3])); fate.G['corr']=np.array(J['corr']); fate.G['delta']=J['delta']; A=StageA(a[1],a[2],16,400); d=np.load(a[4]); assert (d['corr']==fate.G['corr']).all(); fate.G.update(A=A,past=[(d['W'][i],None,d['Dp'][i]) for i in range(len(d['W']))],w0=B0/400*1.05,Np=StageN(a[5],a[6],400))
    # t<-2pi: |A|<=A_c=A1/lambda_1, all phases
    rad=A.A1/float(np.exp(2*np.pi*A.nu)*(1-1e-12)); past=0.
    for g in range(A.G): en=A.enclose(g,(0.,0.),rad); past=max(past,bounds(en,[[1e-6],[1e-6],[1e-4]],(0.,1.))[1])          # tube radii T0 of fate.half_echo, checked there for all |A|<=A_c
    past*=float(np.exp(-2*np.pi*A.mu))*(1+1e-10)
    # after the last cone
    D=json.load(open(a[8])); assert D['ok']; F=pickle.load(open(a[7],'rb'))['res']; ks=[int(a[10]),int(a[11])]; later={}
    for v in F:
        if v['k'] in ks: later[v['k']]=max(later.get(v['k'],0.),D['Nm']/(D['kappa']*v['fin']['xb'][0])*np.exp(A.mu*v['t_end'])*(1+1e-12))
    sys.argv=a; M.init([a[0],a[1],a[2],a[3],a[7],a[5],a[6]]); M.G4['sg']=1.
    with Pool(2) as p: R=p.map(trace,ks,chunksize=1)
    out={}
    for k,lo,hi,tm,ha,te,sec in R:
        assert abs(te/2/np.pi-1.6)<1e-9; up=max(hi,past,later[k]); ls,e=M.lnsigma(k); c=ls-M.G4['gam']*(np.log(A.A1)-A.nu*2*np.pi*k/256); e+=1e-9; out[k]=(-np.log(up)+c-e,-np.log(lo)+c+e)
        print('k=%d: %.4f <= sup|h_r(u,0)| <= %.4f (peak in t/2pi=[%.4f,%.4f]); bounds for -2pi<t<0: %.2f, t<-2pi: %.2f, after the last cone: %.2f;  varpi~ in [%.5f,%.5f]   %.0fs'%(k,lo,up,tm[0]/2/np.pi,tm[1]/2/np.pi,ha,past,later[k],*out[k],sec),flush=True)
    dlt=out[ks[0]][0]-out[ks[1]][1]; print('max varpi~ - min varpi~ >= %.4f  %s'%(dlt,'OK: varpi~ is not constant' if dlt>0 else 'FAILS')); json.dump(dict(ok=bool(dlt>0),osc=float(dlt),k=ks,enclosures=[list(out[k]) for k in ks]),open(a[9],'w'),indent=1)
