import os,sys; os.environ['JAX_PLATFORMS']='cpu'; os.environ['OPENBLAS_NUM_THREADS']='2'; sys.path.insert(0,'/workspace/code')
import numpy as np, gen, glob, ghostramp as gr, enum_closings as ec
X,P,V,S=[],[],[],[]
for f in ['/workspace/runs/th_calib/semi1.npz']+sorted(glob.glob('/workspace/runs/sm_*/semi.npz')):
    z=np.load(f); w=z['why'] if 'why' in z.files else np.full(len(z['phi']),3); k=(w>0)&(z['phi']<-22.8553)&(z['viol']<3e-3); X.append(z['x'][k]); P.append(z['phi'][k]); V.append(z['viol'][k]); S+=[os.path.basename(os.path.dirname(f))+':%d'%i for i in np.where(k)[0]]
X,P,V=map(np.concatenate,(X,P,V)); S=np.array(S); D=gen.desc(X); R=[]
for i in np.argsort(P):
    if all(gen.ddist(D[i],D[r][None]).min()>0.02 or abs(P[i]-P[r])>0.01 for r in R): R.append(i)
print(len(P),'->',len(R))
for r in R:
    ks=gr.crossings(X[r][:396].reshape(4,3,33))[0]; nc=len(list(ec.combos(X[r],128,np.random.default_rng([19,int(r)])))); print('%.4f %.1e %s d(first) %.3f n %d crossings %s combos %d'%(P[r],V[r],S[r],gen.ddist(D[r],D[R[0]][None]).min(),sum((gen.ddist(D,D[r][None]).reshape(-1)<0.02)&(abs(P-P[r])<0.01)) if False else 0,[(a['i'],a['j'],a['G'],round(a['d'],3)) for a in ks],nc))
np.savez('/workspace/runs/th_calib/semi_low.npz',x=X[R],phi=P[R],viol=V[R],fam=np.arange(len(R)),src=S[R])
