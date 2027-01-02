"""Numerical test of earlier exclusion regions on the five-coordinate frame polytope."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path
import numpy as np

from index_two_survey import vertices

DATA = Path(__file__).resolve().parent/'data'
IDS = np.triu_indices(5,1)


def trace_product(a,b):
    return np.sum(a*b,axis=(-1,-2))


def root_maps():
    maps=[]
    for triple in combinations(range(5),3):
        rest=sorted(set(range(5))-set(triple))
        for signs in product([-1,1],repeat=2):
            U=np.zeros((5,5),dtype=int)
            for i,(col,sgn) in enumerate(zip(triple,(1,*signs))):
                U[[i,(i+1)%3],col]=sgn
            U[[3,4],rest[0]]=1
            U[[3,4],rest[1]]=[1,-1]
            maps.append(U)
    maps=np.array(maps)
    assert np.array_equal(maps.transpose(0,2,1)@maps,2*vertices()[:40])
    return maps


def in_cone(Y):
    d=2*np.diagonal(Y,axis1=-2,axis2=-1)-np.abs(Y).sum(axis=-1)
    return (d.min(axis=-1)>=0)&(d.sum(axis=-1)>=2*d.max(axis=-1))


def simulate(seed, count, batch=512):
    rng=np.random.default_rng(seed)
    vs=vertices()
    full=np.concatenate((np.eye(5)[None],vs))
    ref=full/np.linalg.det(full)[:,None,None]**.2
    invref=np.linalg.inv(ref)
    floor=39/32
    stages=np.zeros(13,np.int64)
    us=root_maps()
    peak=np.zeros(6)
    best=[]
    for start in range(0,count,batch):
        n=min(batch,count-start)
        d=np.sort(rng.exponential(size=(n,4)),axis=1)[:,::-1]
        D=rng.beta(.65,1.6,size=n);d*=D[:,None]/d.sum(axis=1,keepdims=True)
        nums=rng.integers(1,9,size=n);sel=rng.random((n,56)).argsort(axis=1)[:,:8]
        w=rng.gamma(.55,size=(n,8));w*=np.arange(8)[None,:]<nums[:,None];w/=w.sum(axis=1,keepdims=True)
        a=np.einsum('nj,njik->nik',w,vs[sel])*(1-D)[:,None,None]
        diag=np.arange(5)
        a[:,diag,diag]=1-np.column_stack((d,np.zeros(n)))
        det=np.linalg.det(a)
        x=a/det[:,None,None]**.2;ih=np.linalg.inv(x);rad=np.linalg.eigvalsh(x)
        tr=x.trace(axis1=1,axis2=2)+ih.trace(axis1=1,axis2=2)-10
        iq=ih.diagonal(axis1=1,axis2=2)
        dual=(iq[:,IDS[0]]+iq[:,IDS[1]]-2*abs(ih[:,IDS[0],IDS[1]])).min(axis=1)/4**.2
        primal=4**.2*x[:,0,0]
        ok=(primal>floor)&(dual>floor)&(primal<1.414125)&(dual<1.414125)&(primal*dual<49/25)
        stages[0]+=n;stages[1]+=ok.sum()
        ok&=tr>17/25;stages[2]+=ok.sum()
        if not ok.any():continue
        pos=np.flatnonzero(ok);xx=x[ok]
        sd=xx.reshape(-1,25)@invref.reshape(-1,25).T+ih[ok].reshape(-1,25)@ref.reshape(-1,25).T-10
        sdtri=sd[:,1:41].min(1);sdpent=sd[:,41:].min(1)
        pass_tri=sdtri>(9/16)**2
        stages[3]+=pass_tri.sum()
        pass_all=pass_tri&(sdpent>.5**2)
        stages[4]+=pass_all.sum()
        if pass_all.any():
            ids=pos[pass_all]
            stages[5]+=(tr[ids]>.905).sum()
            stages[6]+=(tr[ids]>1).sum()
            depth=sd[pass_all,1:41]
            ys=(us@ih[ids,None])@us.transpose(0,2,1)
            alt=(in_cone(ys)&(depth<=17/25)).any(axis=1)
            stages[7]+=alt.sum()
            stages[8]+=(depth.min(axis=1)>17/25).sum()
            positions=np.flatnonzero(~alt)
            if len(positions):
                jj=ids[positions];ss=sd[pass_all][positions]
                s3=ss[:,1:41].argmin(1)+1;s5=ss[:,41:].argmin(1)+41
                def exact_distance(refs):
                    R=np.linalg.cholesky(invref[refs])
                    y=R.transpose(0,2,1)@x[jj]@R
                    return np.sum(np.log(np.linalg.eigvalsh(y))**2,axis=1)**.5
                rd=exact_distance(s3);ra=exact_distance(s5)
                stages[9]+=(ra<=.5).sum()
                stages[10]+=(rd<=9/16).sum()
                rem=(ra>.5)&(rd>9/16)
                stages[11]+=rem.sum()
                if rem.any():
                    ii=jj[rem]
                    stages[12]+=(tr[ii]<=.76).sum()
                    j=ii[int(np.argmax(tr[ii]))]
                    best.append(dict(s=float(tr[j]),sample=start+int(j),physical=x[j].tolist(),
                                     q=[float(primal[j]),float(dual[j])],diagnostic='after_all_marks',
                                     tri=float(np.min(depth[np.where(ids==j)[0][0]])),pent=float(sdpent[pos==j][0])))
                    best.sort(key=lambda t:(t.get('diagnostic',''),t['s']),reverse=True);best=best[:4]
            m=int(np.argmax(tr[ids]));j=ids[m]
            best.append(dict(sample=start+int(j),physical=x[j].tolist(),s=float(tr[j]),q=[float(primal[j]),float(dual[j])],
                             nearest_triangle_trace=float(sdtri[pass_all][m]),nearest_pentagon_trace=float(sdpent[pass_all][m])))
            best.sort(key=lambda t:(t.get('diagnostic',''),t['s']),reverse=True);best=best[:4]
        peak=np.maximum(peak,[tr.max(),tr[ok].max(),tr[pos[pass_tri]].max(initial=0),tr[pos[pass_all]].max(initial=0),
                                 sdtri.max(initial=0),sdpent.max(initial=0)])
    return dict(seed=seed,count=count,stages=stages.tolist(),peaks=peak.tolist(),examples=best)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--count',type=int,default=120000);p.add_argument('--seed',type=int,default=369034)
    args=p.parse_args()
    out=simulate(args.seed,args.count)
    (DATA/'five_frame_trial.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['stages'],out['peaks'])
