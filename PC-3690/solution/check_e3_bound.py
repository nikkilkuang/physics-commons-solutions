"""Global Ê3 competitor domain and validation of its conditional multipliers."""
from math import pi
import json
from flint import arb,ctx
from certify import PI,X2,X4,X5,XI2DER,CFP
from verify_spectral import DATA,Functional,scaled
from ambient import bounds

def small_vector():
    qmax=arb(1)/16
    lower_const=-arb(5)/6-X2*(arb(1)/5+CFP)-XI2DER
    K=5*(-PI*qmax).exp()/(8*PI)
    w=arb(16).log()
    target=arb('68.831070127')*X4*X5
    end=lower_const-X2*w/6+K*(5*w/6).exp()
    slope=-X2/6+5*K*(5*w/6).exp()/6
    assert end>target and slope>0
    C=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
    limit=bounds(arb('.56'))[1];count=0
    stack=[(1/16,limit)]
    while stack:
        l,r=stack.pop();xl=PI*arb(l);xr=PI*arb(r)
        j1=(-xr).exp()/xr
        j15=((-xl).exp()+(PI/xl).sqrt()*xl.sqrt().erfc()/2)/xl
        if C+j1-j15/4>target:count+=1;continue
        assert r-l>1e-11
        mid=(l+r)/2;stack.extend([(mid,r),(l,mid)])
    x=PI*arb('.63');j1=(-x).exp()/x;j15=((-x).exp()+(PI/x).sqrt()*x.sqrt().erfc()/2)/x
    assert C+j15-j1/4>target
    return dict(small_q=1/16,lower_numerator=str(end),target=str(target),slope=str(slope),intermediate_cells=count)

def sharpen(f,starts):
    delta=arb('68.831070127')-f.lower
    out=[]
    for slot,end in enumerate(['.989','1.012']):
        cap=bounds(PI*arb(end))[1]
        assert starts[slot]<cap
        stack=[(starts[slot],cap)];num=0
        while stack:
            l,r=stack.pop()
            if f.residual_lower(slot,l,r)>delta*arb(r).exp():num+=1;continue
            assert r-l>1e-11
            mid=(l+r)/2;stack.extend([(mid,r),(l,mid)])
        out.append([end,num])
    return out

def main():
    ctx.prec=192
    part=small_vector()
    path=DATA/'lower_E3_compact_19.json'
    obj=json.loads(path.read_text());starts=obj['certified_starts']
    vals=[PI*arb('.56'),PI*arb('.63'),PI*arb(3).sqrt()*arb('.56'),PI*arb(3).sqrt()*arb('.63')]
    assert all(a>b for a,b in zip(vals,starts))
    f=Functional(path);assert f.verify(starts)==obj['checks']
    out=dict(presplit=part,lower=str(f.lower),sharp_systoles=sharpen(f,starts))
    (DATA/'e3_bound_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':main()
