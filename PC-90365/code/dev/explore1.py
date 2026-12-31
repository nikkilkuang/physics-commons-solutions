import numpy as np
np.set_printoptions(linewidth=200,precision=3,suppress=True)
x=np.load('/data/public/train_background.npy',mmap_mode='r')
x=np.array(x)
pt=x[:,0::3];eta=x[:,1::3];phi=x[:,2::3]
ne=(pt[:,1:5]>0).sum(1);nm=(pt[:,5:9]>0).sum(1);nj=(pt[:,9:]>0).sum(1)
nl=ne+nm
print('class x njet table for nl>=3')
for a in range(5):
    for b in range(5):
        if a+b>=3:
            s=(ne==a)&(nm==b)
            print(a,b,s.sum(),np.bincount(nj[s],minlength=11), 'meanMET %.1f'%pt[s,0].mean() if s.sum() else '')
i=np.where((nm==4))[0][:12]
for k in i:
    print('---',k,'MET',x[k,:3])
    print(' mu',x[k,15:27].reshape(4,3)[pt[k,5:9]>0].tolist())
    print(' e',x[k,3:15].reshape(4,3)[pt[k,1:5]>0].tolist())
    print(' j',x[k,27:].reshape(10,3)[pt[k,9:]>0].tolist())
i=np.where((ne==4))[0][:12]
for k in i:
    print('---',k,'MET',x[k,:3])
    print(' mu',x[k,15:27].reshape(4,3)[pt[k,5:9]>0].tolist())
    print(' e',x[k,3:15].reshape(4,3)[pt[k,1:5]>0].tolist())
    print(' j',x[k,27:].reshape(10,3)[pt[k,9:]>0].tolist())
