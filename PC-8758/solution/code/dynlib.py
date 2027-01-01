"""reads the time-correlation files of rsos_dyn.c; ln P_n, ln t_n(x) with C(t_n(x))=x (interpolation of ln(-ln C) in ln t, local cubic), jackknife errors and correlations"""
import numpy as np,glob,re,os
DIR=os.environ.get('DYNDIR','./data/dyn')
def load(D,m,L,pat='cd'):
    fs=sorted(glob.glob(f'{DIR}/y{D}m{m}_L{L}_[{pat}][0-9]*.dyn')); out=[]; info=None
    for f in fs:
        b=open(f,'rb').read(); i=b.find(b'\n')
        if i<0: continue
        kv=dict(x.split('=') for x in b[:i].decode().split()[1:]); lags=np.array(list(map(int,kv['lags'].split(',')))); orb=[tuple(map(int,o.split('.'))) for o in kv['orbits'].split(',')]; ev=int(kv['every']); w=1+len(orb)*len(lags); a=np.frombuffer(b[i+1:i+1+(len(b)-i-1)//(8*w)*8*w],'f8').reshape(-1,w)
        if L==16 and D==5 and int(kv['M'])<16 and 'RAW' not in os.environ: continue # blocks of 2 sites at L=16: aliasing of 1-3 % for modes with a component 2 or 3 (log 11:39)
        if info is None: info=(orb,lags*ev,int(kv['R']),int(kv['nblk'])*ev)
        assert info[0]==orb and (info[1]==lags*ev).all(); out.append(a[:,1:].reshape(len(a),len(orb),len(lags)))
    if not out or sum(map(len,out))<4: return None
    return dict(orb=info[0],t=info[1].astype(float),R=info[2],T=info[3],c=np.concatenate(out),nf=len(out))
def times(c,t,xs): # c[...,lag]; returns ln t(x) for each x
    r=c/c[...,:1]; o=np.full(r.shape[:-1]+(len(xs),),np.nan); fl=r.reshape(-1,r.shape[-1]); of=o.reshape(-1,len(xs)); lt=np.log(t[1:])
    for i,q in enumerate(fl):
        for j,x in enumerate(xs):
            a=np.nonzero(q<x)[0]
            if not len(a): continue
            a=a[0] # first lag below x
            s=np.arange(max(1,a-2),min(len(q),max(1,a-2)+4)); s=s[(q[s]>0)&(q[s]<1)]
            if len(s)<3: continue
            u=np.log(-np.log(q[s])); g=np.log(-np.log(x)); v=lt[s-1]; # inverse interpolation of ln t as polynomial in ln(-ln C)
            of[i,j]=sum(v[p]*np.prod([(g-u[q_])/(u[p]-u[q_]) for q_ in range(len(s)) if q_!=p]) for p in range(len(s)))
    return o
def reduce(D,m,L,xs=(.7,.5,.3),pat='cd',ngmax=100):
    d=load(D,m,L,pat)
    if d is None: # raw files not available (package): use the reduced values written by mk_package.py
        f=os.path.join(os.path.dirname(DIR),'dyn_reduced',f'y{D}m{m}_L{L}.npz')
        if pat!='cd' or not os.path.exists(f): return None
        z=np.load(f,allow_pickle=False); X=[float(v) for v in z['xs']]
        if any(x not in X for x in xs): return None
        i=[0]+[1+X.index(x) for x in xs]; g=len(z['dy']); return dict(orb=[tuple(int(v) for v in o) for o in z['orb']],y=z['y'][:,i],dy=z['dy'][:,:,i],g=g,n=g,units=float(z['units']),xs=xs,nf=0)
    c=d['c']; n=len(c); g=min(n,ngmax); ed=np.linspace(0,n,g+1).astype(int); s=np.array([c[a:b].sum(0) for a,b in zip(ed[:-1],ed[1:])]); w=np.diff(ed); tot=s.sum(0); jk=(tot-s)/(n-w)[:,None,None]
    f=lambda q: np.concatenate([np.log(q[...,:1]),times(q,d['t'],xs)],-1)
    y=f(tot/n); yj=f(jk); dy=(yj-yj.mean(0))*np.sqrt((g-1)); return dict(orb=d['orb'],y=y,dy=dy,g=g,n=n,units=n*d['R']*d['T']/L**(2-1/D),xs=xs,nf=d['nf'])
