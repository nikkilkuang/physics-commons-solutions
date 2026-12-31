from common7 import *
t=time.time(); raw=load(H>=35,1500000); S=synth.Synth(raw,7); print('init',round(time.time()-t,1),'s for',len(raw),'completed',len(S.completed)/len(raw), synth.__file__)
c=blocks(data.clean,raw)
# identity: storage_rule(completed) == cleaned event, soft term of completed events, MET recomputed
back=blocks(synth.storage_rule,S.x); d=(back-c).abs(); print('storage_rule(complete(x)) == x: max diff',float(d.max()),'events with any diff',int((d.max(1).values>0).sum()))
g=torch.Generator().manual_seed(1); n=300000; i=S._i(len(S.x),n)
orig=S._i; first=[True]
def fake(m,*sh):
    if first[0] and len(sh)==1 and sh[0]==n: first[0]=False; return i
    return orig(m,*sh)
S._i=fake; y=S.identity(n); S._i=orig
print('events kept',len(y)/n)
yc=blocks(data.clean,y); xc=c[i]
if len(y)==n:
    d=(yc-xc).abs(); d[:,2]=data.wrap(yc[:,2]-xc[:,2]).abs(); d[:,1]=0; bad=d.max(1).values>1e-2; print('identity after cleaning: max diff',float(d.max()),'median',float(d.max(1).values.median()),'events > 0.01:',int(bad.sum()))
    b=torch.where(bad)[0][:3]
    for k in b.tolist(): print(torch.stack([xc[k].reshape(19,3),yc[k].reshape(19,3)],1)[:, :, 0])
S2=S
print('init only parts:'); 
for nm in ('complete',):
    t=time.time(); S.complete(c.clone()); print(nm,round(time.time()-t,1),'s')
