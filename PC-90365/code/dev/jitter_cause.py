"""Events whose score changes by more than 0.1 when every value is changed by a relative 1e-4: which discrete decision of the graph flipped?"""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, onnxruntime as ort, data, synth
so=ort.SessionOptions();so.intra_op_num_threads=4;S=ort.InferenceSession('/workspace/final/seed1/model.onnx',so,providers=['CPUExecutionProvider'])
sc=lambda x:np.concatenate([S.run(None,{'x':x[i:i+50000].astype(np.float32)})[0].ravel() for i in range(0,len(x),50000)])
b=np.load('ho_bkg.npy',mmap_mode='r');s=np.load('/workspace/final/eval/seed1_open_ho_scores.npy');rng=np.random.default_rng(11);n=len(s)
top=np.sort(np.concatenate([np.argpartition(-s,20000)[:20000],rng.integers(0,n,180000)]));x=np.array(b[top],dtype=np.float64);on=x[:,0::3]>0;y=x.copy()
y[:,0::3]*=1+rng.uniform(-1e-4,1e-4,on.shape);y[:,1::3]+=on*rng.uniform(-1e-4,1e-4,on.shape);y[:,2::3]+=on*rng.uniform(-1e-4,1e-4,on.shape)
a,c=sc(x),sc(y);d=np.abs(a-c);k=np.where(d>0.1)[0];print('events',len(d),'median %.1e'%np.median(d),'99%% %.1e'%np.quantile(d,.99),'changed by >0.01:',int((d>.01).sum()),'>0.1:',len(k),'max %.2f'%d.max())
def flags(z):
    z=torch.from_numpy(z[k].astype(np.float32));pt,eta,phi=z[:,3::3],z[:,4::3],z[:,5::3];m=data.lepton_jet_mask(pt,eta,phi)
    lj=synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]);ok=(pt[:,:8,None]>0)&(pt[:,None,8:]>0);ll=synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8]);okl=(pt[:,:8,None]>0)&(pt[:,None,:8]>0)&~torch.eye(8,dtype=torch.bool)
    return m,(lj<.16)&ok,(ll<.16)&okl,(ll<.04)&okl
A,B=flags(x),flags(y);F=[(p!=q).flatten(1).any(1).numpy() for p,q in zip(A,B)]
for n_,f in zip(('jet cleaning decision (dR 0.1 or pT ratio 1.2)','lepton-jet cone 0.4','lepton pair cone 0.4','lepton pair cone 0.2'),F): print(f'  flipped {n_}: {int(f.sum())} of {len(k)}')
none=~np.any(F,0);print('  none of these:',int(none.sum()),'their changes',np.round(d[k][none],2)[:20])
