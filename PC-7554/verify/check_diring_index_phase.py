"""Original-coordinate signs of the thin complement and the least fourth-index transition."""
from pathlib import Path
import csv
import mpmath as mp
import sympy as sp
from flint import arb,ctx
from check_diring_sharp_index import independent
from check_diring_shape_theorem import original,original_derivatives
from verify_diring_index_phase import lowforce

def complement(u,f):
    rods,_=original(u*u,f)
    deriv=original_derivatives(rods)
    p,l,gap,q,k,d=rods
    # Independent controls p,q,l,k in log units, with g fixed.
    A=mp.matrix(4)
    dcol=mp.matrix(4,1);right=mp.matrix(1,4)
    matrix=[deriv[:,0],deriv[:,3]-q/gap*deriv[:,2],deriv[:,1],deriv[:,4]]
    for i,col in enumerate(matrix):
        for j in range(4):A[j,i]=col[j]
        right[0,i]=-col[5]
    for i in range(4):dcol[i]=deriv[i,5]
    ref=(-deriv[5,5]-(right*(A**-1)*dcol)[0,0])/u**3
    v=lowforce(arb(mp.nstr(u,125)),arb(mp.nstr(f,125)))
    test=mp.mpf(v.mid().str(100,radius=False))
    assert ref<0 and abs(test-ref)<mp.mpf('1e-62')
    return ref,abs(test-ref)
def minimum_check():
    # Differentiate only independent real original-coordinate determinant samples.
    h=mp.mpf('1e-14')
    def df(s,f):
        return (-independent(s,f+2*h)+8*independent(s,f+h)-8*independent(s,f-h)+independent(s,f-2*h))/(12*h)
    s,f=mp.findroot(lambda s,f:(independent(s,f),df(s,f)),(mp.mpf('2.57'),mp.mpf('.54')),tol=mp.mpf('1e-78'))
    curvature=(-independent(s,f+2*h)+16*independent(s,f+h)-30*independent(s,f)+16*independent(s,f-h)-independent(s,f-2*h))/(12*h*h)
    assert curvature<0 and abs(independent(s,f))<mp.mpf('1e-79') and abs(df(s,f))<mp.mpf('1e-78')
    return s,f,curvature
def main():
    mp.mp.dps=146;ctx.prec=445
    rows=[]
    for us,fs in (('1e-9','.000001'),('1e-7','.999999'),('.001','.5'),('.1','.01'),('.15','.99'),
                ('.25','.33'),('.375','.7'),('.5','.05'),('.51','.95'),('.65','.25'),('.75','.5'),('.75','.98')):
        u,f=mp.mpf(us),mp.mpf(fs);result=complement(u,f)
        rows.append((us,fs,*(mp.nstr(v,23) for v in result)))
    with Path(__file__).with_name('isorotating_diring_thin_complement.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow(('sqrt_ratio','outer_fraction','original_normalized_complement','absolute_error'));w.writerows(rows)
    vals=minimum_check()
    with Path(__file__).with_name('isorotating_diring_least_index_original.csv').open('w',newline='') as out:
        w=csv.writer(out);w.writerow(('critical_ratio','outer_fraction','second_fraction_derivative'))
        w.writerow([mp.nstr(v,46) for v in vals])
    print('Original thin complements',len(rows),'largest absolute difference',max(float(r[-1]) for r in rows))
    print('Independent least transition',*[mp.nstr(v,42) for v in vals])
if __name__=='__main__':main()
