"""own first-law net: offsets of all runs from one weighted least-squares problem (shared points, points on legs, crossings); own seeds; own S*; comparison with rows_*.json
usage: python3 net_own.py DATA_DIR OUTDIR"""
import sys,json,os,re,numpy as np; sys.argv=[sys.argv[0]]+sys.argv[1:]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from own import *
from scipy.optimize import lsq_linear
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr
DD,OUT=sys.argv[1],sys.argv[2]
SKIPRING=[t for t in RING if re.match(r'(Q|W|ZA)',t) or re.match(r'A(140|150|170|200|240|280|350)$',t)]
SKIPSAT=[t for t in SAT if re.match(r'(QS|SA38f)',t)]
TRIM={'A102b':.99,'A103':.99,'A105':1.02,'A107':1.02,'A110':1.03,'A115':1.04,'A120':1.02,'A130':.99}
def fam(T,drop):
    out={}
    for t in T:
        if t in drop: continue
        L=[r for r in load(t) if r['kap']>TRIM.get(t,0)]
        # first record outside the cut acts only as link (anchor)
        C=cut(L); 
        if not C: print('empty after cut',t); continue
        i=next(k for k,r in enumerate(L) if r is C[0] or r==C[0])
        if i>0: C=[dict(L[0],anchor=True)]+C if i==1 else C
        # remove consecutive duplicates of the same point (keep the last)
        D=[]
        for r in C:
            if D and np.abs(x(r)-x(D[-1])).max()<1e-9: D[-1]=r
            else: D.append(r)
        out[t]=D
    return out
def slopes(L,X):
    """dPhi/ds on the leg that ends/starts at each point"""
    return None
def legs_of(X):
    out=[]; n=len(X)
    for i in range(n-1):
        if np.linalg.norm(X[i+1]-X[i])>1e-9: out.append(i)
    return out
def dphi(r,d): return -(r['S']*r['kap']*d[0]/(2*pi)+r['J1']*(r['O1']-1)*d[1]+r['J2']*d[2])
def herm(L,X,ph,i,s,h,d):
    a,b=L[i],L[i+1]; f0,f1=ph[i],ph[i+1]; g0,g1=dphi(a,d)*h,dphi(b,d)*h; t=s/h
    return f0*(1+2*t)*(1-t)**2+g0*t*(1-t)**2+f1*t*t*(3-2*t)+g1*t*t*(t-1)
def solve(R,seeds,cross=True):
    T=list(R); idx={t:i for i,t in enumerate(T)}; X={t:np.array([x(r) for r in R[t]]) for t in T}; ph={t:integ(R[t]) for t in T}; eq=[]
    for t in T:
        for u in T:
            if u==t: continue
            Xu=X[u]; 
            for k,p in enumerate(X[t]):
                d=np.abs(Xu-p).max(1); j=int(d.argmin())
                if d[j]<1e-6:
                    if u>t: eq.append((t,u,ph[u][j]-ph[t][k],'pt',p))
                    continue
                for i in legs_of(Xu):
                    e=Xu[i+1]-Xu[i]; h=np.linalg.norm(e); d_=e/h; s=(p-Xu[i])@d_
                    if 0<s<h and np.abs(Xu[i]+s*d_-p).max()<2e-5: eq.append((t,u,herm(R[u],Xu,ph[u],i,s,h,d_)-ph[t][k],'leg',p)); break
    if cross:
        have={tuple(sorted(q[:2])) for q in eq}
        for a,t in enumerate(T):
            for u in T[a+1:]:
                Xt,Xu=X[t],X[u]
                if (Xt.max(0)<Xu.min(0)-1e-6).any() or (Xu.max(0)<Xt.min(0)-1e-6).any(): continue
                for i in legs_of(Xt):
                    for j in legs_of(Xu):
                        A=np.c_[Xt[i+1]-Xt[i],-(Xu[j+1]-Xu[j])]; b=Xu[j]-Xt[i]; G=A.T@A
                        if np.linalg.det(G)<1e-6*G[0,0]*G[1,1]: continue
                        s=np.linalg.solve(G,A.T@b)
                        if (s>1e-6).all() and (s<1-1e-6).all() and np.abs(A@s-b).max()<1e-7:
                            h1=np.linalg.norm(A[:,0]); h2=np.linalg.norm(A[:,1]); p=Xt[i]+s[0]*A[:,0]
                            eq.append((t,u,herm(R[u],Xu,ph[u],j,s[1]*h2,h2,-A[:,1]/h2)-herm(R[t],Xt,ph[t],i,s[0]*h1,h1,A[:,0]/h1),'x',p))
    # scale of Phi at the point: estimated from flat-like formula TS+(...)~; use (T S + O1 J1)/2 as weight
    def scale(t,p):
        k=int(np.abs(X[t]-p).max(1).argmin()); r=R[t][k]; return .5*(r['kap']*r['S']/(2*pi)+ (r['O1']-1)*r['J1'])
    rowsA=[];rhs=[]; I=[];J=[];V=[]
    n=0
    for t,u,v,k,p in eq:
        w=1/(1e-4*scale(t,p)); I+=[n,n];J+=[idx[t],idx[u]];V+=[w,-w]; rhs.append(v*w); n+=1
    for t,k,val,rel in seeds:
        w=1/(rel*val); I.append(n);J.append(idx[t]);V.append(w);rhs.append((val-ph[t][k])*w);n+=1
    A=coo_matrix((V,(I,J)),shape=(n,len(T))).toarray(); c,_,rk,_=np.linalg.lstsq(A,np.array(rhs),rcond=1e-13)
    # connected component of the seeds
    con={s[0] for s in seeds}
    while True:
        new={b for a,b in [(q[0],q[1]) for q in eq]+[(q[1],q[0]) for q in eq] if a in con}-con
        if not new: break
        con|=new
    Phi={t:ph[t]+c[idx[t]] for t in T if t in con}; res=[(t,u,k,p,(c[idx[t]]-c[idx[u]]-v),scale(t,p)) for t,u,v,k,p in eq if t in con]
    return Phi,res,[t for t in T if t not in con],len(eq),c,idx,ph
