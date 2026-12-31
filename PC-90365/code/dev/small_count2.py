import sys;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/task')
import torch, nets, export, check
torch.set_num_threads(1)
for kw in ({'d':16,'h':24,'top':(38,)},{'d':20,'h':28,'top':(32,),'use':'ljp'},{'d':16,'h':28,'top':(44,),'use':'ljp'},{'d':16,'h':24,'top':(32,24),'use':'ljp'},{'d':16,'h':24,'top':(48,),'use':'ljp'},{'d':12,'h':24,'top':(48,)},{'d':16,'h':20,'top':(44,)},{'d':12,'h':20,'top':(40,24)},{'d':12,'h':24,'top':(32,24)},{'d':10,'h':24,'top':(40,24)}):
    n=nets.SetNet(1,**kw);export.export(export.Student(n),'tmp/small.onnx',chunks=1);i,e=check.inspect_model('tmp/small.onnx');print(kw,'params',sum(p.numel() for p in n.parameters()),'stored',i['params'] if e is None else e)
