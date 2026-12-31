"""Background only: which visible sum balances MET in events with two isolated leptons (Z region and elsewhere)?"""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(3)
x=torch.from_numpy(np.array(np.load('/data/public/train_background.npy',mmap_mode='r')[:3000000]))
raw=x[((x[:,3:27:3]>0).sum(1)>=2)]
c=synth.blocks(data.clean,raw)
def vec(pt,phi,w): return (w*pt*torch.cos(phi)).sum(1),(w*pt*torch.sin(phi)).sum(1)
pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3]
near=((synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:])<0.16)&(pt[:,None,8:]>0)).any(2)
on=pt[:,:8]>0
iso=on&~near
rp,rf=raw[:,3::3],raw[:,5::3]
mx,my=raw[:,0]*torch.cos(raw[:,2]),raw[:,0]*torch.sin(raw[:,2])
for name,sel in (('mumu',(iso[:,4:].sum(1)==2)&(on.sum(1)==2)),('ee',(iso[:,:4].sum(1)==2)&(on.sum(1)==2)),('emu',(iso[:,:4].sum(1)==1)&(iso[:,4:].sum(1)==1)&(on.sum(1)==2)),
                 ('1mu+jet',None)):
    if sel is None: continue
    p=pt[sel];f=phi[sel];e=eta[sel];nj=(p[:,8:]>0).sum(1)
    i=torch.topk(p[:,:8],2,1).indices
    a,b=torch.gather(p,1,i).unbind(1);da=torch.gather(e,1,i);df=torch.gather(f,1,i)
    m=torch.sqrt(2*a*b*(torch.cosh(da[:,0]-da[:,1])-torch.cos(df[:,0]-df[:,1])))
    for zn,z in (('Z',(m>80)&(m<100)),('other',(m<70)|(m>110))):
        q=z
        MX,MY=mx[sel][q],my[sel][q]
        lx,ly=vec(p[:,:8],f[:,:8],1.0);jx,jy=vec(p[:,8:],f[:,8:],1.0);rx,ry=vec(rp[sel][:,8:],rf[sel][:,8:],1.0)
        mux,muy=vec(p[:,4:8],f[:,4:8],1.0);ex,ey=vec(p[:,:4],f[:,:4],1.0)
        H={'lep+cleanjets':(lx+jx,ly+jy),'lep+rawjets(double)':(lx+rx,ly+ry),'cleanjets only':(jx,jy),'rawjets only':(rx,ry),'nothing':(0*jx,0*jx),'e+cleanjets':(ex+jx,ey+jy)}
        ptll=torch.sqrt(lx*lx+ly*ly)[q]
        for tn,t in (('all',ptll>-1),('ptll>60',ptll>60)):
            print(name,zn,tn,'n',int(t.sum()),'njet %.2f'%nj[q][t].float().mean(),' '.join(f"{k}: med {torch.sqrt((MX+h[0][q])**2+(MY+h[1][q])**2)[t].median():.1f} p90 {torch.quantile(torch.sqrt((MX+h[0][q])**2+(MY+h[1][q])**2)[t],0.9):.0f} |" for k,h in H.items()))
