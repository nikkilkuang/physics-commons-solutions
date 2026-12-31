"""Information only: networks trained with generator v5 evaluated on suite v6 (same held-out background)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, json, nets, trainlib, suite, os
torch.set_num_threads(3);D=suite.load()
for r in sys.argv[1:]:
    a=torch.load(f'/workspace/runs/{r}/net.pt',weights_only=False);cls=a['args']['classes'].split(',');n=nets.SetNet(len(cls)+1,**json.loads(a['args']['kw']));n.load_state_dict(a['state']);n.eval()
    o=f'/workspace/runs/{r}_on6';os.makedirs(o,exist_ok=True);old=np.load(f'/workspace/runs/{r}/logr.npz')
    np.savez(f'{o}/logr.npz',bkg=old['bkg'],**{k:trainlib.logratios(n,D[k]).astype(np.float32) for k in suite.FAMILIES+suite.STRESS});print(r,'done',flush=True)
