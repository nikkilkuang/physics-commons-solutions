"""In-sample (FIT) vs held-out (HO) background tail of a trained net."""
import sys,time;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, nets, trainlib, data, suite
torch.set_num_threads(16)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');ho,va,fit=data.parts(h)
fi=np.where(fit)[0][:2017541]
X=np.ascontiguousarray(x[fi])
for rid in sys.argv[1:]:
    ck=torch.load(f'/workspace/runs/{rid}/net.pt',weights_only=False);a=ck['args'];import json
    net={'set':nets.SetNet,'mp':nets.MPNet}[a['net']](len(a['classes'].split(','))+1,**json.loads(a['kw']))
    net.load_state_dict(ck['state']);t=time.time()
    lf=trainlib.logratios(net,X);np.save(f'/workspace/runs/{rid}/logr_fit2M.npy',lf.astype(np.float32))
    lb=np.load(f'/workspace/runs/{rid}/logr.npz')['bkg'].astype(np.float64)
    out=[]
    for a_,nm in ((0,'meanlog'),(1,'equal')):
        f=lambda l:(l.mean(1) if a_==0 else suite.composite(l,np.ones(l.shape[1])/l.shape[1]))
        sb=np.sort(f(lb))[::-1];sf=f(lf)
        for k in (10,20,50,100,200,1000,10000): out.append(f'{nm} k={k}: FIT/HO={(sf>sb[k]).sum()/k:.2f}')
    print(rid,'%.0fs'%(time.time()-t),out,flush=True)
