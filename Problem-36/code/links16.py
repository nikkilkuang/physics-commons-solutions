import os,sys,json
os.environ['CUDA_VISIBLE_DEVICES']=''
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='4'
sys.path.insert(0,'/workspace/code'); sys.path.insert(0,'/task')
import numpy as np, coilbase as cb
d=json.load(open('/workspace/submission/coils.json')); c=np.array(d['coils']); cur=np.array(d['currents'])
n=512; b=cb.basis(n)[0]; g=np.einsum('nk,ijk->inj',b,c)     # 4,n,3
# images: nfp 2, stellarator symmetry
Rz=lambda k: np.diag([(-1.0)**k,(-1.0)**k,1.0]); S=np.diag([1.0,-1.0,-1.0])
im=[]
for k in range(2):
    for s in (0,1):
        M=Rz(k)@(S if s else np.eye(3)); im.append((k,s,M))
def link(a,b):
    da=np.roll(a,-1,0)-a; db=np.roll(b,-1,0)-b; ma=a+da/2; mb=b+db/2
    r=ma[:,None]-mb[None]; cr=np.cross(da[:,None],db[None]); return (r*cr).sum(-1).__truediv__((r*r).sum(-1)**1.5).sum()/(4*np.pi)
allc=[(i,k,s,g[i]@M.T) for i in range(4) for k,s,M in im]
L=np.zeros((16,16))
for p in range(16):
    for q in range(p+1,16): L[p,q]=L[q,p]=link(allc[p][3],allc[q][3])
Lr=np.rint(L).astype(int); print('max frac',np.abs(L-Lr).max())
for i in range(4): print('coil',i+1,'length %.2f'%(np.linalg.norm(np.roll(g[i],-1,0)-g[i],axis=1).sum()),'links with images of coil 1..4:',[Lr[4*i,4*j:4*j+4].tolist() for j in range(4)],'R mean %.2f z mean %.2f'%(np.hypot(g[i][:,0],g[i][:,1]).mean(),g[i][:,2].mean()))
print('sum |links| over unordered pairs of the 16 coils',np.abs(np.triu(Lr)).sum())
# connected component
adj=Lr!=0; comp={0}; todo=[0]
while todo:
    p=todo.pop()
    for q in np.flatnonzero(adj[p]):
        if q not in comp: comp.add(int(q)); todo.append(int(q))
print('coils connected by links to coil 1:',len(comp),'of 16'); print('coils linked to none:',[p for p in range(16) if not adj[p].any()])
# axis winding of each coil about z
for i in range(4):
    ph=np.unwrap(np.arctan2(g[i][:,1],g[i][:,0])); print('coil',i+1,'turns around machine axis',round((ph[-1]-ph[0])/(2*np.pi)), 'R range %.2f-%.2f'%(np.hypot(g[i][:,0],g[i][:,1]).min(),np.hypot(g[i][:,0],g[i][:,1]).max()))
