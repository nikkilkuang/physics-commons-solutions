"""Validation of generator v7 (background only): soft term, overlaps, jet copies, close pairs, storage rule, core/ring ratio of jets around not-last leptons, activity of placed leptons, unchanged events, SWAP content."""
import sys,os;sys.path.insert(0,'/workspace/code');sys.path.insert(0,os.environ.get('SYN','/workspace/code'))
import numpy as np, torch, data, synth, time
torch.set_num_threads(4)
print('generator',synth.__file__)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('/workspace/scratch/h.npy');fi=np.where(h>=35)[0]
raw=torch.from_numpy(np.array(x[fi[:1500000]]));real=torch.from_numpy(np.array(x[fi[1500000:3500000]]))
t=time.time();S=synth.Synth(raw,7);print('init %.1f s for %d events; completed %.1f %%'%(time.time()-t,len(raw),100*len(S.completed)/len(raw)))
print('soft scale: HT',[round(float(v)) for v in S.ss_x],'median',[round(float(v),1) for v in S.ss_y])
soft=getattr(synth,'soft_term',None) or synth.Synth._soft
def rep(nm,e,sec=None):
    c=synth.blocks(data.clean,e,bs=50000);s=synth.blocks(soft,c,bs=50000);m=torch.sqrt((s*s).sum(1));nj=(c[:,27::3]>0).sum(1);ht=c[:,27::3].sum(1)
    r=dict.fromkeys(('jj','lj0','lj','last05'),0);P=[];C=np.zeros((2,3));N=np.zeros(2)
    for i in range(0,len(c),50000):
        cc=c[i:i+50000];p,e_,f=cc[:,3::3],cc[:,4::3],cc[:,5::3];o=p>0;d=synth.dr2(e_,f,e_,f);ok=o[:,:,None]&o[:,None]
        up=ok&torch.triu(torch.ones(18,18,dtype=torch.bool),1)
        r['jj']+=int(((d[:,8:,8:]<0.1599)&up[:,8:,8:]).any(2).any(1).sum());r['lj0']+=int(((d[:,:8,8:]<1e-6)&o[:,:8,None]&o[:,None,8:]).any(2).any(1).sum());r['lj']+=int(((d[:,:8,8:]<.16)&ok[:,:8,8:]).any(2).any(1).sum())
        n=torch.arange(len(cc));la=torch.where(o[:,:8],torch.arange(8),-1).max(1).values;rr=e[i:i+50000];dl=(rr[:,28::3]-e_[n,la][:,None])**2+data.wrap(rr[:,29::3]-f[n,la][:,None])**2;r['last05']+=int(((dl<.0025)&(rr[:,27::3]>0)).any(1).sum())
        isol=~(((d[:,:8,:8]<.16)&ok[:,:8,:8]&~torch.eye(8,dtype=torch.bool)).any(2));dj=torch.where(o[:,None,8:],d[:,:8,8:],9.).amin(2)
        for k,q in enumerate((o[:,:8]&isol&(torch.arange(8)[None]!=la[:,None]),o[:,:8]&~isol&(torch.arange(8)[None]!=la[:,None]))):
            v=dj[q];C[k]+=[int((v<.0025).sum()),int(((v>=.0025)&(v<.01)).sum()),int((v>=.16).sum())];N[k]+=len(v)
        a,u,v=torch.where((d[:,:8,:8]<0.16)&up[:,:8,:8]&(torch.minimum(p[:,:8,None],p[:,None,:8])>12))
        R=rr[a];rp,re_,rf=R[:,27::3],R[:,28::3],R[:,29::3];s_=p[a,u]+p[a,v];ax=(p[a,u]*e_[a,u]+p[a,v]*e_[a,v])/s_;af=data.wrap(f[a,u]+p[a,v]/s_*data.wrap(f[a,v]-f[a,u]))
        dd=torch.sqrt((re_-ax[:,None])**2+data.wrap(rf-af[:,None])**2);dd=torch.where(rp>0,dd,9.0);w,k=dd.min(1)
        near=((d[a,u,8:]<0.16)&o[a,8:])|((d[a,v,8:]<0.16)&o[a,8:]);P.append(torch.stack([torch.sqrt(d[a,u,v]),(w<0.1).float(),torch.gather(rp,1,k[:,None])[:,0]/s_,near.any(1).float(),(v==la[a]).float()],1))
    P=torch.cat(P)
    print(f'{nm:5s} |soft| by HT',' '.join('%d:%.1f'%(a,m[(ht>=a)&(ht<b)].median()) for a,b in ((0,1),(1,30),(30,60),(60,100),(100,200),(200,400),(400,1000)) if ((ht>=a)&(ht<b)).sum()>100),
          '| jj<0.4 %d; surviving jet at dR=0 %d; jet within .05 of the last lepton %d; events with a lepton at a surviving jet %.4f; n %d'%(r['jj'],r['lj0'],r['last05'],r['lj']/len(e),len(e)),'' if sec is None else '%.1f s per 100k'%sec)
    print('      not-last leptons, single: jet < .05 / .05-.1 / none %s of %d, core/ring %.2f | with another lepton in 0.4: %s of %d, core/ring %.2f'%('/'.join('%d'%v for v in C[0]),N[0],C[0,0]/max(C[0,1],1),'/'.join('%d'%v for v in C[1]),N[1],C[1,0]/max(C[1,1],1)))
    for L in (1,0):
        print('      close pairs (both >12), %s: '%('contains the last lepton' if L else 'not last')+' | '.join('dR %.2g-%.2g n %d: raw jet on axis %.2f, pT ratio %s, jet after cleaning %.2f'%(lo,hi,int(q.sum()),P[q,1].mean(),'/'.join('%.2f'%z for z in torch.quantile(P[q&(P[:,1]>0),2],torch.tensor([.1,.5,.9]))) if (q&(P[:,1]>0)).sum()>5 else '-',P[q,3].mean()) for lo,hi in ((0,.05),(.05,.1),(.1,.2),(.2,.4)) for q in [(P[:,0]>=lo)&(P[:,0]<hi)&(P[:,4]==L)] if q.sum()>10),flush=True)
rep('real',real)
for f in ('I','A1','A2','A3','O2','O3','S','K','V'): t=time.time();e=S.make(f,200000);t=time.time()-t;rep(f,e,t/2)
print('placed leptons: rate of jets that survive the cleaning')
import inspect
if 'placed' in inspect.signature(S.activity_jets).parameters:
    for p in (13,17,22,27,35,50,80,150):
        n=400000;pt=torch.zeros(n,4);pt[:,0]=p;z=torch.zeros(n,4);q,own=S.activity_jets(pt,z,z,pt>0);s=q[:,0,0]>0;print(f'  pT {p}: {100*float(s.float().mean()):.2f} % (median e/p {float((q[s,0,0]/p-1).median()):.2f}, offset {float(torch.sqrt(q[s,0,1]**2+q[s,0,2]**2).median()):.3f}, within .05: {100*float((torch.sqrt(q[s,0,1]**2+q[s,0,2]**2)<.05).float().mean()):.0f} %)')
e=data.clean(S.make('S',200000));nl=(e[:,3:27:3]>0).sum(1);print('S: lepton multiplicity 1/2/3/4+',[round(float((nl==k).float().mean()),3) for k in (1,2,3)]+[round(float((nl>=4).float().mean()),3)],'jets',round(float((e[:,27::3]>0).sum(1).float().mean()),2),'median MET',round(float(e[:,0].median()),1))
