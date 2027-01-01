"""Quadratic coefficient functions of the weak form of the weighted operator, as polynomials of degree DX with certified sup errors.
usage: bilinear.py fields64.pkl out.pkl DX r"""
import sys,time,pickle; from pointwise import *
def build(S,n,r=2.5):
    d={k:(F,0) for k,F in S.items() if k!='bounds'}; D=2*max(F.n for F,o in d.values()); X={}; pick=lambda *k: {q:d[q] for q in k}; Id=lambda like: None
    def nd(name,f,keys,kind,p,c): X[name]=node(f,pick(*keys),kind,p,c,n,D,r=r,Dq=max(n+80,120),name=name)
    dl=I3[:,:,None,None,None]
    nd('PP',lambda q: es('ia...,ib...->ab...',q['P'][0],q['P'][0]),'P','M6',0,0)
    nd('PN',lambda q: es('ia...,il...->al...',q['P'][0],q['N'][0]),'PN','M9',0,0)
    nd('Pk',lambda q: es('ia...,i...->a...',q['P'][0],q['kap'][0]),('P','kap'),'V',0,0)
    nd('NN',lambda q: es('il...,im...->lm...',q['N'][0],q['N'][0]),'N','M6',0,0)
    nd('k2',lambda q: es('i...,i...->...',q['kap'][0],q['kap'][0]),('kap',),'S',0,0)
    nd('S3',lambda q: 1.5*es('i...,j...->ij...',q['p'][0],q['p'][0])+es('ij,...->ij...',I3,q['v1'][0])-6.*es('i...,j...->ij...',q['b'][0],q['b'][0]),('p','v1','b'),'M6',0,0)
    nd('Zhf',lambda q: 3.*q['H'][0]-es('ij,...->ij...',I3,q['dv'][0])-12.*es('i...,j...->ij...',q['b'][0],q['b'][0]),('H','dv','b'),'M6',0,0)
    nd('Zff',lambda q: 1.5*es('i...,i...->...',q['p'][0],q['p'][0])+q['v2'][0]-4.*es('i...,i...->...',q['b'][0],q['b'][0]),('p','v2','b'),'S',0,0)
    nd('c11',lambda q: q['kap'][0]+3.*q['p'][0]-2.*q['si'][0],('kap','p','si'),'V',0,0)
    L=1/T0
    nd('Q6',lambda q: L*es('mij,ij...->m...',B9[:6],q['G'][0])+L*es('kij,j...,il...,lkm->m...',LV,q['del'][0],q['N'][0],JT[:,:6,:6])+L*es('mij,j...,i...->m...',LV,q['del'][0],q['kap'][0]),('G','del','N','kap'),'V6',1,1)
    nd('Q1',lambda q: (2*L/SPHI)*es('i...,i...->...',q['del'][0],q['kap'][0]),('del','kap'),'S',1,1)
    nd('dP',lambda q: L*es('mij,j...,ia...->am...',LV,q['del'][0],q['P'][0]),('del','P'),'T18',1,1)
    nd('d1',lambda q: (2*L/SPHI)*es('i...,ia...->a...',q['del'][0],q['P'][0]),('del','P'),'V',1,1)
    for k in ('P','N','v1','dv','ci','s2z','p','gam'): F=S[k]; X[k]=node(lambda q: q[k][0],{k:(F,0)},F.kind,F.p,F.c,n,F.n,r=2*r,Dq=max(2*n,F.n+n)+4,name=k)
    return X
def blocks(X):
    """nonnegative matrix E: |int (Ev)^T dX (Eu)| <= sum E_ij |v|_i |u|_j ; v: (E w, w, b), u: (E w, w, E b, b)"""
    e={k:F.eps for k,F in X.items()}; q6,q2,q3=np.sqrt([6.,2.,3.]); cZ=np.linalg.norm(ZT.reshape(36,6),2); c=1+q3/2; E=np.zeros((3,4)); E[0,0]=.5*e['PP']; E[0,1]=E[1,0]=.5*(q6*e['PN']+e['Pk'])
    E[1,1]=.5*(6*e['NN']+e['k2'])+cZ*e['S3']+e['v1']+e['Zhf']/SPHI+SPHI*(e['Zhf']+q3*e['dv'])/6+e['Zff']; E[1,3]=(12*T0+4*SPHI*T0)*e['ci']; E[2,2]=q3*e['P']; E[2,3]=q6*e['N']+e['c11']+2*e['s2z']+2*e['p']
    E[2,1]=(2*c+4/SPHI)/T0*e['gam']+e['Q6']+e['Q1']; E[2,0]=e['dP']+e['d1']; return E
