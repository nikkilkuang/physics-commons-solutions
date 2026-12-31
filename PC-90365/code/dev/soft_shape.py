import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');ho,va,fit=data.parts(h)
raw=torch.from_numpy(np.array(x[np.where(fit)[0][:3000000]]));c=synth.blocks(data.clean,raw)
vx,vy=synth.blocks(synth.visible_sum,c);sx,sy=-(c[:,0]*torch.cos(c[:,2])+vx),-(c[:,0]*torch.sin(c[:,2])+vy)
jp,je,jf=c[:,27::3],c[:,28::3],c[:,29::3];one=(jp>0).sum(1)==1;P=jp[one,0];F=jf[one,0];E=je[one,0].abs();par=(sx*0+sx)[one]*torch.cos(F)+sy[one]*torch.sin(F);per=-sx[one]*torch.sin(F)+sy[one]*torch.cos(F)
lp,le,lf=c[one][:,3:27:3],c[one][:,4:27:3],c[one][:,5:27:3]
inj=((synth.dr2(le,lf,je[one][:,:1],F[:,None])<0.16)[:,:,0]&(lp>0)).any(1)
q=torch.tensor([.02,.1,.25,.5,.75,.9,.98])
for nm,sel in (('no lepton in the jet',~inj),('lepton in the jet',inj)):
    print(nm)
    for a,b in ((15,20),(20,30),(30,40),(40,50),(50,65),(65,80),(80,100),(100,130),(130,170),(170,250),(250,500)):
        k=sel&(P>=a)&(P<b)
        if k.sum()<50: continue
        r=(par/P)[k];print(f'pT {a}-{b} n {int(k.sum())} par/pT mean {r.mean():.3f} quantiles',' '.join('%.2f'%v for v in torch.quantile(r,q)),'| per std %.1f par std %.1f par mean %.1f'%(per[k].std(),par[k].std(),par[k].mean()))
k=~inj&(P>80)
for a,b in ((0,1.5),(1.5,2.5),(2.5,4)): z=k&(E>=a)&(E<b);print('|eta|',a,b,int(z.sum()),'par/pT quantiles',' '.join('%.2f'%v for v in torch.quantile((par/P)[z],q)))
