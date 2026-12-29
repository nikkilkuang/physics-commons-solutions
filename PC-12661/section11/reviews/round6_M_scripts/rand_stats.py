import sys, csv, numpy as np, collections
sys.path.insert(0,'/tmp/refM_round6/checks')
import check_random_surfaces as C
src=open('/tmp/refM_round6/checks/check_random_surfaces.py').read()
# rebuild f itself: patch setup to expose modes
src2=src.replace("return (Nx, Nt, holes, handles), A, 'q+df^2', amp","return (Nx, Nt, holes, handles), (modes, amp), 'q+df^2', amp")
ns={'__name__':'x'}
exec(compile(src2,'x','exec'),ns)
R,r0=4.1,.3
geo={}
ratio={}
for seed in range(420):
    for AMP in ((0.,.5,1.5) if (seed%2==0 and seed<140) else (1.5,)):
        (Nx,Nt,holes,handles),B,kind,par=ns['setup'](seed,AMP)
        key=(tuple(sorted(holes)),tuple(sorted(handles)))
        if seed in geo: assert geo[seed]==key, seed
        geo[seed]=key
        if kind=='q+df^2':
            modes,amp=B
            x=np.linspace(0,1,481); t=np.linspace(0,np.pi,577)
            f=np.zeros((481,577))
            for c,k,m,ph in modes: f+=c*np.cos(m*np.pi*x+ph)[:,None]*np.cos(k*t)[None]
            act=np.ones((160,192),bool)
            for (i0,i1,j0,j1,typ) in holes: act[i0:i1,j0:j1]=False
            A=np.repeat(np.repeat(act,3,0),3,1)
            mask=np.zeros((481,577),bool); mask[:-1,:-1]|=A; mask[1:,:-1]|=A; mask[:-1,1:]|=A; mask[1:,1:]|=A
            mf=np.abs(np.where(mask,f,0)).max()
            ratio[seed,AMP]=(mf,amp,mf*amp)
print('distinct geometries', len(set(geo.values())), 'of', len(geo))
triv=[s for s,k in geo.items() if len(k[1])==0 and sum(h[4]=='D' for h in k[0])==0 and sum(h[4]=='N' for h in k[0])==0]
print('trivial surfaces', len(triv))
cnt=collections.Counter(geo.values()); print('multiplicities', collections.Counter(cnt.values()))
r=np.array([v[0] for v in ratio.values()]); print('max|f|/factor: ',r.min(),r.max())
for A in (0.,.5,1.5):
    q=[(v[2],v[1],s) for (s,a),v in ratio.items() if a==A]; print('AMP',A,'n',len(q),'largest max|f|',max(q),'largest factor',max(x[1] for x in q))