def finish(R,Phi):
    out={}
    for t in Phi:
        L=[]
        for r,f in zip(R[t],Phi[t]):
            if 'anchor' in r: continue
            T=r['kap']/(2*pi); d=f+T*r['S']+(r['O1']-1)*r['J1']+(r['O2']-1)*abs(r['J2']); s,p=sstar(d,r['J1'],r['J2'])
            if p==0: s=brute(d,abs(r['J1']),abs(r['J2']))
            L.append(dict(kap=r['kap'],O1=r['O1'],O2=r['O2'],S=r['S'],J1=r['J1'],J2=r['J2'],Phi=f,E=d+r['J1']+abs(r['J2']),d=d,Sst=s,phase=p,ratio=r['S']/s,z=z(r),kerr=r['kerr'],n=r['n'],**({'Sc':r['Sc']} if 'Sc' in r else {})))
        out[t]=L
    return out
if __name__=='__main__':
    R=fam(RING,SKIPRING); seeds=[]
    for t in ('L15','L17','L19','L21','L23','L26','L30','L36','L45'): seeds.append((t,0,seed(R[t][0]),5e-3)); print('seed',t,'%.3f %.3f Phi %.6f  S/Sflat %.3f J/Jflat %.3f'%(R[t][0]['kap'],R[t][0]['O1'],seeds[-1][2],R[t][0]['S']*R[t][0]['O1']**3/flatring(R[t][0]['kap']/R[t][0]['O1'])[0],R[t][0]['J1']*R[t][0]['O1']**3/flatring(R[t][0]['kap']/R[t][0]['O1'])[1]))
    Phi,res,un,neq,c,idx,ph=solve(R,seeds); print('ring runs',len(R),'attached',len(Phi),'not attached',un,'equations',neq)
    for t,k,v,_ in seeds: print('   seed residual',t,'%.2e'%((Phi[t][k]-v)/v))
    Q=finish(R,Phi); json.dump(Q,open(OUT+'/rings_own.json','w'))
    rel=[]
    for t,u,k,p,d,s in res:
        i=int(np.abs(np.array([x(r) for r in R[t]])-p).max(1).argmin()); rel.append((abs(d/Phi[t][i]),t,u,k,p[2]))
    for lab,f in (('one spin',lambda q:q[4]==0),('two spins',lambda q:q[4]>0)):
        v=np.array([q[0] for q in rel if f(q)]); print(lab,'link residuals relative to Phi: n',len(v),'median %.1e 95%% %.1e max %.1e'%(np.median(v),np.quantile(v,.95),v.max())); print(sorted([q for q in rel if f(q)],reverse=True)[:5])
