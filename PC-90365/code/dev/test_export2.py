import sys,time,resource;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/workspace')
import numpy as np, torch, nets, store, export
import code_inspect as CI, check as C
torch.set_num_threads(4)
x=np.load('/workspace/scratch/ho_bkg.npy',mmap_mode='r');xx=torch.from_numpy(x[:20000].copy())
W=dict(d=64,h=96,top=(256,128));ms=[]
for i in range(int(sys.argv[1])):
    torch.manual_seed(i);n=nets.SetNet(8,**W);st=store.build(n.pre,xx,keys=n.keys);n.fit_norm(st);ms.append(n)
torch.manual_seed(9);c=nets.SetNet(8,view='comp',**W);st=store.build(c.pre,xx,keys=c.keys);c.fit_norm(st)
m=export.Score([ms,[c]],export.LogSumExp(np.zeros(14)));p='/workspace/scratch/test2.onnx';export.export(m,p,chunks=8)
big=np.ascontiguousarray(x[:262144]);t=time.time();r=CI.inspect(p,big);print({k:v for k,v in r.items() if k!='ops'},'run %.1fs peak %.2f GB'%(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6))
s=C.run_model(p,{'b':big[:20000]})['b']
with torch.no_grad(): a=m(xx).numpy();b=export.LogSumExp(np.zeros(14))(torch.cat([sum((o:=n(xx))[:,1:]-o[:,:1] for n in ms)/len(ms),(o:=c(xx))[:,1:]-o[:,:1]],1)).numpy()
print('onnx-torch',np.abs(a-s).max(),'shared pre vs separate',np.abs(a-b).max())
