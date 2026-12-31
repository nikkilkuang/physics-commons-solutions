"""Background only (FIT): magnitude and orientation of the soft term (-(MET + visible)) vs jets; and lepton pairs / jets around leptons."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');ho,va,fit=data.parts(h)
raw=torch.from_numpy(np.array(x[np.where(fit)[0][:1500000]]));c=synth.blocks(data.clean,raw)
vx,vy=synth.blocks(synth.visible_sum,c);sx,sy=-(c[:,0]*torch.cos(c[:,2])+vx),-(c[:,0]*torch.sin(c[:,2])+vy);s=torch.sqrt(sx*sx+sy*sy)
jp,jf=c[:,27::3],c[:,29::3];nj=(jp>0).sum(1);jx,jy=(jp*torch.cos(jf)).sum(1),(jp*torch.sin(jf)).sum(1);jv=torch.sqrt(jx*jx+jy*jy);ht=jp.sum(1)
par=(sx*jx+sy*jy)/jv.clamp(min=1);per=(-sx*jy+sy*jx)/jv.clamp(min=1)
lp,lf=c[:,3:27:3],c[:,5:27:3];lx,ly=(lp*torch.cos(lf)).sum(1),(lp*torch.sin(lf)).sum(1);lv=torch.sqrt(lx*lx+ly*ly);parl=(sx*lx+sy*ly)/lv
print('n_jet: n, median |soft|, mean/std parallel to jet sum, std perpendicular, mean parallel to lepton sum')
for k in range(0,8):
    q=nj==k;print(k,int(q.sum()),'%.1f'%s[q].median(),'par %.1f ± %.1f'%(par[q].mean(),par[q].std()),'per std %.1f'%per[q].std(),'lep-par %.1f'%parl[q].mean())
print('one jet, by jet pT: median |soft|, parallel mean, std, median')
for a,b in ((15,20),(20,30),(30,50),(50,80),(80,120),(120,200),(200,500)):
    q=(nj==1)&(jp.max(1).values>=a)&(jp.max(1).values<b);print(a,b,int(q.sum()),'%.1f'%s[q].median(),'par %.1f ± %.1f (median %.1f)'%(par[q].mean(),par[q].std(),par[q].median()),'per std %.1f'%per[q].std())
print('by HT for n_jet>=2: ')
for a,b in ((30,60),(60,100),(100,200),(200,400),(400,1000)):
    for k in (2,3,4,5):
        q=(nj==k)&(ht>=a)&(ht<b)
        if q.sum()>300: print(a,b,k,int(q.sum()),'%.1f'%s[q].median(),end=' | ')
    print()
S=synth.Synth(torch.from_numpy(np.array(x[np.where(fit)[0][1500000:1900000]])),5)
for f in ('A1','A2','A3','O2','O3','S','K','I'):
    e=synth.blocks(data.clean,S.make(f,100000));vx,vy=synth.visible_sum(e);m=torch.sqrt((e[:,0]*torch.cos(e[:,2])+vx)**2+(e[:,0]*torch.sin(e[:,2])+vy)**2);n=(e[:,27::3]>0).sum(1)
    print(f,'median |soft| by n_jet',' '.join('%d:%.1f'%(k,m[n==k].median()) for k in range(8) if (n==k).sum()>100))
