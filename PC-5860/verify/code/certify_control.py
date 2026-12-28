"""Negative control for certify.py: both root certificates must accept the stored digits of z_{2,3} and reject a value shifted by 1e-60."""
from flint import arb, ctx
import certify as CE
ctx.prec=500; z=arb(open('../data/z23_digits.txt').read().strip()[:122]).mid()
for name,m in (('power series',CE.root),('Gegenbauer',CE.root_galerkin)):
    for what,zz in (('stored digits',z),('shifted by 1e-60',(z+arb(10)**(-60)).mid())):
        try: CE.certify(2,3,zz,120,45,L=60,part='root',verbose=False,method=m); r='accepted'
        except AssertionError: r='rejected'
        print('%-13s %-17s %s: %s'%(name,what,r,(r=='accepted')==(zz is z)))
