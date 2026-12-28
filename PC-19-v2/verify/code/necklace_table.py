"""R4 table: q-bead necklace branch from the exact ring family (M=8), followed to its first minimum in M; two resolutions; independent check at the minimum.
usage: necklace_table.py q OUT.json [levels, default 0,1]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, json, time, pickle
_a=sys.argv; sys.argv=['x']
from dd_branch import *
from ring_modes import Ring
from ring_modes1d import Bead
from bead_branch import cK
import verify_full as vf
sys.argv=_a
if __name__=='__main__':
    q=int(sys.argv[1]); out=sys.argv[2]; t0=time.time(); c0,sm=cK(q); print('q',q,'zero mode at ring amplitude c=%.6f phi_ring=%.6f smin %.1e'%(c0,-2*c0,sm),flush=True); R=Ring(c0); res=dict(q=q,phi_ring=-2*c0,smin=float(sm),branch={},minimum={})
    for lev in ([int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else (0,1)):
        D=DD(q,**layout(-0.4,8.,lev,q)); G,(L,psi,g,dg,r)=D.geom(D.S,D.C); ph,A,B=R.fields(L); Z=G[0]; w=D.w[:,None]; c=np.zeros((3,D.nb)); bump=(1/np.cosh(L))**q*np.cos(psi)
        for i,(a,b) in enumerate(D.idx):
            u,v=D.off[i],D.off[i+1]; M0=D.M[0][a:b,u:v]*w[a:b]; f=lambda x: x[a:b]*D.w[a:b]; c[0,u:v]=qrp(M0,f(B),1e-10); c[1,u:v]=qrp(M0,f(ph),1e-10); c[2,u:v]=qrp(M0*(Z[a:b]**2)[:,None],f(A-B),1e-10)
        c=c.ravel(); d=0.03; r1,r2=D.row(np.inf,0,1),D.row(-np.inf,0,1); cb=np.zeros(3*D.nb)
        for i,(a,b) in enumerate(D.idx): u,v=D.off[i],D.off[i+1]; cb[D.nb+u:D.nb+v]=qrp(D.M[0][a:b,u:v]*w[a:b],bump[a:b]*D.w[a:b],1e-10)
        D1,c1,M,H,ok=newtonD(D,c-0.5*d*cb,8.0,[r2-r1],[d],maxit=12); phi=float(r1@c1); print(' lev',lev,'first point',ok,'res %.1e'%H[-1],'M %.6f phi_T1 %.4f'%(M,phi),flush=True)
        ev=lambda S,C:D1.at(c1,S,C); hist=[]; p1=None; cur=(phi,M,ev); st=0.04; past=0
        while time.time()-t0<1500 and past<3:
            p=cur[0]-st; e=cur[2] if p1 is None else (lambda ea,eb,s:(lambda S,C:(1+s)*eb(S,C)-s*ea(S,C)))(p1[2],cur[2],(p-cur[0])/(cur[0]-p1[0])); Mg=cur[1] if p1 is None else cur[1]+(p-cur[0])/(cur[0]-p1[0])*(cur[1]-p1[1])
            D2,c2,M2,h,ok=solve_at(q,p,Mg,e,lev)
            if not ok or h[-1]>1e-3:
                st/=2; print('  retry',p,h[-1],flush=True)
                if st<0.004: break
                continue
            p1,cur=cur,(p,M2,(lambda D,c:(lambda S,C:D.at(c,S,C)))(D2,c2)); hist.append((p,float(M2),float(D2.row(-np.inf,0,1)@c2),float(D2.row(0.,1e-9,1)@c2),float(h[-1]))); st=min(st*1.25,0.09); past+=len(hist)>1 and hist[-1][1]>hist[-2][1]
            print('  lev %d phi_T1 %.4f M %.7f phi_T2 %.4f phi_O %.4f res %.1e t %.0f'%(lev,*hist[-1],time.time()-t0),flush=True)
        res['branch'][lev]=hist; i=int(np.argmin([x[1] for x in hist])); X=np.array(hist[max(0,i-2):i+3]); pf=np.polyfit(X[:,0]-X[:,0].mean(),X[:,1],min(3,len(X)-1)); xs=np.linspace(X[0,0],X[-1,0],4001); v=np.polyval(pf,xs-X[:,0].mean()); j=int(np.argmin(v)); pm,Mm=float(xs[j]),float(v[j])
        res['minimum'][lev]=dict(phi=pm,M=Mm)
        # state at the minimum, started from the closest stored evaluator
        e=cur[2]; pcur=cur[0]
        while abs(pcur-pm)>1e-12:
            pn=pcur+np.clip(pm-pcur,-0.12,0.12); D3,c3,M3,h,ok=solve_at(q,pn,Mm,e,lev); e=(lambda D,c:(lambda S,C:D.at(c,S,C)))(D3,c3); pcur=pn
        chk=vf.check(D3,c3,M3,300,4e-3); E=D3.M[0]@c3[2*D3.nb:]; res['minimum'][lev].update(M_state=float(M3),res=float(h[-1]),full_ricci_max=float(chk[0].max()),full_ricci_median=float(np.median(chk[0])),Z2E=float(np.abs(D3.G[0]**2*E).max())); print(' lev %d MINIMUM phi %.4f M %.7f (state %.7f) res %.1e full-Ricci check max %.1e median %.1e Z2E %.2e'%(lev,pm,Mm,M3,h[-1],chk[0].max(),np.median(chk[0]),res['minimum'][lev]['Z2E']),flush=True)
        pickle.dump(dict(K=float(q),c=c3,M=float(M3),phi=pm,spec=D3.spec),open('../data/necklace_q%d_lev%d_min.pkl'%(q,lev),'wb')); json.dump(res,open(out,'w'),indent=0)
