#!/usr/bin/env python3
"""tilt velocities with correct errors: runs of one (D,m,L) set whose seeds differ by a multiple of 4 (< 512) share random streams (see ana.clusters). Velocities of different tilt vectors
 can therefore be correlated too, so the full covariance matrix between tilt vectors is estimated from equal-time blocks. returns (list of tilt vectors u, velocities, covariance)"""
import glob,re,numpy as np,sys
sys.path.insert(0,'./src')
def load(D,m,tags,L,g=8):
    U=[];V=[];S=[]
    for tg in tags.split('+'):
        for f in sorted(glob.glob(f'./data/tilt/{tg}_d{D}m{m}_L{L}_*.txt')):
            hd=open(f).readline(); u=tuple(int(x) for x in re.search(r'_L\d+_([\d_]+?)(\.\d+)?\.txt',f).group(1).split('_')); sd=int(re.search(r'seed=(\d+)',hd).group(1))
            try: x=np.loadtxt(f)
            except Exception: continue
            t=x[:,0]; h=x[:,1:]; n=(len(t)-1)//g*g; idx=np.arange(0,n+1,g); dv=(np.diff(h[idx],axis=0)/np.diff(t[idx])[:,None]).mean(1); U.append(u); V.append(((h[idx[-1]]-h[0])/(t[idx[-1]]-t[0])).mean()); S.append((sd,dv,(t[idx[-1]]-t[0])*h.shape[1]))
    n=len(U); C=np.zeros((n,n))
    for i in range(n):
        C[i,i]=S[i][1].var(ddof=1)/len(S[i][1])
        for j in range(i):
            if (S[i][0]-S[j][0])%4==0 and abs(S[i][0]-S[j][0])<512:
                k=min(len(S[i][1]),len(S[j][1])); a=S[i][1][:k]-S[i][1][:k].mean(); b=S[j][1][:k]-S[j][1][:k].mean(); C[i,j]=C[j,i]=(a*b).sum()/(k-1)/np.sqrt(len(S[i][1])*len(S[j][1]))
    uu=sorted(set(U)); A=np.array([[1.0 if U[i]==q else 0 for i in range(n)] for q in uu]); w=1/np.diag(C); W=A*w; W/=W.sum(1,keepdims=True); v=W@np.array(V); CC=W@C@W.T; ev,Q=np.linalg.eigh(CC/np.sqrt(np.outer(np.diag(CC),np.diag(CC)))); d=np.sqrt(np.diag(CC)); CC=(Q*np.maximum(ev,.05))@Q.T*np.outer(d,d); return [np.array(q)/L for q in uu],v,CC
if __name__=='__main__':
    D,m,tags,L=int(sys.argv[1]),sys.argv[2],sys.argv[3],int(sys.argv[4]); u,v,C=load(D,m,tags,L); e=np.sqrt(np.diag(C)); R=C/np.outer(e,e)
    for q,a,b in zip(u,v,e): print(' '.join('%.3f'%x for x in q),'%.7f +- %.7f'%(a,b))
    print('largest correlation between tilt vectors %.2f, mean %.3f'%((R-np.eye(len(v))).max(),(R.sum()-len(v))/(len(v)*(len(v)-1))))
