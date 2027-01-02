"""Real-modulus quadrature on the D ellipses and a consecutive radial join."""
import argparse
from fractions import Fraction
import json
from math import factorial, nextafter, inf
from pathlib import Path

from flint import arb, ctx

from radial_contour import norm_floor

DATA=Path(__file__).resolve().parent/'data'
OUT=DATA/'local_d_annuli'


def read(path):
    return json.loads(path.read_text())


def val(s):
    q=Fraction(s)
    return arb(q.numerator)/q.denominator


def low(x):
    return nextafter(float(x.lower()),-inf)


def high(x):
    return nextafter(float(x.upper()),inf)


def outer(z,ob,l,h,n,m,d,slices=3):
    a,b=val(z['a']),val(z['b'])
    d=val(d)
    assert 6+2*m<=n and m>=0 and d>=0
    assert 2*m*d*h*h/(1+d*h*h)<7
    bins=z['bins']
    total=arb(0)
    for i,row in enumerate(z['rows']):
        M=sum(arb(p['upper']) for p in row[ob//2])
        for j in range(slices):
            th=arb(i*slices+j).union(arb(i*slices+j+1))*arb.pi()/(2*bins*slices)
            x=a*th.cos();y=b*th.sin()
            norm2=b*b+(a*a-b*b)*th.cos()**2
            norm=norm2.sqrt()
            speed=(b*b+(a*a-b*b)*th.sin()**2).sqrt()
            # 1+d z²=(1+d(x²-y²))+2idxy.
            weight=((1+d*(x*x-y*y))**2+4*d*d*x*x*y*y).sqrt()**m
            for sg in (-1,1):
                rr=sg*x
                pieces=[]
                for k in range(3):
                    u=(l+(h-l)*k/3).union(l+(h-l)*(k+1)/3)
                    g=d*u**2
                    delta=2*m*g/(1+g)
                    den=(rr-u)**2+y**2
                    re=(n+1-delta)*rr-(n-delta)*u
                    im=(n+1-delta)*y
                    assert den>0 and norm>u
                    pieces.append((u**(n-1)*(re**2+im**2).sqrt()/
                                   (norm**(n+1)*den*(1+g)**m)).upper())
                total+=speed*weight*M*max(pieces)
    return (total/(2*bins*slices)).upper()


def join(zfile,xfile):
    z=read(zfile);src=read(xfile)
    assert src['contour']==zfile.name
    angular={(v['ob'],v['l'],v['h']):v for v in read(OUT/'angular_checked_12_30_64.json')}
    mass=read(DATA/'radial_tensor_8.json')['omitted_mass']
    rows=[];last={0:val('3/16'),2:val('3/16')}
    for row in src['bands']:
        ob=row['ob'];lo,hi=row['l'],row['h'];l,h=val(lo),val(hi)
        n,m,d=row['n'],row['m'],row['d']
        actual_orders=[k for k in (9,10) if k<=n]
        for k in actual_orders:
            checked=read(DATA/f'radial_check_{k}.json')
            assert checked['degree']==k and max(checked['max_disjointness'])<.0003
        ang=angular[ob,lo,hi]
        poly=min(ang['polynomial_lower'],ang['proposed'])
        finite=sum(min(arb(0),norm_floor(k,ob))*h**(k-2)/factorial(k-1) for k in range(7,n+1))
        omitted=min((arb(v[1][ob])*sum(k*h**(k-2)/val(R)**k for k in range(4,n+1))).upper()
                    for R,v in mass.items())
        loss=outer(z,ob,l,h,n,m,d)
        cert=min(row['lower'],low(arb(poly)+finite-omitted-loss))
        if l==last[ob] and cert>0:last[ob]=h
        rows.append(dict(ob=ob,l=lo,h=hi,n=n,m=m,d=d,direct=row['lower'],real_lower=low(arb(poly)+finite-omitted-loss),
                         common=cert,outer=high(loss),omitted=high(omitted),finite=low(finite)))
    joined={}
    for ob in (0,2):
        use=[v for v in rows if v['ob']==ob and val(v['h'])<=last[ob]]
        assert use and use[0]['l']=='3/16' and all(x['h']==y['l'] for x,y in zip(use,use[1:]))
        count=len(use)
        joined[str(ob)]=dict(radius=use[-1]['h'],bands=count,lower=min(z['common'] for z in use))
    dst=OUT/('joined_'+xfile.name)
    dst.write_text(json.dumps(dict(angular_file=zfile.name,complex_file=xfile.name,joined=joined,bands=rows),indent=1)+'\n')
    print(joined,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('complex',type=Path);p.add_argument('--ellipse',type=Path,default=OUT/'paired_contour_2_1_9_8_64_48.json')
    a=p.parse_args();ctx.prec=176;join(a.ellipse,a.complex)
