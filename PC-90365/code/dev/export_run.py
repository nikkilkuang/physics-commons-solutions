"""export_run.py out.onnx run1+run2+... : exports the equal-weight composite of an ensemble of development runs."""
import sys;sys.path.insert(0,'/workspace/code')
import torch, nets, export, json
torch.set_num_threads(4)
def load(r):
    d=torch.load(f'/workspace/runs/{r}/net.pt');a=d['args'];n=nets.SetNet(len(a['classes'].split(','))+1,**json.loads(a['kw']));n.load_state_dict(d['state']);return n.eval()
M=[load(r) for r in sys.argv[2].split('+')];F=M[0].rho[-1].out_features-1
s=export.Score([M],export.PowerMean(F,float(sys.argv[4]) if len(sys.argv)>4 else 0.5)).eval();export.export(s,sys.argv[1],chunks=int(sys.argv[3]) if len(sys.argv)>3 else 8)
import numpy as np
x=torch.from_numpy(np.array(np.load('/workspace/scratch/ho_bkg.npy',mmap_mode='r')[:200000]));print(export.verify(s,sys.argv[1],x))
