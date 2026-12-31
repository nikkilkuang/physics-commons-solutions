"""Validation of generator v6 (background only), in addition to check_v5.py: jets that survive the cleaning around placed leptons, unchanged events, SWAP content."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, time, importlib.util
torch.set_num_threads(8)
sp=importlib.util.spec_from_file_location('synth_v5','/workspace/code/dev/old_generators/synth_v5.py');v5=importlib.util.module_from_spec(sp);sp.loader.exec_module(v5)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');fi=np.where(h>=35)[0]
raw=torch.from_numpy(np.array(x[fi[:1500000]]));real=torch.from_numpy(np.array(x[fi[1500000:3500000]]))
S=synth.Synth(raw,7);O=v5.Synth(raw,7);a=S.activity;print('activity pool',len(a),'quantiles of e 50/90/99/99.9 %',[round(float(v),1) for v in torch.quantile(a[:,0],torch.tensor([.5,.9,.99,.999]))])
print('placed leptons: rate of jets that survive the cleaning, not last / last in slot order (jets within 0.05 not stored)')
for p in (13,17,22,27,35,50,80,150):
    n=400000;pt=torch.zeros(n,4);pt[:,0]=p;z=torch.zeros(n,4);k=torch.zeros(n,4,dtype=torch.long);k[:,0]=1;k[:,1]=1;pt[:,1]=1.
    r=[]
    for last in (1,0):
        q,own=S.activity_jets(pt,z,z,k*(torch.arange(4)==0),torch.full((n,),last));s=q[:,0,0]>0;r.append((100*float(s.float().mean()),float((q[s,0,0]/p-1).median()),float(torch.sqrt(q[s,0,1]**2+q[s,0,2]**2).median())))
    q,own=S.activity_jets(pt,z,z,2*k*(torch.arange(4)==0),torch.full((n,),1));h2=100*float((q[:,0,0]>0).float().mean())
    print(f'  pT {p}: {r[0][0]:.2f} % (median e/p {r[0][1]:.2f}, offset {r[0][2]:.3f}) / {r[1][0]:.2f} % ({r[1][1]:.2f}, {r[1][2]:.3f}); hidden jet of a lepton that was last: {h2:.2f} %')
def near(e):                                           # leptons (cleaned events with >= 2 leptons) with a surviving jet within 0.4, by pT
    c=synth.blocks(data.clean,e,bs=50000);c=c[(c[:,3:27:3]>0).sum(1)>=2];p,et,f=c[:,3::3],c[:,4::3],c[:,5::3];d=synth.blocks(lambda u,v,w:((synth.dr2(u[:,:8],v[:,:8],u[:,8:],v[:,8:])<.16)&(w[:,None,8:]>0)).any(2),et,f,p,bs=50000);on=p[:,:8]>0
    lead=torch.zeros_like(on);lead[torch.arange(len(p)),p[:,:8].argmax(1)]=True
    return ' '.join(f'{lo}-{hi}: {100*float(d[q].float().mean()):.2f}' for lo,hi in ((12,20),(20,30),(30,40),(40,60),(60,100),(100,1000)) for q in [on&(p[:,:8]>=lo)&(p[:,:8]<hi)] if int(q.sum())>200)
print('leptons with a surviving jet in dR < 0.4, % by lepton pT, events with >= 2 leptons (real: mostly non-prompt soft leptons)');print('  real   ',near(real))
for f in ('A1','A2','A3','O2','O3','S','K','V'): t=time.time();e=S.make(f,200000);t=time.time()-t;print(f'  {f} v6  ',near(e),f' [{t/2:.1f} s per 100k]');print(f'  {f} v5  ',near(O.make(f,200000)),flush=True)
# identity: events that come through are unchanged
n=200000;g=torch.Generator().manual_seed(3);i=torch.randint(0,len(S.x),(n,),generator=g);S.g.manual_seed(3);e=synth.blocks(lambda j:S.identity(len(j)),i,bs=n);c=data.clean(e);b=S.x[i];print('identity: kept',len(e),'of',n,'| max abs difference after cleaning',float((c-b).abs().max()) if len(c)==len(b) else 'lengths differ')
# SWAP: what changed
for nm,G in (('v5',O),('v6',S)):
    e=data.clean(G.make('S',200000));key=lambda c:torch.round(torch.sort(c[:,3::3],1).values*1000)
    nl=(e[:,3:27:3]>0).sum(1);print(nm,'S: lepton multiplicity 1/2/3/4+',[round(float((nl==k).float().mean()),3) for k in (1,2,3)]+[round(float((nl>=4).float().mean()),3)],'jets',round(float((e[:,27::3]>0).sum(1).float().mean()),2),'median MET',round(float(e[:,0].median()),1))
