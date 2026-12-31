"""Test of the reviewer of v6 on trained trial networks (background only): a not-last lepton whose single surviving jet lies at 0.05 < dR < 0.1 gets this jet moved to dR = 0.03. Among real leptons that are not last, the jets are about twice as frequent
below 0.05 as at 0.05-0.1, so the move must not kill the event.   usage: corejet7.py out.json name=run1+run2+... [...]"""
import sys,os,json;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, nets, trainlib, cmp2
torch.set_num_threads(int(os.environ.get('THREADS','4')))
S={}
for spec in sys.argv[2:]:
    n,rs=spec.split('=');N=[];lb=0
    for r in rs.split('+'):
        a=torch.load(f'/workspace/runs/{r}/net.pt',weights_only=False);cls=a['args']['classes'].split(',');net=nets.SetNet(len(cls)+1,**json.loads(a['args']['kw']));net.load_state_dict(a['state']);N.append(net.eval());lb=lb+np.load(f'/workspace/runs/{r}/logr.npz')['bkg'].astype(np.float64)
    w=cmp2.weights(cls,list(range(len(cls))),'group');s=np.sort(cmp2.lse(lb/len(N),w,.5))[::-1]
    S[n]=(lambda X,N=N,w=w:cmp2.lse(sum(trainlib.logratios(m,X) for m in N)/len(N),w,.5),[s[int(f*len(s))] for f in (1e-5,1e-4,1e-3)])
ho=np.load('ho_bkg.npy',mmap_mode='r');nl=(np.asarray(ho[:,3:27:3])>0).sum(1);out={}
for nm,x in [(k,np.array(np.load(f'suite_{k}.npy',mmap_mode='r')[:200000])) for k in ('A1','A2','A3','O2','S')]+[('real, >= 3 leptons',np.array(ho[np.where(nl>=3)[0]]))]:
    c=data.clean(torch.from_numpy(x));pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];L=pt[:,:8]>0;d=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta,phi));d=torch.where(L[:,:,None]&(pt[:,None]>0)&~torch.eye(8,18,dtype=torch.bool),d,9.);last=torch.where(L,torch.arange(8),-1).max(1).values
    dj=d[:,:,8:];q=L&(torch.arange(8)[None]!=last[:,None])&((d<.4).sum(2)==1)&((dj>.05)&(dj<.1)).any(2)&(pt[:,:8]>12);i=torch.where(q.any(1))[0];l=q[i].float().argmax(1);j=dj[i,l].argmin(1);n=torch.arange(len(i))
    e=c[i].clone();s=.03/dj[i,l,j];e[n,28+3*j]=eta[i,l]+s*(eta[i,8+j]-eta[i,l]);e[n,29+3*j]=data.wrap(phi[i,l]+s*data.wrap(phi[i,8+j]-phi[i,l]));o={}
    for g,(f,T) in S.items():
        a,b=f(c[i].numpy()),f(e.numpy());o[g]={k:[round(100*float((a>t).mean()),2),round(100*float((b>t).mean()),2)] for k,t in zip(('1e-5','1e-4','1e-3'),T)}
    out[nm]={'n':len(i),**o};print(nm,json.dumps(out[nm]),flush=True)
json.dump(out,open(sys.argv[1],'w'),indent=1)
