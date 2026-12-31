import sys;sys.path.insert(0,'/workspace/code')
import torch, nets, export, json, numpy as np, onnxruntime as ort
torch.set_num_threads(3)
d=torch.load('/workspace/runs/D1v3-w/net.pt');a=d['args'];n=nets.SetNet(9,**json.loads(a['kw']));n.load_state_dict(d['state']);n.eval()
s=export.Score([[n]],export.LogSumExp(torch.zeros(8))).eval()
x=torch.from_numpy(np.array(np.load('ho_bkg.npy',mmap_mode='r')[:200000]))
so=ort.SessionOptions();so.intra_op_num_threads=3
S=ort.InferenceSession('tmp/d1.onnx',so,providers=['CPUExecutionProvider'])
y=np.concatenate([S.run(None,{'x':x[i:i+65536].numpy()})[0] for i in range(0,len(x),65536)])
with torch.no_grad():
    t=torch.cat([s(x[i:i+65536]) for i in range(0,len(x),65536)]).numpy()
    n64=nets.SetNet(9,**json.loads(a['kw']));n64.load_state_dict(d['state']);n64=n64.double().eval();s64=export.Score([[n64]],export.LogSumExp(torch.zeros(8))).double().eval()
    r=torch.cat([s64(x[i:i+65536].double()) for i in range(0,len(x),65536)]).numpy()
for nm,u in (('onnx-torch',y-t),('torch-f64',t-r),('onnx-f64',y-r)):
    u=np.abs(u);print(nm,'median %.2g p99 %.2g p99.99 %.2g max %.2g'%(np.median(u),np.quantile(u,.99),np.quantile(u,.9999),u.max()),'n>1e-5',(u>1e-5).sum())
i=np.argsort(-np.abs(y-t))[:6]
np.set_printoptions(precision=5,suppress=True,linewidth=200)
for k in i:
    e=x[k].numpy().reshape(19,3);print('diff',y[k]-t[k],'score',t[k],'f64',r[k]);print(e[e[:,0]>0])
