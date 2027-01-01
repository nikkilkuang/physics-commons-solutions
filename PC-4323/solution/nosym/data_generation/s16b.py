"""As s16.py with a fast assembly (Fourier in the two angles).  Horizons with e=1 on S^3, charges mu=al*v1+be*v2, A odd in al, Gamma, gamma even in al; real coefficients."""
import os,sys,time
NT=int(os.environ.get('NT','6')); os.environ.setdefault('OPENBLAS_NUM_THREADS',str(NT))
import numpy as np, scipy.linalg as sl
from u1solver import Sector,family_vals,conn,residual,inv3
from kbreak import CF,COMB,REAL,outcx
import jres
EV=['Gam','g33','gp','g3W','g3B','gWW','gBB']; OD=['A3','AW','AB']; QF=dict(CF); FS=[f for f,q in CF]
OUT={}
for g in range(10):
    e=np.zeros((10,1)); e[g]=1; o=outcx(e)
    for f in o: OUT.setdefault(f,np.zeros(10,complex))[g]=complex(np.ravel(o[f])[0])
CO={f:np.zeros(10,complex) for f in FS}      # real field i = sum co*F_f
for i,rf in enumerate(REAL):
    for f,co in COMB[rf]: CO[f][i]=co
NJ=[13]*7+[4]*3
class S16:
    def __init__(B,lev,v1=(2,-1),v2=(0,2),Nx=None,N1=None,N2=None,bg=(1.0,1.0),ref='bg',ov=3.0):
        B.lev,B.v1,B.v2=lev,v1,v2; ch=[]
        for al in range(-lev,lev+1):
            for be in range(-lev,lev+1):
                mu=(v1[0]*al+v2[0]*be,v1[1]*al+v2[1]*be)
                if ((al,be)>(0,0) or (al,be)==(0,0)) and min(abs(mu[0]-q)+abs(mu[1]-q) for q in (0,1,-1,2,-2))<=lev: ch.append((al,be))
        ch.sort(key=lambda c:(c!=(0,0),c)); B.ch=ch; B.amx=max(abs(c[0]) for c in ch); B.bmx=max(abs(c[1]) for c in ch)
        B.N1=N1 or 4*int(np.ceil((ov*B.amx+2)/4)); B.N2=N2 or int(ov*B.bmx)+2
        S=B.S=Sector(1,1,4,Nx or int(0.25*ov*lev)+6,1); S.ph1=0*S.x; S.ph2=0*S.x; S.N=len(S.x); B.Nx=S.N
        t1=2*np.pi*(np.arange(B.N1//4)+.5)/B.N1; t2=2*np.pi*(np.arange(B.N2)+.5)/B.N2; a,b=np.meshgrid(t1,t2,indexing='ij'); B.t1,B.t2=a.ravel(),b.ravel(); B.Np=len(B.t1); B.P=B.Np*S.N
        B.blk=[]; k=0; B.T={}
        for c in ch:
            mu=(v1[0]*c[0]+v2[0]*c[1],v1[1]*c[0]+v2[1]*c[1]); par=c[0]%2
            for f,q in CF:
                if (f in EV)!=(par==0) or (c==(0,0) and f in ('g3B','gBB')): continue
                m,n=mu[0]-q,mu[1]-q; nl=(lev-abs(m)-abs(n))//2+1
                if nl<=0: continue
                if (m,n) not in B.T: S.modes['tmp']=[(m,n,l) for l in range(nl)]; B.T[m,n]=S.build('tmp'); del S.modes['tmp']
                B.blk.append((c,f,(m,n),k,k+nl)); k+=nl
        B.n=k; B.W=np.tile(S.w,B.Np)/B.Np; B.ph=np.array([np.exp(1j*(c[0]*B.t1+c[1]*B.t2)) for c in ch]).T; B.ci={c:i for i,c in enumerate(ch)}       # (Np,nc)
        # parity of the jets (i,k): real co*T -> even, imaginary -> odd
        B.par=np.zeros((10,13)); nd=np.array([0]+[1]*3+[2]*9)
        for i,rf in enumerate(REAL):
            for k in range(13):
                s=set()
                for f,co in COMB[rf]:
                    for key in list(B.T)[:12]:
                        v=co*B.T[key][k]; 
                        if np.abs(v).max()>1e-12: s.add(1 if np.abs(v.imag).max()<1e-9*np.abs(v).max() else (-1 if np.abs(v.real).max()<1e-9*np.abs(v).max() else 0))
                assert len(s)<=1 and 0 not in s,(rf,k,s); B.par[i,k]=s.pop() if s else 1
        B.pg=B.par[[1,2,3,4,5,6,0,7,8,9],0]     # residual component g: same tensor type as the field
        # test functions padded
        B.byf={f:[b for b in B.blk if b[1]==f] for f in FS}
        B.z0=B.from_family(*bg); B.setref(B.z0)
    def setref(B,z): j=B.jets(z); g,dg,gi,det,U,dU=conn(j); B.ref=(U,dU)
    def jets(B,z):
        """real jets (10,13,P), P ordered as (t-point, x-point)"""
        cplx=np.iscomplexobj(z); nc=len(B.ch); out=[]
        for zz in ((z.real,z.imag) if cplx else (z,)):
            C=np.zeros((10,13,B.Nx,nc),complex)
            for c,f,key,a,b in B.blk:
                v=np.einsum('kNi,i->kN',B.T[key],zz[a:b])*(1.0 if c==(0,0) and QF[f]==0 else 2.0); ic=B.ci[c]
                for i in np.nonzero(CO[f])[0]: C[i,:,:,ic]+=CO[f][i]*v
            o=(C.reshape(-1,nc).real@B.ph.real.T-C.reshape(-1,nc).imag@B.ph.imag.T).reshape(10,13,B.Nx,B.Np); out.append(np.swapaxes(o,2,3).reshape(10,13,-1))
        return out[0]+1j*out[1] if cplx else out[0]
    def project(B,R):
        """R (10,P) -> coefficients"""
        R=R.reshape(10,B.Np,B.Nx); H=np.einsum('gpN,pc->gcN',R,np.conj(B.ph))/B.Np; r=np.zeros(B.n); w=B.S.w
        for c,f,key,a,b in B.blk: r[a:b]=np.real(np.conj(B.T[key][0]).T@(w*(OUT[f]@H[:,B.ci[c]])))
        return r
    def from_family(B,Gp,Gm):
        S=B.S; v=family_vals(S,Gp,Gm); z=np.zeros(B.n)
        cx={'Gam':v['Gam'],'g33':v['g33'],'gp':(v['g11']+v['g22'])/2,'g3W':v['g13']-1j*v['g23'],'gWW':v['g11']-v['g22']-2j*v['g12']}
        for c,f,key,a,b in B.blk:
            if c!=(0,0): continue
            M=B.T[key][0]; q=np.sqrt(S.w); A=np.vstack([(M.real.T*q).T,(M.imag.T*q).T]); r=np.r_[np.real(cx[f])*q,np.imag(cx[f])*q]; z[a:b]=np.linalg.lstsq(A,r,rcond=None)[0]
        return z
    def F(B,z,xi,full=False):
        R=jres.res(B.jets(z),B.ref,xi); r=B.project(R); return (r,R) if full else r
    def dxi(B,z,xi): h=1e-30; return B.project(residual(B.jets(z).astype(complex),B.ref,xi+1j*h).imag/h)
    def jac(B,z,xi):
        dE=jres.dres2(B.jets(z),B.ref,xi)          # (10,13,10,P)
        return B.assemble(dE)
    def assemble(B,dE):
        import asm
        Nx=B.Nx; w=B.S.w; A2,B2=2*B.amx,2*B.bmx; n=B.n
        e1=np.exp(-1j*np.outer(np.arange(-A2,A2+1),B.t1)); e2=np.exp(-1j*np.outer(np.arange(-B2,B2+1),B.t2)); ph=(e1[:,None,:]*e2[None,:,:]).reshape(-1,B.Np)/B.Np; nn=ph.shape[0]; J=np.zeros((n,n)); idx=lambda a,b:(a+A2)*(2*B2+1)+(b+B2)
        if not hasattr(B,'_pad'):
            B._pad={}
            for f in FS:
                bl=B.byf[f]
                if not bl: continue
                nl=np.array([b[4]-b[3] for b in bl]); M=np.zeros((len(bl),nl.max(),Nx),complex); K=max(NJ[i] for i in np.nonzero(CO[f])[0]); T=np.zeros((len(bl),Nx,K,nl.max()),complex)
                for r,(c,_,key,a,b) in enumerate(bl): M[r,:b-a]=np.conj(B.T[key][0]).T*w; T[r,:,:,:b-a]=np.moveaxis(B.T[key][:K],0,1)
                B._pad[f]=(np.array([b[0] for b in bl]),M,T,nl,np.array([b[3] for b in bl]),K)
        dE=dE.reshape(10,13,10,B.Np,Nx); prs=np.repeat(np.arange(-A2,A2+1)%2,2*B2+1)
        phs={(1,p):np.where(prs[:,None]==p,ph.real,0) for p in (0,1)}; phs.update({(-1,p):np.where(prs[:,None]==p,ph.imag,0) for p in (0,1)})
        sel={p:np.where(prs==p)[0] for p in (0,1)}; phs={k:v[sel[k[1]]] for k,v in phs.items()}
        nz=np.array([[[np.any(dE[i,k,g]) if k<NJ[i] else False for g in range(10)] for k in range(13)] for i in range(10)])
        for f in B._pad:
            cb,_,T,ntr,sttr,K=B._pad[f]; I=np.nonzero(CO[f])[0]; fac=np.array([.5 if tuple(c)==(0,0) and QF[f]==0 else 1.0 for c in cb]); pf=cb[0,0]%2
            for fp in B._pad:
                cc,M,_,nte,stte,_=B._pad[fp]; pp=(cc[0,0]-pf)%2; Ap=np.zeros((nn,Nx,K),complex); Am=np.zeros((nn,Nx,K),complex); hit=False; GS=np.nonzero(OUT[fp])[0]
                for k in range(K):
                    for ev in (1,-1):
                        tm=[(i,g) for i in I if k<NJ[i] for g in GS if nz[i,k,g] and B.par[i,k]*B.pg[g]==ev]
                        if not tm: continue
                        hit=True; un=1 if ev>0 else 1j; uu=np.array([OUT[fp][g]*un for i,g in tm]); cp=uu*np.array([CO[f][i] for i,g in tm]); cm=uu*np.conj([CO[f][i] for i,g in tm]); X=np.stack([dE[i,k,g] for i,g in tm]); P_=phs[ev,pp]
                        H=[P_@x for x in X] if len(tm)==1 else None
                        for tgt,co in ((Ap,cp),(Am,cm)):
                            for pt,un2 in ((co.real,1.0),(co.imag,1j)):
                                if np.any(pt): tgt[sel[pp],:,k]+=un2*(pt[0]*H[0] if H else P_@np.tensordot(pt,X,1))
                if not hit: continue
                n1=idx(cc[None,:,0]-cb[:,None,0],cc[None,:,1]-cb[:,None,1]); n2=idx(cc[None,:,0]+cb[:,None,0],cc[None,:,1]+cb[:,None,1])
                asm.block(Ap,Am,T,K,fac,ntr,sttr,M,nte,stte,n1,n2,J)
        return J
    def info(B,z,xi):
        j=B.jets(z); R,X,g,uu=residual(j,B.ref,xi,parts=True); G=j[0,0]; gi,det=inv3(g); dv=np.sqrt(det)*B.W; V=dv.sum(); xn=np.sqrt(np.abs(np.einsum('aN,bN,abN->N',X,X,g))).max()
        top=max([np.abs(z[a:b][-1:]).max() for c,f,key,a,b in B.blk]); ev=np.linalg.eigvalsh(np.moveaxis(g,2,0))
        return dict(maxres=abs(R).max(),rms=float(np.sqrt((R**2*B.W).sum())),DeT=xn,Gmin=G.min(),Gmax=G.max(),Amax2=uu.max(),Vol=V,meanG=(G*dv).sum()/V,meanA2=(uu*dv).sum()/V,top=top,emin=ev.min(),emax=ev.max(),ratio=(ev[:,2]/ev[:,0]).max())
    def embed(B,B2,z):
        d={(c,f):z[a:b] for c,f,key,a,b in B2.blk}; o=np.zeros(B.n)
        for c,f,key,a,b in B.blk:
            if (c,f) in d: v=d[c,f]; k=min(len(v),b-a); o[a:a+k]=v[:k]
        return o
def fmt(I): return 'V %.8f Gam [%.4f,%.4f] mean %.7f |A|^2max %.4f DeT %.1e maxres %.1e rms %.1e top %.0e eig[%.2f,%.2f] aniso %.2f'%(I['Vol'],I['Gmin'],I['Gmax'],I['meanG'],I['Amax2'],I['DeT'],I['maxres'],I['rms'],I['top'],I['emin'],I['emax'],I['ratio'])
def newton(B,z,xi,row=None,val=None,it=20,tol=1e-11,verbose=False,LU=None,maxstep=2.0,fac=.2):
    n=B.n; last=np.inf
    for k in range(it):
        r=B.F(z,xi); b=-r if row is None else -np.append(r,row[:n]@z+row[n]*xi-val); nb=np.linalg.norm(b)
        if verbose: print('     newton',k,'%.2e'%nb,flush=True)
        if nb<tol or (k>3 and nb<1e-8 and nb>.5*last) or not np.isfinite(nb): break
        if LU is None or nb>fac*last:
            LU=None; J=B.jac(z,xi)
            if row is not None: J=np.block([[J,B.dxi(z,xi)[:,None]],[row[None,:]]])
            LU=sl.lu_factor(J,overwrite_a=True,check_finite=False); del J
        last=nb; d=sl.lu_solve(LU,b); st=min(1,maxstep/np.linalg.norm(d)); z=z+st*d[:n]; xi=xi+st*d[n] if row is not None else xi
    return z,xi,nb,k,LU
if __name__=='__main__':
    import s16
    for lev in (8,12):
        A=s16.S16(lev); B=S16(lev,N1=A.N1,N2=A.N2,Nx=A.S.N); rng=np.random.default_rng(0); z=B.z0+1e-2*rng.standard_normal(B.n)*.3; print(lev,'n',A.n,B.n,'jets',abs(A.jets(z)-B.jets(z)).max(),'F',abs(A.F(z,.8)-B.F(z,.8)).max()); t=time.time(); J1=A.jac(z,.8); t1=time.time(); J2=B.jac(z,.8); t2=time.time(); print('  J',abs(J1-J2).max(),abs(J1).max(),'times %.2f %.2f'%(t1-t,t2-t1))
    for lev in (16,20,24):
        t=time.time(); B=S16(lev); t1=time.time(); J=B.jac(B.z0,.75); t2=time.time(); LU=sl.lu_factor(J); print(lev,'n',B.n,'P',B.P,'Np',B.Np,'setup %.1f jac %.1f lu %.1f'%(t1-t,t2-t1,time.time()-t2),flush=True)
