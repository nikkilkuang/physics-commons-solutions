import sys,time,resource;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/workspace')
import numpy as np, torch, nets, store, export, trainlib, onnxruntime as ort
import code_inspect as CI
from synth import Synth
torch.set_num_threads(4)
which=sys.argv[1]
x=np.load('/workspace/scratch/ho_bkg.npy',mmap_mode='r')
xx=torch.from_numpy(x[:20000].copy())
torch.manual_seed(1);n={'set':nets.SetNet,'mp':nets.MPNet}[which](8);st=store.build(n.pre,xx,keys=n.keys);n.fit_norm(st)
m=export.Score([n],export.LogSumExp(np.log(np.ones(7)/7)))
p=f'/workspace/scratch/test_{which}.onnx';export.export(m,p,chunks=int(sys.argv[2]))
big=np.ascontiguousarray(x[:262144*2])
r0=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
t=time.time();print(CI.inspect(p,big[:262144]));print('run %.1fs for 262144, RSS before %.2f GB peak %.2f GB'%(time.time()-t,r0,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
import check as C
s=C.run_model(p,{'b':big[:20000]})['b'];print('small batches',[C.run_model(p,{'b':big[:k]})['b'].shape for k in (1,5,37)])
with torch.no_grad(): a=m(xx).numpy()
print('max |onnx - torch|',np.abs(a-s).max())
