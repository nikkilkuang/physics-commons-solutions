"""Efficiency of the v4 and v3 networks (trained with all SM events) for synthetic events with a NEW lepton pair closer than dR 0.4 (faithful merged jet), against all events of the family."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, nets, trainlib, json, data, cmp2, synth
class Synth5(synth.Synth):
    only_pairs=False
    def merged_jets(self,pt,eta,phi,kind,near,pair):
        self.nm=len(pt);return super().merged_jets(pt,eta,phi,kind,near,pair)
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');ho=np.where(h<30)[0]
F0=synth.Synth.finish
def fin(self,soft,pt,eta,phi,kind,origin,jets_only=False,veto=None):
    if self.only_pairs:
        on=(kind==1)|(kind==2);d=synth.dr2(eta,phi,eta,phi);new=((d<.16)&on[:,:,None]&on[:,None]&(origin[:,:,None]!=origin[:,None])).any(2).any(1);veto=~new if veto is None else veto|~new
    return F0(self,soft,pt,eta,phi,kind,origin,jets_only,veto)
Synth5.finish=fin
S=Synth5(torch.from_numpy(np.array(x[ho[:600000]])),11)
E={}
for f in ('A1','A2','A3','O2','O3'):
    S.only_pairs=False;E[f]=S.make(f,60000);S.only_pairs=True;E[f+' new pair']=S.make(f,20000);S.only_pairs=False
def pairdr(e):
    c=data.clean(e);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt[:,:8]>0;d=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8]));d=torch.where(on[:,:,None]&on[:,None]&(torch.triu(torch.ones(8,8),1)>0),d,9.0);return d.flatten(1).min(1).values,on.sum(1)
def load(rs):
    M=[]
    for r in rs: d=torch.load(f'/workspace/runs/{r}/net.pt');n=nets.SetNet(9,**json.loads(d['args']['kw']));n.load_state_dict(d['state']);M.append(n.eval())
    return M
for nm,rs in (('v4',['D1v4-w-s1000','D1v4-w-s1001']),('v5',['D1v5-w-s1000','D1v5-w-s1001'])):
    M=load(rs);b,_=cmp2.load('+'.join(rs));sb=cmp2.lse(b['bkg'],np.zeros(8),.5);t=np.sort(sb)[::-1][[20,201]]
    print(nm,'thresholds',t)
    for k,e in E.items():
        s=cmp2.lse(sum(trainlib.logratios(m,e.numpy()) for m in M)/len(M),np.zeros(8),.5);r,nl=pairdr(e);r=r.numpy()
        line=f'  {k:12s} 1e-5: {100*(s>t[0]).mean():.2f} %  1e-4: {100*(s>t[1]).mean():.1f} %'
        if 'new pair' in k: line+=' | by pair dR: '+' '.join(f'{lo}-{hi}: {100*(s[(r>=lo)&(r<hi)]>t[0]).mean():.1f}/{100*(s[(r>=lo)&(r<hi)]>t[1]).mean():.0f}' for lo,hi in ((0,.05),(.05,.1),(.1,.2),(.2,.3),(.3,.4)))
        print(line,flush=True)
