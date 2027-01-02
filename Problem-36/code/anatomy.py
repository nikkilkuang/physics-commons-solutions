import os,sys; os.environ['JAX_PLATFORMS']='cpu'; os.environ['OPENBLAS_NUM_THREADS']='2'; sys.path.insert(0,'/workspace/code')
import numpy as np, gen, gather, fineclass
X,P=[],[]
import glob
for f in ['runs/th_calib/semi1.npz']+sorted(glob.glob('/workspace/runs/sm_*/semi.npz')):
    z=np.load(f if f[0]=='/' else '/workspace/'+f); ok=(z['phi']<-22.3)&(z['viol']<3e-3)
    if 'why' in z.files: ok&=np.isin(z['why'],(2,3))
    X.append(z['x'][ok]); P.append(z['phi'][ok])
X=np.concatenate(X); P=np.concatenate(P); D=gen.desc(X); R=[]
for i in np.argsort(P):
    if all(gen.ddist(D[i],D[r][None]).min()>0.06 or abs(P[i]-P[r])>0.05 for r in R): R.append(i)
t=np.arange(512)*2*np.pi/512; K=np.arange(1,17); M=np.zeros((512,33)); M[:,0]=1; M[:,1::2]=np.sin(np.outer(t,K)); M[:,2::2]=np.cos(np.outer(t,K))
def images(g):  # four symmetric copies (group): rot by pi, flip
    out=[g, g*np.array([-1,-1,1.]), g*np.array([1,-1,-1.]), g*np.array([-1,1,-1.])]; return out
def norm(phi): return (phi+np.pi)%(2*np.pi)-np.pi
import sys
R=[r for r in R if (sys.argv[1] in gather.label(X[r][None])[0])]
for r in R[:int(sys.argv[2])]:
    x=X[r]; c=x[:396].reshape(4,3,33); cur=np.r_[1,x[396:]]; W=np.asarray(fineclass.windings_fast(x[None])[0]); L=gen.lengths(x[None])[0]; print('%.3f J %.3e'%(P[r],np.exp(P[r])), gather.label(x[None])[0])
    for i in np.argsort(-L):
        g=(M@c[i].T); big=np.abs(W[i]).sum()>0
        if big:
            # choose the image whose outboard crossing of the midplane lies in phi in [0,pi/2]
            best=None
            for G,h in enumerate(images(g)):
                R_=np.hypot(h[:,0],h[:,1]); ph=np.arctan2(h[:,1],h[:,0]); z_=h[:,2]; s=np.where(np.sign(z_)!=np.sign(np.roll(z_,-1)))[0]; cr=[(round(float(R_[a]),2),round(float(np.degrees(ph[a])))) for a in s]; o=[q for q in cr if q[0]>1.0]; n=[q for q in cr if q[0]<=1.0]
                k=(0 if o and 0<=o[0][1]<=90 else 1, G)
                if best is None or k<best[0]: best=(k,o,n,np.array([ [round(float(R_[a]),2), round(float(np.degrees(ph[a]))), round(float(z_[a]),2)] for a in (z_.argmax(), z_.argmin())]).tolist())
            print('   large  I %.2f L %.2f turns %s  outboard crossings (R,phi) %s inboard %s top/bottom %s'%(cur[i],L[i],W[i].tolist(),best[1],best[2],best[3]))
        else:
            q=g.mean(0); n=np.zeros(3)
            for a in range(512): n+=np.cross(g[a]-q,g[(a+1)%512]-q)
            n/=np.linalg.norm(n); best=None
            for G,S in enumerate((np.array([1,1,1.]),np.array([-1,-1,1.]),np.array([1,-1,-1.]),np.array([-1,1,-1.]))):
                Q=q*S; ph=np.degrees(np.arctan2(Q[1],Q[0])); nn=n*S*(1 if G<2 else -1)     # current sense: the flip reverses the current
                if 0<=ph<=90: best=(ph,Q,nn)
            ph,Q,nn=best; er=np.array([Q[0],Q[1],0])/np.hypot(Q[0],Q[1]); ep=np.array([-er[1],er[0],0]); print('   small  I %.2f L %.2f  centre R %.2f phi %.0f Z %.2f  normal (R,phi,Z) %s'%(cur[i],L[i],np.hypot(Q[0],Q[1]),ph,Q[2],np.round([nn@er,nn@ep,nn[2]],2)))
