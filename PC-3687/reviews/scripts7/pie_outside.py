"""Are there zeros of N(.,t) outside the boxes used in pie_scan.py?  Argument principle on: left box (-60,-5)x(-60,60) and upper box (-5,60)x(1.2T+4,60) (and lower one if Im t!=0).
usage: pie_outside.py"""
import sys
import pie_scan as S
from multiprocessing import Pool
from flint import ctx
def job(t):
    ctx.prec = 400; T = t.real; out = []
    for box in ((-60.03, -5.02, -60.01, 60.02), (-5.02, 60.3, 1.2*T+4, 60.02))+(((-5.02, 60.3, -60.01, -1.2*T-4),) if t.imag else ()):
        try: c, m = S.boundary(t, *box, .12); out.append('%.3f (%.2f)' % (c, m))
        except ArithmeticError as e: out.append('precision')
    return t, out
if __name__ == '__main__':
    ts = [complex(x, y) for x, y in ((1.37, 0), (3.1, 0), (5.04, 0), (5.04, .1), (7.5, 0), (9, .05), (14.3, 0), (15.02, .1), (17.9, 0))]
    with Pool(5) as p:
        for t, o in p.imap(job, ts, chunksize=1): print('t=%s: zeros in left box, upper box%s (max phase step): %s' % (t, ', lower box' if t.imag else '', '; '.join(o)), flush=True)
