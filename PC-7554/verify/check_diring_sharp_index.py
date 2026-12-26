"""The fourth mechanical determinant from original six-spacing vacuum charges."""
import csv
from pathlib import Path

import mpmath as mp
from check_diring_shape_theorem import original, original_derivatives, log_source

def independent(s,f):
    rods,_=original(s,f)
    M=original_derivatives(rods)
    p,l,u,q,k,d=rods
    spin=mp.matrix(6,2)
    spin[:,0]=M[:,0]
    spin[:,1]=M[:,3]-q/u*M[:,2]
    shapes=mp.matrix(6,4)
    for col,coordinate in enumerate((1,4,5)):shapes[:,col]=M[:,coordinate]
    shapes[:,3]=M[:,2]/u
    fixed=shapes-spin*(spin[:2,:]**-1)*shapes[:2,:]
    force=mp.matrix([list(fixed[2,:]),list(fixed[3,:]),list(-fixed[5,:]),list(-fixed[4,:])])
    return mp.det(force)

def main():
    mp.mp.dps=135
    cusp=mp.findroot(lambda x:3*x**3-6*x*x-10*x-4,3)
    fractions=['1e-15','1e-9','.001','.02','.1','.25','.4','.5','.6','.75','.9','.98','.999',
               '.999999999','.999999999999999']
    rows=[]
    for ftext in fractions:
        f=mp.mpf(ftext)
        root=mp.findroot(lambda s:independent(s,f),(mp.mpf('2.4'),mp.mpf('3.4')),tol=mp.mpf('1e-89'))
        assert mp.mpf('2.4')<root<cusp
        delta=mp.mpf('1e-7')
        low=independent(root-delta,f);high=independent(root+delta,f)
        assert low<0<high
        residual=abs(independent(root,f))/min(f,1-f)
        assert residual<mp.mpf('1e-85')
        physical=max(abs(x) for x in list(log_source(original(root,f)[0]))[-2:])
        assert physical<mp.mpf('1e-88')
        slope=(cusp-root)/min(f,1-f)
        rows.append([ftext,*[mp.nstr(v,25) for v in (root,low,high,residual,physical,slope)]])
    assert abs(mp.mpf(rows[0][-1])-mp.mpf(rows[1][-1]))<mp.mpf('1e-6')
    assert abs(mp.mpf(rows[-1][-1])-mp.mpf(rows[-2][-1]))<mp.mpf('1e-6')
    with Path(__file__).with_name('isorotating_diring_index_crossings.csv').open('w',newline='') as file:
        writer=csv.writer(file)
        writer.writerow(('outer_horizon_fraction','index_transition','lower_side_determinant',
                         'upper_side_determinant','normalized_zero_error','balance_error','endpoint_secant'))
        writer.writerows(rows)
    print('Original-charge roots:',len(rows),'largest normalized residual',max(float(x[4]) for x in rows))
    print('Equal-rod crossing',rows[7][1],'endpoint secants',rows[0][-1],rows[-1][-1])
if __name__=='__main__':main()
