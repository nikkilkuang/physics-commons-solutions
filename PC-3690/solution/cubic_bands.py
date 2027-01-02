"""A finite closed scale cover for both orientations of the six-shear charts."""
from fractions import Fraction as Q
from pathlib import Path
from time import perf_counter
import argparse,json
from cubic_certificate import Bounds,af,rho,run,ctx


def cover(lo,hi,r,dual):
    out=[]
    def visit(l,h,depth):
        z=run(rho(h),rho(l),af(r),dual,True)
        Bounds.coeff.cache_clear();Bounds.core_chi.cache_clear();Bounds.dual_kernel.cache_clear()
        if min(row['derivative_lower'] for row in z['results'])>=.01 or depth>=12:
            z.update(beta=[str(l),str(h)],radius=str(r));out.append(z)
            print(z['beta'],[round(q['derivative_lower'],6) for q in z['results']],flush=True)
        else:
            m=(l+h)/2
            visit(l,m,depth+1);visit(m,h,depth+1)
    visit(lo,hi,0)
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--limits',nargs=2,type=Q,default=[Q(11,8),Q(5,3)])
    p.add_argument('--radius',type=Q,default=Q(1,2048));p.add_argument('--dual',action='store_true');p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();ctx.prec=160;t=perf_counter()
    z=cover(*a.limits,a.radius,a.dual)
    a.out.write_text(json.dumps(dict(dual=a.dual,records=z,seconds=perf_counter()-t),indent=2)+'\n')
