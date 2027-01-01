# reader for rsos/dp binary output: returns header dict, column names, array [records, replicas, columns]
import numpy as np, sys
def read(fn):
    f=open(fn,'rb'); hd=f.readline().decode().split(); d={}
    for w in hd:
        if '=' in w: k,v=w.split('=',1); d[k]=v
    cols=d['cols'].split(','); a=np.frombuffer(f.read(),dtype=np.float64); R=int(d['R']); nc=int(d['ncol'])
    assert len(cols)==nc,(len(cols),nc); n=a.size//(R*nc); return d,cols,a[:n*R*nc].reshape(n,R,nc)
def binned(x,nb=32):
    # x: [time, replica]; error from replica x time-block means
    n,R=x.shape; k=max(1,min(nb,n)); m=n//k*k; y=x[:m].reshape(k,-1,R).mean(1).reshape(-1) if R<8 else x.mean(0)
    return x.mean(), y.std(ddof=1)/np.sqrt(y.size)
if __name__=='__main__':
    for fn in sys.argv[1:]:
        d,c,a=read(fn); print(fn,' '.join(f'{k}={d[k]}' for k in ('D','MM','L','R','M','every','nav','burn') if k in d),'rec',a.shape[0])
        for name in c[2:8]+[x for x in c if x.startswith('P')][:3]:
            m,e=binned(a[:,:,c.index(name)]); print(f'   {name:12s} {m:.6g} +- {e:.2g}')
        h=a[:,:,1]; t=a[:,:,0]; print('   v = %.6f'%(((h[-1]-h[0])/(t[-1]-t[0])).mean()))