def Clist():
    """constant 44x44 matrices: for every field the list of matrices C_k with X = sum_k C_k x_k (x_k components of the field)"""
    C={}; W=range(7); O=lambda: np.zeros((4,11,4,11)); I7=np.diag([1.]*7+[0.]*4); Jw=JT.copy(); Jw[:,7:,7:]=0; w=lambda M: M
    def lst(nm,f,n): C[nm]=[]; [C[nm].append(f(np.eye(n)[k])) for k in range(n)]
    def fPP(x): o=O(); t=np.tensordot(x,B9[:6],1); o[1:,:,1:,:]=.5*np.einsum('ab,kl->akbl',t,I7); return o
    def fPN(x): o=O(); t=np.tensordot(x,B9,1); q=.5*np.einsum('al,lkm->akm',t,Jw); o[1:,:,0,:]=q; o[0,:,1:,:]=np.einsum('akm->mak',q); return o
    def fPk(x): o=O(); q=.5*np.einsum('a,kl->akl',x,I7); o[1:,:,0,:]=q; o[0,:,1:,:]=np.einsum('akl->lak',q); return o
    def fNN(x): o=O(); t=np.tensordot(x,B9[:6],1); o[0,:,0,:]=.5*np.einsum('lm,lak,mab->kb',t,Jw,Jw); return o
    def fk2(x): o=O(); o[0,:,0,:]=.5*x[0]*I7; return o
    def fS3(x): o=O(); o[0,:6,0,:6]=np.einsum('mkc,c->mk',ZT,x); return o
    def fv1(x): o=O(); o[0,:6,0,:6]=-x[0]*np.eye(6); return o
    def fZhf(x): o=O(); o[0,:6,0,6]=x/SPHI; o[0,6,0,:6]=x*SPHI/6; return o
    def fdv(x): o=O(); o[0,6,0,:6]=SPHI/6*x[0]*np.einsum('mii->m',B9[:6]); return o
    def fZff(x): o=O(); o[0,6,0,6]=x[0]; return o
    def fci(x):
        o=O()
        for i in range(3): e=I3[i]; o[0,:6,0,7+i]=6*T0*np.einsum('mij,ij->m',B9[:6],np.outer(x,e)+np.outer(e,x)); o[0,6,0,7+i]=4*SPHI*T0*x[i]
        return o
    def fP(x): o=O(); t=np.tensordot(x,B9[:6],1); o[0,7:,1:,7:]=np.einsum('ikl,ia->kal',sigm,t); return o
    def fN(x): o=O(); t=np.tensordot(x,B9,1); o[0,7:,0,7:]=np.einsum('ikl,ij,jlm->km',sigm,t,JT[:,7:,7:]); return o
    def fc11(x): o=O(); o[0,7:,0,7:]=np.einsum('ikl,i->kl',sigm,x); return o
    def fs2z(x): o=O(); o[0,7:10,0,7:10]=-2*x[0]*I3; return o
    def fp(x): o=O(); o[0,10,0,7:10]=2*x; return o
    def fga(x): o=O(); o[0,7:10,0,:6]=2/T0*np.einsum('mij,j->im',LV,x); o[0,7:10,0,6]=4/(SPHI*T0)*x; return o
    def fQ6(x): o=O(); o[0,10,0,:6]=x; return o
    def fQ1(x): o=O(); o[0,10,0,6]=x[0]; return o
    def fdP(x): o=O(); o[0,10,1:,:6]=np.tensordot(x,B18,1); return o
    def fd1(x): o=O(); o[0,10,1:,6]=x; return o
    for nm,f,n in (('PP',fPP,6),('PN',fPN,9),('Pk',fPk,3),('NN',fNN,6),('k2',fk2,1),('S3',fS3,6),('v1',fv1,1),('Zhf',fZhf,6),('dv',fdv,1),('Zff',fZff,1),('ci',fci,3),('P',fP,6),('N',fN,9),('c11',fc11,3),('s2z',fs2z,1),('p',fp,3),('gam',fga,3),('Q6',fQ6,6),('Q1',fQ1,1),('dP',fdP,18),('d1',fd1,3)): lst(nm,f,n)
    return {k:[c.reshape(44,44) for c in v] for k,v in C.items()}
def save(X,f): pickle.dump({k:(F.save(),F.sup) for k,F in X.items()},open(f,'wb'))
if __name__=='__main__':
    S=loadF(sys.argv[1]); t=time.time(); X=build(S,int(sys.argv[3]),float(sys.argv[4])); save(X,sys.argv[2]); np.set_printoptions(precision=2); print('error matrix (rows v: Ew,w,b ; columns u: Ew,w,Eb,b)'); print(blocks(X)); print('[%.0f s]'%(time.time()-t))
