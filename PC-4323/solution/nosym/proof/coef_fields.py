"""Enclosures of all coefficient functions of the linearised operator: basic fields = polynomial of degree DF + error of known sup norm. Usage: coef_fields.py data.npz out.pkl DW DF"""
import sys,time,pickle; from fballs import *
def load(f):
    d=np.load(f); n,ns=int(d['n']),int(d['ns']); return dict(Y=FB('M6',0,0,n,[d['Y%d'%i] for i in range(4)]),z=FB('S',0,0,n,[d['z0']]),A=FB('V',1,1,n,[d['A0'],d['A1']]),s=FB('S',0,0,ns,[d['s0']]))
def srange(F,n=None,r=6.0,name=''):
    """rigorous bounds of a scalar field: minimum and maximum on S^3"""
    F=F.trunc(n) if n and n<F.n else F; G=CGrid.cover(F.n,r,nmax=F.n); lo,hi,e=1e99,-1e99,0.
    for ix in chunks(G,max(1,int(4e6//(G.n1*G.N2)))): V,Q=F.vals(G,ix); lo,hi,e=min(lo,V[0].min()),max(hi,V[0].max()),max(e,Q[0].e.max())
    c,h=(lo+hi)/2,(hi-lo)/2+e; L=G.loss(F.n); b=(c-h*L-F.eps,c+h*L+F.eps); print('  range of %s: grid [%.5f, %.5f], S^3 [%.5f, %.5f]'%(name,lo,hi,*b)); return b
def mineig(F,n,r=6.0,name=''):
    """lower bound of the smallest eigenvalue of a symmetric matrix field on S^3"""
    F=F.trunc(n); G=CGrid.cover(F.n,r,nmax=F.n); lo,hi,e=1e99,-1e99,0.
    for ix in chunks(G,max(1,int(1e6//(G.n1*G.N2)))): V,Q=F.vals(G,ix); w=np.linalg.eigvalsh(np.moveaxis(tens(F.kind,V[0]).reshape(3,3,-1),2,0)); lo,hi,e=min(lo,w.min()),max(hi,w.max()),max(e,np.sqrt((Q[0].e**2).sum()))
    c,h=(lo+hi)/2,(hi-lo)/2+e+1e-12; L=G.loss(F.n); b=(c-h*L-F.eps,c+h*L+F.eps); print('  eigenvalues of %s: grid [%.5f, %.5f], S^3 [%.5f, %.5f]'%(name,lo,hi,*b)); return b
sw=lambda t: es('ij...->ji...',t)
def Cten(Y,dY): return es('lij,ia...,jca...->lc...',eps,Y,dY)-es('lij,abc,ia...,jb...->lc...',eps,eps,Y,Y)
def linN(M):
    """sN = 1/2 tr(sM) 1 - (sM)^T on the component vector"""
    m=M.v; h=.5; o=FB('M9',M.p,M.c,M.n); o.v=[h*(m[0]+r2*m[1])-m[0],h*r2*(m[0]+r2*m[1])-m[1],-m[2],-m[3],m[4],m[5]]; o.eps=M.eps+4*U*M.supl(); o.sup=M.sup; return o
def build(D0,DW,DF):
    t=time.time(); S={}; n=DW; Y,z,A,s=[D0[k] for k in 'YzAs']; m=Y.n; ns=s.n; Y0,Y1,z0,z1,z2,A0,A1,s0,s1=(Y,0),(Y,1),(z,0),(z,1),(z,2),(A,0),(A,1),(s,0),(s,1)
    B=S['bounds']={}; B['z']=srange(z,40,name='z'); B['s']=srange(s,name='s'); zmin=B['z'][0]
    P=node(lambda d: d['s'][0]*d['Y'][0],dict(s=s0,Y=Y0),'M6',0,0,n,ns+m,name='P=sY'); B['P']=mineig(P,40,name='sY')
    w=node(lambda d: 1/d['z'][0],dict(z=z0),'S',0,0,n,n+m,defect=lambda d,o: 1.0+(-1.0)*(d['z'][0]*o),name='w=1/z'); w.eps=w.eps/zmin*(1+1e-9); w.sup+=w.eps; print('   error of w: %.2e'%w.eps)
    inv=lambda Y: np.moveaxis(np.linalg.inv(np.moveaxis(Y,(0,1),(-2,-1))),(-2,-1),(0,1))
    # sM: M Y = C ; certified through (sM) Y - s C, |Y^-1| <= smax/min eig(sY)
    B['R']=Rmax=B['s'][1]/B['P'][0]; M=node(lambda d: d['s'][0]*es('lc...,ck...->lk...',Cten(d['Y'][0],d['Y'][1]),inv(d['Y'][0])),dict(s=s0,Y=Y1),'M9',0,0,n,ns+2*m,defect=lambda d,o: d['s'][0]*Cten(d['Y'][0],d['Y'][1])-es('lk...,kc...->lc...',o,d['Y'][0]),name='sM'); M.eps=M.eps*Rmax*(1+1e-9); M.sup+=M.eps; print('   error of sM: %.2e (|Y^-1| <= %.3f)'%(M.eps,Rmax)); N=linN(M)
    zP=node(lambda d: es('ka...,a...->k...',d['P'][0],d['z'][1]),dict(P=(P,0),z=z1),'V',0,0,n,n+m,name='s z_i'); p=node(lambda d: -(d['w'][0]*d['zP'][0]),dict(w=(w,0),zP=(zP,0)),'V',0,0,n,2*n,name='s phi_i')
    S['kap']=node(lambda d: es('ia...,a...->i...',d['Y'][0],d['s'][1])+.5*(d['s'][0]*es('iaa...->i...',d['Y'][1])-es('ijl,jl...->i...',eps,d['N'][0])),dict(Y=Y1,s=s1,N=(N,0)),'V',0,0,DF,ns+m,name='kappa'); S['si']=node(lambda d: es('ia...,a...->i...',d['Y'][0],d['s'][1]),dict(Y=Y0,s=s1),'V',0,0,DF,ns+m,name='s_i')
    aP=node(lambda d: es('ka...,a...->k...',d['P'][0],d['A'][0]),dict(P=(P,0),A=A0),'V',1,1,n,n+m,name='s A_i'); be=node(lambda d: d['z'][0]*d['aP'][0],dict(z=z0,aP=(aP,0)),'V',1,1,n,n+m,name='s z A_i')
    Z2=node(lambda d: d['z'][0]*d['z'][0],dict(z=z0),'S',0,0,n,2*m,name='z^2'); Zs=node(lambda d: d['s'][0]*d['s'][0]*d['Z2'][0],dict(s=s0,Z2=(Z2,0)),'S',0,0,n,2*ns+n,name='s^2 z^2'); s2=node(lambda d: d['s'][0]*d['Z2'][0],dict(s=s0,Z2=(Z2,0)),'S',0,0,n,ns+n,name='s z^2'); s3=node(lambda d: d['s2'][0]*d['z'][0],dict(s2=(s2,0),z=z0),'S',0,0,n,n+m,name='s z^3')
    zz=dict(Zs=(Zs,0),z=z0,Z2=(Z2,0)); S['v1']=node(lambda d: d['Zs'][0]*(2.*d['z'][0]-1.5*d['Z2'][0]),zz,'S',0,0,DF,n+m,name='s^2 V1'); S['dv']=node(lambda d: d['Zs'][0]*(-6.*d['z'][0]+6.*d['Z2'][0]),zz,'S',0,0,DF,n+m,name="s^2 V1'"); S['v2']=node(lambda d: d['Zs'][0]*(3.*d['z'][0]-4.*d['Z2'][0]),zz,'S',0,0,DF,n+m,name='s^2(3z^3-4z^4)')
    qz=node(lambda d: d['s'][0]*es('jac...,a...->jc...',d['Y'][1],d['z'][1])+es('ja...,ca...->jc...',d['P'][0],d['z'][2]),dict(s=s0,Y=Y1,z=z2,P=(P,0)),'M9',0,0,n,ns+2*m,name='s E_c z_j'); HZ=node(lambda d: es('ic...,jc...->ij...',d['P'][0],d['q'][0])-es('jkl,il...,k...->ij...',eps,d['N'][0],d['zP'][0]),dict(P=(P,0),q=(qz,0),N=(N,0),zP=(zP,0)),'M6',0,0,n,2*n,name='s^2 Hess z'); S['H']=node(lambda d: es('i...,j...->ij...',d['p'][0],d['p'][0])-d['w'][0]*d['h'][0],dict(p=(p,0),w=(w,0),h=(HZ,0)),'M6',0,0,DF,2*n,name='s^2 Hess phi')
    S['ci']=node(lambda d: d['w'][0]*es('ia...,a...->i...',d['Y'][0],d['A'][0]),dict(w=(w,0),Y=Y0,A=A0),'V',1,1,DF,n+2*m,name='A_i/z'); S['del']=node(lambda d: d['s2'][0]*d['b'][0],dict(s2=(s2,0),b=(be,0)),'V',1,1,DF,2*n,name='s^2 z^3 A_i'); S['gam']=node(lambda d: d['Zs'][0]*d['Z2'][0]*d['b'][0],dict(Zs=(Zs,0),Z2=(Z2,0),b=(be,0)),'V',1,1,DF,3*n,name='s^3 z^5 A_i')
    rA=node(lambda d: d['s'][0]*es('jac...,a...->jc...',d['Y'][1],d['A'][0])+es('ja...,ac...->jc...',d['P'][0],d['A'][1]),dict(s=s0,Y=Y1,A=A1,P=(P,0)),'M9',1,1,n,ns+2*m,name='s E_c A_j'); DA=node(lambda d: es('ic...,jc...->ij...',d['P'][0],d['r'][0])-es('jkl,il...,k...->ij...',eps,d['N'][0],d['a'][0]),dict(P=(P,0),r=(rA,0),N=(N,0),a=(aP,0)),'M9',1,1,n,2*n,name='s^2 nabla A')
    def fG(d): g=d['s3'][0]*d['D'][0]-2.*(d['s2'][0]*es('i...,j...->ij...',d['p'][0],d['b'][0])); return .5*(g+sw(g))
    S['G']=node(fG,dict(s3=(s3,0),D=(DA,0),s2=(s2,0),p=(p,0),b=(be,0)),'M6',1,1,DF,3*n,name='G_ij')
    for k,F in (('P',P),('N',N),('p',p),('b',be),('s2z',s2)):
        G=F.trunc(DF); G.sup=F.sup+G.eps; S[k]=G      # a bound for the field and for its polynomial
    print('final fields of degree %d: errors '%DF,{k:float('%.1e'%F.eps) for k,F in S.items() if k!='bounds'},'[%.0f s]'%(time.time()-t)); return S
if __name__=='__main__':
    DW,DF=[int(v) for v in sys.argv[3:5]] if len(sys.argv)>3 else (60,40); D0=load(sys.argv[1]); S=build(D0,DW,DF); pickle.dump({k:(F if k=='bounds' else (F.save(),F.sup)) for k,F in S.items()},open(sys.argv[2],'wb'))
