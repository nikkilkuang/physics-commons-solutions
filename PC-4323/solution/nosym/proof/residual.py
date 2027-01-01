"""Certified weighted residual of the approximate solution data.npz (Y,z,A) in the equations Ric=S, Delta phi=T, *dA=2z^2A, div(z^2A)=0 (reference metric = the metric itself).
Auxiliary polynomials of degree nM: M~ ~ C Y^-1, p~_i ~ phi_i, b~_i ~ z A_i, z2 ~ z^2 ; their errors are bounded on S^3 through the polynomial defects M~Y-C, z p~+Y Ez (and first derivatives).
usage: residual.py data.npz fields64.pkl nM out.json"""
import sys,json,pickle,time; from fballs import *; from coef_fields import load,sw,Cten; from wigner import OR
t_=time.time(); say=lambda *a: print('[%.0f]'%(time.time()-t_),*a,flush=True)
def supcert(formulas,inp,D,r=2.5,names=None):
    """certified sup over S^3 of |formula(inputs)| (Euclidean norm of all components); inputs: exact polynomials, formula polynomial of total degree <= D"""
    ne=max(F.n for F,o in inp.values()); G=CGrid.cover(D,r,nmax=ne); L=G.loss(D); sup=[0.]*len(formulas); ev=[0.]*len(formulas); nc=sum(NC[F.kind]*(1+3*(o>0)+9*(o>1)) for F,o in inp.values()); m=max(1,int(4e7//(G.n1*G.N2*nc)))
    for ix in chunks(G,m):
        A,Q={},{}
        for k,(F,o) in inp.items(): V,E=F.vals(G,ix,o); A[k]=[tens(F.kind,np.moveaxis(v,j,0)) for j,v in enumerate(V)]; Q[k]=[tens(F.kind,MB(np.moveaxis(e.m,j,0),np.moveaxis(e.e,j,0))) for j,e in enumerate(E)]
        for i,f in enumerate(formulas): d=f(A); sup[i]=max(sup[i],float(np.sqrt((d**2).sum(axis=tuple(range(d.ndim-3)))).max())); q=f(Q); ev[i]=max(ev[i],float(np.sqrt((q.e**2).sum()))*(1+1e-9))
    out=[(a*(1+1e-9)+e)*L for a,e in zip(sup,ev)]; say('  defects',names,'degree',D,'grid',G.shape,'sup on grid',['%.2e'%v for v in sup],'evaluation',['%.1e'%v for v in ev],'loss %.2f'%L,'->',['%.2e'%v for v in out]); return out
def dC(Y,dY,ddY):
    """E_a C_lc : index order (l,c,a)"""
    return es('lij,iea...,jce...->lca...',eps,dY,dY)+es('lij,ie...,jcae...->lca...',eps,Y,ddY)-es('lij,ebc,iea...,jb...->lca...',eps,eps,dY,Y)-es('lij,ebc,ie...,jba...->lca...',eps,eps,Y,dY)
def Nof(M): tr=es('ii...->...',M); return .5*es('ij,...->ij...',I3,tr)-sw(M)
def dNof(dM): tr=es('iia...->a...',dM); return .5*es('ij,a...->ija...',I3,tr)-es('ija...->jia...',dM)
def ricci(Y,M,dM):
    """Ric_mj = eps_jil [ e_i N_ml - e_m N_il + (N_i x N_m)_l - c_im^n N_nl ],  c_im^n = eps_kim M_kn , N=1/2 tr M - M^T"""
    N=Nof(M); dN=dNof(dM); return es('jil,ia...,mla...->mj...',eps,Y,dN)-es('jil,ma...,ila...->mj...',eps,Y,dN)+es('jil,lpq,ip...,mq...->mj...',eps,eps,N,N)-es('jil,kim,kn...,nl...->mj...',eps,eps,M,N)
if __name__=='__main__':
    D0=load(sys.argv[1]); Y,z,A,s=[D0[k] for k in 'YzAs']; B=pickle.load(open(sys.argv[2],'rb'))['bounds']; nM=int(sys.argv[3]); m=Y.n; o=dict(n=m,nM=nM); lamP=B['P'][0]; zmin=B['z'][0]; say('min eig sY >= %.4f'%lamP,'z >= %.4f'%zmin)
    inv=lambda Y: np.moveaxis(np.linalg.inv(np.moveaxis(Y,(0,1),(-2,-1))),(-2,-1),(0,1)); kw=dict(r=.8,Dq=2*nM+20)       # the projection only; certification below
    def project(formula,inp,kind,p,c,name):
        ne=max([F.n for F,o in inp.values()]+[nM]); G=CGrid.quad(2*nM+30,nmax=ne); out=FB(kind,p,c,nM); acc=[None]*len(out.T); nc=sum(NC[F.kind]*(1+3*(o>0)+9*(o>1)) for F,o in inp.values())
        for ix in chunks(G,max(1,int(4e7//(G.n1*G.N2*nc)))):
            a={k:[tens(F.kind,np.moveaxis(v,j,0)) for j,v in enumerate(F.vals(G,ix,o)[0])] for k,(F,o) in inp.items()}; f=comps(kind,formula(a))
            for i,((q,cs,im),T) in enumerate(zip(out.parts,out.T)): acc[i]=G.ana(T,get(f,cs),im,ix,acc[i])
        out.v=[np.where(T.mask,v,0) for T,v in zip(out.T,acc)]; say('  projection',name,G.shape); return out
    M=project(lambda d: es('lc...,ck...->lk...',Cten(d['Y'][0],d['Y'][1]),inv(d['Y'][0])),dict(Y=(Y,1)),'M9',0,0,'M')
    p=project(lambda d: -es('ia...,a...->i...',d['Y'][0],d['z'][1])/d['z'][0],dict(Y=(Y,0),z=(z,1)),'V',0,0,'phi_i')
    b=project(lambda d: d['z'][0]*es('ia...,a...->i...',d['Y'][0],d['A'][0]),dict(Y=(Y,0),z=(z,0),A=(A,0)),'V',1,1,'z A_i'); z2=project(lambda d: d['z'][0]*d['z'][0],dict(z=(z,0)),'S',0,0,'z^2')
    d1,d2=supcert([lambda d: es('lk...,kc...->lc...',d['M'][0],d['Y'][0])-Cten(d['Y'][0],d['Y'][1]),lambda d: es('lka...,kc...->lca...',d['M'][1],d['Y'][0])+es('lk...,kca...->lca...',d['M'][0],d['Y'][1])-dC(d['Y'][0],d['Y'][1],d['Y'][2])],dict(M=(M,1),Y=(Y,2)),nM+m,names='M~Y-C, derivative')
    p1,p2=supcert([lambda d: d['z'][0]*d['p'][0]+es('ia...,a...->i...',d['Y'][0],d['z'][1]),lambda d: es('a...,i...->ia...',d['z'][1],d['p'][0])+d['z'][0]*d['p'][1]+es('ica...,c...->ia...',d['Y'][1],d['z'][1])+es('ic...,ac...->ia...',d['Y'][0],d['z'][2])],dict(z=(z,2),p=(p,1),Y=(Y,1)),nM+m,names='z p+Y Ez, derivative')
    b1,=supcert([lambda d: d['z'][0]*es('ia...,a...->i...',d['Y'][0],d['A'][0])-d['b'][0]],dict(z=(z,0),Y=(Y,0),A=(A,0),b=(b,0)),3*m,r=2.,names='z A_i-b'); q1,=supcert([lambda d: d['z'][0]*d['z'][0]-d['q'][0]],dict(z=(z,0),q=(z2,0)),2*m,names='z^2-z2')
    o.update(defects=[d1,d2,p1,p2,b1,q1])
    gl=lambda F,k=0: float(np.sqrt((F.glob(k)[k]**2).sum())); g=dict(Y=gl(Y),dY=gl(Y,1),dz=gl(z,1),p=gl(p),b=gl(b),A=gl(A)); say('sup norms',g)
    # quadrature
    deg=2*(2*s.n+max(2*nM,3*m,nM+2*m)); G=CGrid.quad(deg,nmax=max(nM,m));      # degrees: E1, E2: 2 nM ; E3: 3 m ; E4: nM+2m (products N.(YA), p.(YA)); all multiplied by s^2
    say('quadrature degree',deg,G.shape); inp=dict(Y=(Y,1),z=(z,1),A=(A,1),M=(M,1),p=(p,1),b=(b,0),z2=(z2,0),s=(s,0)); nc=sum(NC[F.kind]*(1+3*(q>0)) for F,q in inp.values()); I=np.zeros(4); Ie=np.zeros(4); mom=np.zeros(9); mx=np.zeros(4)
    def E(d,num):
        Y,dY=d['Y']; z=d['z'][0]; A,dA=d['A']; M,dM=d['M']; p,dp=d['p']; b=d['b'][0]; z2=d['z2'][0]; pp=es('i...,j...->ij...',p,p); bb=es('i...,j...->ij...',b,b); V=2.*(z*z2)-1.5*(z2*z2); N=Nof(M)
        E1=ricci(Y,M,dM)-1.5*pp-es('ij,...->ij...',I3,V)+6.*bb; E2=es('ia...,ia...->...',Y,dp)+es('jil,j...,il...->...',eps,p,N)-(-2.*(z*z2)+2.*(z2*z2)+4.*es('i...,i...->...',b,b))
        Ai=es('ia...,a...->i...',Y,A); cof=.5*es('ijk,cab,ja...,kb...->ic...',eps,eps,Y,Y); curl=OR*es('ic...,c...->i...',cof,es('cab,ba...->c...',eps,dA)+2.*A) if num else es('ic...,c...->i...',cof,es('cab,ba...->c...',eps,dA)+2.*A); E3=curl-2.*(z*b)
        dAi=es('ica...,c...->ia...',dY,A)+es('ic...,ca...->ia...',Y,dA); E4=es('ia...,ia...->...',Y,dAi)-es('ikl,il...,k...->...',eps,N,Ai)-2.*es('i...,i...->...',p,Ai); return E1,E2,E3,E4
    for ix in chunks(G,max(1,int(3e7//(G.n1*G.N2*nc)))):
        a,Q={},{}
        for k,(F,q) in inp.items(): V,e=F.vals(G,ix,q); a[k]=[tens(F.kind,np.moveaxis(v,j,0)) for j,v in enumerate(V)]; Q[k]=[tens(F.kind,MB(np.moveaxis(x.m,j,0),np.moveaxis(x.e,j,0))) for j,x in enumerate(e)]
        E1,E2,E3,E4=E(a,True); e=E(Q,False); er=[float(np.sqrt((np.atleast_1d(x.e)**2).sum())) for x in e]; er[1]*=.5; S2=a['s'][0]**2; w=G.w[ix][:,None,None]/(G.n1*G.N2); E1=.5*(E1+np.swapaxes(E1,0,1)); v=[(E1**2).sum((0,1)),.25*E2**2,(E3**2).sum(0),E4**2]
        for i in range(4): I[i]+=(w*S2**2*v[i]).sum(); Ie[i]+=(w*S2**2).sum()*er[i]**2; mx[i]=max(mx[i],np.sqrt(v[i]).max())
        for k in range(9): mom[k]+=(w*S2**k).sum()
    say('done'); o.update(L2_s2=[float(v**.5) for v in I],eval=[float(v**.5) for v in Ie],sup=mx.tolist(),moments_s2k=mom.tolist(),glob=g,lamP=lamP,zmin=zmin); json.dump(o,open(sys.argv[4],'w'),indent=1)
    print('|s^2 E|_L2 (Ric, 1/2 Lap, curl, div):',['%.3e'%v for v in o['L2_s2']],'rounding',['%.1e'%v for v in o['eval']],'sup',['%.1e'%v for v in mx]); print('moments <s^2k>:',mom)
