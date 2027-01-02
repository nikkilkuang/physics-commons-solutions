"""Set up samples and the reduced pivot chart with a marked least plane."""
import argparse
from itertools import product
import json
from pathlib import Path
import shutil

import numpy as np
from scipy.stats import qmc

from pivot_chart import OUT,base,kz_tests,probe_data
from pivot_packets import export as export_packets


def make(n, templates, dense):
    root=OUT/'14_0_0_all_full'
    folder=OUT/'14_0_0_least';folder.mkdir(exist_ok=True)
    model=base(14,0,0)
    axes=model.axes
    assert axes==[(i,j) for i in range(5) for j in range(i+1,5)]
    # Free blocks of size 2 and 3. The six cross lifts have nearest-plane representatives.
    from copy import copy
    reduced=copy(model);reduced.groups=[[0,1],[2,3,4]]
    kz=kz_tests(reduced); probes=probe_data(model,True)
    az=151/128;bz=327/250
    low=np.r_[[39/32,.91,1,.75,.5625],[0. if i+1==j else -.5 for i,j in axes]]
    high=np.r_[[1.512,1.405,1.196,.980,32/39+1.e-14],np.full(10,.5)]
    cuts=[(3,np.nextafter(az**2,0.)),(28,np.nextafter(1/bz**2,0.)),(4,np.nextafter(1.,0.)),(12,np.nextafter(1./(bz**2*(32/39)),0.))]
    # The original input supplies independently checked positive-definite D trace matrices.
    inp=(root/'input.txt').read_text().splitlines()
    t,nc,nk,npb,ng,ns=map(int,inp[0].split())
    cen=inp[3+t+nc+nk+npb:];assert ns==0 and len(cen)==ng
    def line(x):return ' '.join(format(v,'.17g') if isinstance(v,(float,np.floating)) else str(v) for v in x)
    rows=[[10,len(cuts),len(kz),len(probes),ng,0],low,high,*axes,*cuts]
    rows.extend([i,*q] for i,q in kz);rows.extend([s,a,*q] for s,a,q in probes)
    (folder/'input.txt').write_text('\n'.join([*(line(x) for x in rows),*cen])+'\n')
    shutil.copyfile(root/'centers.json',folder/'centers.json')
    if dense:
        allpoints=[]
        qs=qmc.Sobol(14,scramble=True,seed=369201)
        for _ in range(128):
            u=qs.random(256)
            area=az+(bz-az)*u[:,0];p0=39/32+(2/np.sqrt(3)*area-39/32)*u[:,1];p1=area**2/p0
            p2=1+(4/3*area**(-2/3)-1)*u[:,2];pl=.75*p2;ph=np.sqrt(4/(3*area**2*p2))
            p3=pl+(ph-pl)*u[:,3];p4=1/(area**2*p2*p3)
            mask=(p4<=32/39)&(ph>=pl)
            for j in np.where(mask)[0]:
                w=np.array([p0[j],p1[j],p2[j],p3[j],p4[j]])
                x=low[5:].copy()
                for k,(i,h) in enumerate(axes):
                    if i+1==h and i!=1:x[k]=np.sqrt(max(0,1.-w[h]/w[i]))
                if np.any(x>.5):continue
                x+=(high[5:]-x)*u[j,4:]
                allpoints.append(np.r_[np.log(w[:4]),x])
            if len(allpoints)>=n:break
        np.save(folder/'support_points.npy',np.array(allpoints[:n]))
        (folder/'domain.json').write_text(json.dumps(dict(dimension=14,family=0,chart=0,prefix='',global_min=True,least_plane=True))+'\n')
        export_packets(folder,templates,6.25,2.8,[])
    else:
        for name in ('packets.txt','charges.npz','packets.json'):shutil.copyfile(root/name,folder/name)
    print(folder,low[:5], high[:5],len(kz),len(probes))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dense',action='store_true');p.add_argument('--points',type=int,default=900);p.add_argument('--templates',type=int,default=18)
    a=p.parse_args();make(a.points,a.templates,a.dense)
