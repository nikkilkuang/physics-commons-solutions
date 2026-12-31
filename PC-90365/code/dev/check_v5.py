"""Validation of generator v5 (background only): soft term, jet copies, overlaps, identity, storage of close lepton pairs, per family."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, time
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('/workspace/scratch/h.npy');ho,va,fit=data.parts(h);fi=np.where(fit)[0]
raw=torch.from_numpy(np.array(x[fi[:400000]]));real=torch.from_numpy(np.array(x[fi[400000:1000000]]))
S=synth.Synth(raw,7);print('soft scale: HT',[round(float(v)) for v in S.ss_x],'median',[round(float(v),1) for v in S.ss_y])
print('copy rate e',[round(float(v),3) for v in S.lj_rate[0]],'mu',[round(float(v),3) for v in S.lj_rate[1]])
def rep(nm,e):
    c=synth.blocks(data.clean,e,bs=50000);s=synth.blocks(synth.Synth._soft,c,bs=50000);m=torch.sqrt((s*s).sum(1));nj=(c[:,27::3]>0).sum(1);ht=c[:,27::3].sum(1)
    r=dict(jj=0,lj0=0,lj=0);P=[]
    for i in range(0,len(c),50000):
        cc=c[i:i+50000];p,e_,f=cc[:,3::3],cc[:,4::3],cc[:,5::3];o=p>0;d=synth.dr2(e_,f,e_,f);ok=o[:,:,None]&o[:,None]
        up=ok&torch.triu(torch.ones(18,18,dtype=torch.bool),1)
        r['jj']+=int(((d[:,8:,8:]<0.1599)&up[:,8:,8:]).any(2).any(1).sum());r['lj0']+=int(((d[:,:8,8:]<1e-6)&o[:,:8,None]&o[:,None,8:]).any(2).any(1).sum());r['lj']+=int(((d[:,:8,8:]<.16)&ok[:,:8,8:]).any(2).any(1).sum())
        # lepton pairs dR<0.4 with both leptons > 12 GeV and exactly this pair: how is it stored?
        a,u,v=torch.where((d[:,:8,:8]<0.16)&up[:,:8,:8]&(torch.minimum(p[:,:8,None],p[:,None,:8])>12))
        R=e[i:i+50000][a];rp,re_,rf=R[:,27::3],R[:,28::3],R[:,29::3];s_=p[a,u]+p[a,v];ax=(p[a,u]*e_[a,u]+p[a,v]*e_[a,v])/s_;af=data.wrap(f[a,u]+p[a,v]/s_*data.wrap(f[a,v]-f[a,u]))
        dj=torch.sqrt((re_-ax[:,None])**2+data.wrap(rf-af[:,None])**2);dj=torch.where(rp>0,dj,9.0);w,k=dj.min(1)
        near=((d[a,u,8:]<0.16)&o[a,8:])|((d[a,v,8:]<0.16)&o[a,8:]);P.append(torch.stack([torch.sqrt(d[a,u,v]),(w<0.1).float(),torch.gather(rp,1,k[:,None])[:,0]/s_,near.any(1).float()],1))
    P=torch.cat(P)
    print(f'{nm:5s} |soft| by n_jet',' '.join('%d:%.1f'%(k,m[nj==k].median()) for k in range(8) if (nj==k).sum()>100),'| by HT',' '.join('%d:%.1f'%(a,m[(ht>=a)&(ht<b)].median()) for a,b in ((0,1),(1,30),(30,60),(60,100),(100,200),(200,400),(400,1000)) if ((ht>=a)&(ht<b)).sum()>100),
          '| jj<0.4 %d; jet at dR=0 %d; events with a lepton at a jet %.4f; n %d'%(r['jj'],r['lj0'],r['lj']/len(e),len(e)))
    print('      close pairs (both >12): '+' | '.join('dR %.2g-%.2g n %d: raw jet on the axis %.2f, pT ratio %s, jet left after cleaning %.2f'%(lo,hi,int(q.sum()),P[q,1].mean(),'/'.join('%.2f'%z for z in torch.quantile(P[q&(P[:,1]>0),2],torch.tensor([.1,.5,.9]))) if (q&(P[:,1]>0)).sum()>5 else '-',P[q,3].mean()) for lo,hi in ((0,.05),(.05,.1),(.1,.2),(.2,.4)) for q in [(P[:,0]>=lo)&(P[:,0]<hi)] if q.sum()>10),flush=True)
rep('real',real)
for f in ('I','A1','A2','A3','O2','O3','S','K','V'): t=time.time();e=S.make(f,100000);t=time.time()-t;rep(f,e);print('      %.1f s per 100k'%t)
S.g.manual_seed(3);n=40000
i=torch.randint(0,len(S.x),(n,),generator=torch.Generator().manual_seed(3));S.g.manual_seed(3);e=S.identity(n);c=data.clean(e);b=S.x[i];print('identity: events kept',len(e),'max abs difference after cleaning',float((c[:len(b)]-b[:len(c)]).abs().max()) if len(c)==len(b) else 'lengths differ')
