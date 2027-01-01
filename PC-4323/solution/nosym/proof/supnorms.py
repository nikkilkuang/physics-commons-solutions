"""Certified sup norms over S^3 of the coefficient functions that enter the nonlinear estimate. usage: supnorms.py bilinear52.pkl fields64.pkl data.npz out.json"""
import sys,json,time; from pointwise import *; from coef_fields import load
t_=time.time(); say=lambda *a: print('[%.0f]'%(time.time()-t_),*a,flush=True)
def scanpoly(fields,maps,r,big=3e7):
    """fields: dict name->FB; maps: dict name->(function(values)->array (points first), 'op'|'abs'|'eig'|'fro'); returns grid extrema (min,max) and the evaluation errors of the fields"""
    n=max(F.n for F in fields.values()); G=CGrid.cover(n,r,nmax=n); L=G.loss(n); nc=sum(NC[F.kind] for F in fields.values()); out={k:[1e99,-1e99] for k in maps}; ev={k:0. for k in fields}
    for ix in chunks(G,max(1,int(big//(G.n1*G.N2*nc)))):
        V={}
        for k,F in fields.items(): v,q=F.vals(G,ix); V[k]=v[0].reshape(NC[F.kind],-1).T; ev[k]=max(ev[k],float(np.sqrt((q[0].e**2).sum())))
        for k,(f,ty) in maps.items():
            a=f(V)
            if ty=='abs': lo,hi=a.min(),a.max()
            elif ty=='fro': lo,hi=0.,np.sqrt((a.reshape(len(a),-1)**2).sum(1)).max()
            elif ty=='op': S=a@np.swapaxes(a,1,2) if a.shape[1]<=a.shape[2] else np.swapaxes(a,1,2)@a; lo,hi=0.,np.sqrt(np.linalg.eigvalsh(S)[:,-1].max())
            elif ty=='eig': w=np.linalg.eigvalsh(a); lo,hi=w[:,0].min(),w[:,-1].max()
            out[k]=[min(out[k][0],float(lo)),max(out[k][1],float(hi))]
    return out,ev,L
def sup(lohi,L,err): return lohi[1]*(1+1e-9)*L+err
def rng(lohi,L,err,e0=0.): c,h=(lohi[0]+lohi[1])/2,(lohi[1]-lohi[0])/2+e0+1e-12; return c-h*L-err,c+h*L+err
if __name__=='__main__':
    X=loadF(sys.argv[1]); S=loadF(sys.argv[2]); D=load(sys.argv[3]); o={}; mat=lambda n: (lambda v: np.einsum('pk,kij->pij',v[n],B9[:v[n].shape[1]])); vec=lambda n: (lambda v: v[n]); e={k:F.eps for k,F in X.items()}; q3=np.sqrt(3.)
    F={k:X[k] for k in ('P','N','p','s2z','v1','dv','ci','gam','S3','Zhf','Zff')}; F['kap']=S['kap'].trunc(52); F['si']=S['si'].trunc(52); F['b']=S['b'].trunc(52); F['del']=S['del'].trunc(52); F['G']=S['G'].trunc(52); F['H']=S['H'].trunc(52); F['v2']=S['v2'].trunc(52)
    for k in ('kap','si','b','del','G','H','v2'): e[k]=F[k].eps
    def Z(v):
        n=len(v['S3']); z=np.zeros((n,7,7)); z[:,:6,:6]=np.einsum('mkc,pc->pmk',ZT,v['S3'])-v['v1'][:,:,None]*np.eye(6)[None]; z[:,:6,6]=v['Zhf']/SPHI; tr=np.einsum('mii->m',B9[:6]); z[:,6,:6]=SPHI/6*(v['Zhf']+v['dv']*tr[None]); z[:,6,6]=v['Zff'][:,0]; return z
    K=lambda v: .5*np.einsum('pk,kii->p',v['S3'],B9[:6])[:,None,None]*np.eye(3)[None]-mat('S3')(v)
    maps=dict(P=(mat('P'),'eig'),N=(mat('N'),'op'),kap=(vec('kap'),'fro'),si=(vec('si'),'fro'),p=(vec('p'),'fro'),b=(vec('b'),'fro'),ci=(vec('ci'),'fro'),gam=(vec('gam'),'fro'),del_=(vec('del'),'fro'),G=(vec('G'),'fro'),H=(mat('H'),'op'),cd=(lambda v: 3*v['p']-2*v['si'],'fro'),s2z=(lambda v: v['s2z'][:,0],'abs'),v1=(lambda v: v['v1'][:,0],'abs'),dv=(lambda v: v['dv'][:,0],'abs'),v2=(lambda v: v['v2'][:,0],'abs'),T2=(lambda v: 28*v['v1'][:,0]+37/3*v['dv'][:,0],'abs'),S3=(mat('S3'),'eig'),K=(K,'eig'),Z=(Z,'op'))
    r,ev,L=scanpoly(F,maps,7.0); say('grid values (min,max)',{k:(round(a,4),round(b,4)) for k,(a,b) in r.items()},'loss %.4f'%L,'evaluation errors %.1e'%max(ev.values())); ev=max(ev.values())*100
    o['P']=rng(r['P'],L,e['P'],ev); cZ=np.linalg.norm(ZT.reshape(36,6),2)
    for k in ('N','kap','si','p','b','ci','gam','G','H'): o[k]=sup(r[k],L,e[k]+ev)
    o['del']=sup(r['del_'],L,e['del']+ev); o['cd']=sup(r['cd'],L,3*e['p']+2*e['si']+ev); o['s2z']=rng(r['s2z'],L,e['s2z'],ev)
    for k in ('v1','dv','v2'): a=rng(r[k],L,e[k],ev); o[k]=max(abs(a[0]),abs(a[1]))
    a=rng(r['T2'],L,28*e['v1']+37/3*e['dv'],ev); o['T2']=max(abs(a[0]),abs(a[1])); a=rng(r['S3'],L,e['S3'],ev); o['ricmin'],o['ricmax']=a; a=rng(r['K'],L,(1+q3/2)*e['S3'],ev); o['K']=max(abs(a[0]),abs(a[1])); o['Z']=sup(r['Z'],L,cZ*e['S3']+e['v1']+e['Zhf']/SPHI+SPHI*(e['Zhf']+q3*e['dv'])/6+e['Zff']+ev)
    o['sM']=2*S['N'].sup      # |M|_F <= 2|N|_F
    # s^2 det Y = sigma_h^2 , s z^3
    Y,z,s=D['Y'],D['z'],D['s']; det=lambda Y: es('abc,a...,b...,c...->...',eps,Y[:,0],Y[:,1],Y[:,2])
    f=node(lambda d: (d['s'][0]*d['s'][0])*det(d['Y'][0]),dict(s=(s,0),Y=(Y,0)),'S',0,0,48,2*s.n+3*Y.n,r=2.0,Dq=2*48+60,name='s^2 det Y'); r2_,ev2,L2=scanpoly(dict(f=f),dict(f=(lambda v: v['f'][:,0],'abs')),12.0); a=rng(r2_['f'],L2,f.eps,1e-9); o['sigh']=(a[0]**.5,a[1]**.5)
    f=node(lambda d: d['a'][0]*d['z'][0],dict(a=(X['s2z'],0),z=(z,0)),'S',0,0,48,X['s2z'].n+z.n,r=2.0,Dq=160,name='s z^3'); r2_,ev2,L2=scanpoly(dict(f=f),dict(f=(lambda v: v['f'][:,0],'abs')),12.0); a=rng(r2_['f'],L2,f.eps,1e-9); o['sz3']=a
    r2_,ev2,L2=scanpoly(dict(f=D['z'].trunc(48)),dict(f=(lambda v: v['f'][:,0],'abs')),12.0); a=rng(r2_['f'],L2,D['z'].trunc(48).eps,1e-9); o['z']=a; r2_,ev2,L2=scanpoly(dict(f=s),dict(f=(lambda v: v['f'][:,0],'abs')),20.0); o['s']=rng(r2_['f'],L2,0.,1e-9)
    json.dump(o,open(sys.argv[4],'w'),indent=1); print(json.dumps(o,indent=1)); say('done')
