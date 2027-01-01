import glob,sys,numpy as np
sys.path.insert(0,'./src'); from rd import read
tag,L,z=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); X=[]
for f in glob.glob(f'./data/relax/{tag}_*.bin'):
    d,c,a=read(f); X.append(a)
n=min(x.shape[0] for x in X); X=np.concatenate([x[:n] for x in X],1); t=X[:,0,0]/L**z; N=X.shape[1]; D=int(d['D'])
z_=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n)))); nm=['w2','w3',z_(1),z_(1,1),z_(1,1,1),z_(2),z_(2,1)]
last=slice(int(0.7*n),n); print('samples',N,'t/L^z then ratio to plateau (stat error of single point in header)')
print('      '+' '.join('%16s'%x for x in nm))
for i in list(range(0,min(n,12)))+list(range(12,n,4)):
    s=[]
    for k in nm:
        y=X[:,:,c.index(k)]; pl=y[last].mean(); s.append('%8.4f(%.4f)'%(y[i].mean()/pl,y[i].std()/np.sqrt(N)/pl))
    print('%5.2f '%t[i]+' '.join('%16s'%v for v in s))
