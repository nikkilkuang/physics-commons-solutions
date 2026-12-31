import sys;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/task')
import torch, nets, export, check
torch.set_num_threads(1)
for nout,d,h,top in ((9,16,24,(32,)),(9,12,20,(48,)),(9,16,20,(40,)),(9,12,24,(40,)),(9,16,24,(32,16)),(2,16,24,(40,)),(2,16,24,(32,16))):
    n=nets.SetNet(nout,d=d,h=h,top=top);s=export.Score([[n]],export.PowerMean(nout-1,0.5)).eval()
    r=[]
    for c in (1,2,4):
        export.export(s,'tmp/small.onnx',chunks=c);i,e=check.inspect_model('tmp/small.onnx');r.append(i['params'] if e is None else e)
    print(nout,d,h,top,'params',sum(p.numel() for p in n.parameters()),'stored (chunks 1,2,4)',r)
