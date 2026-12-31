"""Validation of the generator (background only): soft term, jet copies, overlaps, identity, per family."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('/workspace/scratch/h.npy');ho,va,fit=data.parts(h);fi=np.where(fit)[0]
raw=torch.from_numpy(np.array(x[fi[:400000]]));real=torch.from_numpy(np.array(x[fi[400000:1000000]]))
S=synth.Synth(raw,7);print('soft scale: HT',[round(float(v)) for v in S.ss_x],'median',[round(float(v),1) for v in S.ss_y])
def rep(nm,e):
    c=synth.blocks(data.clean,e,bs=50000);s=synth.blocks(synth.Synth._soft,c,bs=50000);m=torch.sqrt((s*s).sum(1));nj=(c[:,27::3]>0).sum(1);ht=c[:,27::3].sum(1)
    pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt>0
    zero=pairs={'ll':0,'jj':0,'lj0':0}
    r=dict(ll=0,llnojet=0,jj=0,lj0=0)
    for i in range(0,len(c),50000):
        p,e_,f,o=pt[i:i+50000],eta[i:i+50000],phi[i:i+50000],on[i:i+50000];d=synth.dr2(e_,f,e_,f);ok=o[:,:,None]&o[:,None]&torch.triu(torch.ones(18,18,dtype=torch.bool),1)
        nearj=((d[:,:8,8:]<0.16)&o[:,None,8:]).any(2);ll=(d[:,:8,:8]<0.16)&(d[:,:8,:8]>0.04)&ok[:,:8,:8]&(torch.minimum(p[:,:8,None],p[:,None,:8])>15)
        r['ll']+=int(ll.sum());r['llnojet']+=int((ll&~nearj[:,:,None]&~nearj[:,None]).sum());r['jj']+=int(((d[:,8:,8:]<0.1599)&ok[:,8:,8:]).any(2).any(1).sum());r['lj0']+=int(((d[:,:8,8:]<1e-6)&o[:,:8,None]&o[:,None,8:]).any(2).any(1).sum())
    print(f'{nm:5s} |soft| by n_jet',' '.join('%d:%.1f'%(k,m[nj==k].median()) for k in range(8) if (nj==k).sum()>100),'| by HT',' '.join('%d:%.1f'%(a,m[(ht>=a)&(ht<b)].median()) for a,b in ((0,1),(1,30),(30,60),(60,100),(100,200),(200,400),(400,1000)) if ((ht>=a)&(ht<b)).sum()>100),
          '| ll 0.2-0.4 without jet %d of %d; events with jj<0.4 %d; jet at dR=0 %d; n %d'%(r['llnojet'],r['ll'],r['jj'],r['lj0'],len(e)),flush=True)
rep('real',real)
for f in ('I','A1','A2','A3','O2','O3','S','K','V'): rep(f,S.make(f,100000))
# identity: same content as the base event
S.g.manual_seed(3);n=40000
i=torch.randint(0,len(S.x),(n,),generator=torch.Generator().manual_seed(3));S.g.manual_seed(3);e=S.identity(n);c=data.clean(e);b=S.x[i];print('identity: events kept',len(e),'max abs difference after cleaning',float((c[:len(b)]-b[:len(c)]).abs().max()) if len(c)==len(b) else 'lengths differ')
