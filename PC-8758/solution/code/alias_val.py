import sys,numpy as np
sys.path.insert(0,'./src'); from rd import read; from aliascorr import eps,model
# identical configurations, two block sizes: predicted against measured excess
import glob
for fa,fb,D,m in ((sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]),):
    da,ca,a=read(fa); db,cb,b=read(fb); nr=min(len(a),len(b)); a,b=a[:nr],b[:nr]; # same seed: the first nr records belong to identical configurations
    L=int(da['L']); Ma=int(da['M']); Mb=int(db['M']); ib={x[0]:i for i,x in enumerate([(y[0],) if isinstance(y,tuple) else (y,) for y in cb])}
    print('L',L,'M',Ma,'vs',Mb,'runs',a.shape)
    R=[]
    for i,x in enumerate(ca):
        if x[0]!='P' or x not in list(cb): continue
        j=list(cb).index(x); o=tuple(int(v) for v in x[1:].split('.')); 
        ra=a[:,:,i].mean(); rb=b[:,:,j].mean(); da_=(a[:,:,i]/ra-b[:,:,j]/rb); e=da_.mean(1).std(ddof=1)/np.sqrt(a.shape[0]) if a.shape[0]>1 else da_.std()/np.sqrt(da_.size)
        # error of ratio from block differences
        dd=(a[:,:,i]-b[:,:,j])/rb; e=dd.std(ddof=1)/np.sqrt(dd.size)
        R.append((o,100*(ra/rb-1),100*e,100*eps(D,m,L,Ma,o),100*eps(D,m,L,Mb,o)))
    R.sort(key=lambda r:sum(v*v for v in r[0]))
    for o,x,e,p,q in R: print(o,'measured %.3f(%.3f) %%  predicted %.3f %%  (other %.3f)'%(x,e,p,q))
x=np.array([r[1] for r in R]);e=np.array([r[2] for r in R]);p=np.array([r[3]-r[4] for r in R])
s=p>0.02
print('modes with predicted bias > 0.02 %%: %d; chi2(measured-predicted) = %.1f; chi2(measured-0) = %.1f; best common factor on the prediction %.3f +- %.3f'%(s.sum(),(((x-p)/e)[s]**2).sum(),((x/e)[s]**2).sum(),(x*p/e**2)[s].sum()/(p*p/e**2)[s].sum(),1/np.sqrt((p*p/e**2)[s].sum())))
