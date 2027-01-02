"""Inspect continuum gaps of a paired-matrix conic proposal before interval verification."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from matrix_conic import character_grams,local_grams,sample
from matrix_relax import PhysicalProblem,PositiveBlock,spectral_samples
from matrix_variation import derivation,variation_bounds
from spectral_bound import rel
from axis_functional import radial
from stationary_shell import shell_data


def run(z,g=1801):
    obj=z['objective'];chart=z['chart'];reverse=z['reverse'];lo,hi=z['shape'];ls=z['floors']
    marks=max(sum(x[0]==s for x in z['shells']) for s in range(4));n=z['degree'];dg=z['derivative']
    from matrix_sector import rate_supports
    supp=rate_supports(z.get('physical_sector'),z['sector'],lo,hi)
    af=z.get("area_floor",513/512)
    prob=PhysicalProblem(chart,obj,reverse,lo,hi,marks,12,ls,supports=supp,area_floor=af,frame=z.get("frame",False),center_mode=z.get("center_mode"))
    M=prob.M;Dp=derivation(M);mean=np.zeros(M.n)
    a=np.array(z['heat']);d=np.array(z['gradient'])
    const=prob.base-rel((n,n),np.ones(1),0,obj)[2]@a
    gaps=[];tail=[]
    for s,j,coeff in z['shells']:
        p=s//2+1;K=4//p;side=s%2 ^ reverse
        slot=s//2*2+side;spec=shell_data(chart,side,p);b,N=spec[j]
        c=np.asarray(coeff[:K+1]);e=np.asarray(coeff[K+1:])
        mean[0]+=c[0]
        for k in range(1,K+1):mean+=c[k]*M.mom[slot,j,k]
        for k,v in enumerate(e):mean+=v*(M.mom[slot,j,k+1]@Dp)/(k+1)
        floor=ls[s%2] if p==1 else max(af,np.sqrt(3)*ls[s%2]/2)**2
        spread=np.sqrt(p*(5-p)*hi/5)
        yl,yh=(np.exp(-spread),np.exp(spread)) if supp is None else (float(supp[slot].lo),float(supp[slot].hi))
        yt=np.linspace(max(floor/b,yl),yh,g)
        def gap(yy):
            y=np.atleast_1d(yy);t=(b*y)**(1/p);x=np.pi*p*t
            H,G,f,_=radial(x,s,obj,n,max(dg,0));w=N*np.exp(-x)/t**(p-1)
            base=w*(f+H@a)-np.polynomial.polynomial.polyval(y-1,c)
            if not len(d):return base
            dd=w*(G@d)/(p*y)-np.polynomial.polynomial.polyval(y-1,e)
            l,h=variation_bounds(y,p,hi)
            if supp is not None:
                dl,dh=supp[slot].bounds(y);l=np.maximum(l,dl);h=np.minimum(h,dh)
            return base+np.minimum(dd*l,dd*h)
        v=gap(yt);j0=int(v.argmin());lower=v[j0]
        if 0<j0<len(v)-1:
            t=minimize_scalar(lambda t:gap(t)[0],bounds=(yt[j0-1],yt[j0+1]),method='bounded')
            lower=min(lower,t.fun)
        gaps.append(float(lower))
    for s in range(4):
        p=s//2+1;spec=shell_data(chart,s%2^reverse,p);b,_=spec[min(marks,len(spec)-1)]
        floor=ls[s%2] if p==1 else max(af,np.sqrt(3)*ls[s%2]/2)**2
        slot=2*(p-1)+(s%2^reverse)
        ymin=np.exp(-np.sqrt(p*(5-p)*hi/5)) if supp is None else float(supp[slot].lo)
        lower=np.pi*p*(max(floor,b*ymin))**(1/p)
        x=np.r_[np.arange(lower,90,.012),np.geomspace(90,90000,500)]
        H,G,f,_=radial(x,s,obj,n,max(dg,0))
        y=f+H@a
        if len(d):
            cap=2*np.sinh(np.sqrt(.8*hi))+hi/5
            l,h=(-cap,cap) if supp is None else (max(-cap,float(supp[slot].rate_lo)/p),min(cap,float(supp[slot].rate_hi)/p))
            y+=np.minimum((G@d)*l,(G@d)*h)
        tail.append((float(y.min()),float(x[y.argmin()])))
    eq=z['equality'];res=mean+M.eqs.T@eq
    svar=0.
    if z['spectral']:
        tags,I=M.rotation_invariants()
        assert [list(k) for k in tags]==[k for k,c in z['spectral']]
        c=np.array([v for k,v in z['spectral']]);res-=c@I
        sval=c@spectral_samples(tags,lo,hi,25,z.get('sector'))
        svar=sval.min()
    yp=sample(M);blocks=list(character_grams(M,yp))
    for B in prob.blocks:
        if isinstance(B,PositiveBlock):blocks.extend(local_grams(B,M,yp))
    assert len(blocks)==len(z['factors'])
    for B,L in zip(blocks,z['factors']):
        L=np.asarray(L);res-=np.einsum('ij,ijk->k',L@L.T,B)
    mag=np.array([u for l,u in prob.ybounds])
    if z.get('tight_moments'):
        from moment_sizes import bounds_for
        mag=np.array(bounds_for(M,hi),float)
    loss=np.sum(abs(res[1:])*mag[1:])
    return dict(base=const,r0=res[0],spectral=svar,absolute_moment_loss=loss,worst_moment=np.max(abs(res[1:])),
        unmarked=tail,marked=gaps,shell_loss=sum(np.minimum(gaps,0)),partial=const+res[0]+svar-loss+sum(gaps),
        max_eq=float(max(abs(np.asarray(eq)))),max_spectral=max([abs(v) for k,v in z['spectral']]+[0.]))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('certificate',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args();rec=run(json.loads(a.certificate.read_text()))
    if a.out:a.out.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    print({k:v for k,v in rec.items() if k!='marked'},flush=True)
