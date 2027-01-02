"""Numerical sampling of the ten-dimensional equal-length five-coordinate polytope."""
import argparse
import json
from pathlib import Path
import numpy as np
from five_frame_trial import DATA,vertices,root_maps,in_cone
from frame_cap_trial import normalized


def draw(count,seed):
    rng=np.random.default_rng(seed);v=vertices();us=root_maps()
    refs=normalized(np.r_[np.eye(5)[None],v]);invref=np.linalg.inv(refs)
    stats=np.zeros(7,int);peaks=np.zeros(3);best=[]
    for off in range(0,count,512):
        n=min(512,count-off)
        ids=rng.integers(0,56,(n,8));k=rng.integers(1,9,n)
        w=rng.gamma(.65,size=(n,8))*(np.arange(8)<k[:,None]);w/=w.sum(axis=1)[:,None]
        A=np.einsum('nl,nlij->nij',w,v[ids]);k=rng.beta(.6,3.4,size=n);A+=(np.eye(5)-A)*k[:,None,None]
        z=(4/np.linalg.det(A))**.2
        X=z[:,None,None]*A/4**.2;Y=np.linalg.inv(X)
        rr=Y.diagonal(axis1=1,axis2=2);i,j=np.triu_indices(5,1)
        r=(rr[:,i]+rr[:,j]-2*abs(Y[:,i,j])).min(1)/4**.2
        ok=(z>39/32)&(r>39/32)&(z<1.414125)&(r<1.414125)&(r*z<49/25)
        s=X.trace(axis1=1,axis2=2)+Y.trace(axis1=1,axis2=2)-10
        stats[0]+=n;stats[1]+=ok.sum();ok&=s>.68;stats[2]+=ok.sum()
        if not ok.any():continue
        ix=np.flatnonzero(ok);ss=X[ix].reshape(-1,25)@invref.reshape(-1,25).T+Y[ix].reshape(-1,25)@refs.reshape(-1,25).T-10
        tri=ss[:,1:41].min(1);pent=ss[:,41:].min(1)
        g=(tri>(9/16)**2)&(pent>.25);stats[3]+=g.sum();peaks[0]=max(peaks[0],s[ix].max())
        if not g.any():continue
        ix=ix[g];ss=ss[g]
        alt=(in_cone(us@Y[ix,None]@us.transpose(0,2,1))&(ss[:,1:41]<=.68)).any(axis=1)
        stats[4]+=alt.sum();ix=ix[~alt];stats[5]+=len(ix)
        if not len(ix):continue
        k=ix[np.argmax(s[ix])];peaks[1]=max(peaks[1],s[k]);peaks[2]=max(peaks[2],r[ix].max())
        best.append(dict(z=float(z[k]),r=float(r[k]),s=float(s[k]),matrix=A[k].tolist(),id=off+int(k)))
        best=sorted(best,key=lambda x:-x['s'])[:5]
    return dict(count=count,seed=seed,counts=stats.tolist(),peaks=peaks.tolist(),examples=best)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--count',type=int,default=800000);p.add_argument('--seed',type=int,default=369062)
    a=p.parse_args();z=draw(a.count,a.seed);(DATA/'equal_frame_survey.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z['counts'],z['peaks'],flush=True)
