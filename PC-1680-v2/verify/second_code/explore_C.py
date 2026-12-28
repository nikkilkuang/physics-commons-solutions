"""floating point exploration (no proof) on the overlap 1/2<=s_D<=1: several norms of C_1, C_2 at sigma=0.555
(the operator norms are 1.891 and 3.616; larger numbers appear only for cruder norms), and the largest K_0 and
e=4r+(12K_0^2+2|Riem|_+)/N at sigma=0.54 and 0.57."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from explore_d import *
def f(args):
    z1,z2=args
    p = params(t_of_sigma(fmpq(555,1000)), asqrt)
    q = Geo(arb(z1), arb(z2), p, 2)
    H = [float(h.c[0]) for h in q.H]; dl = [float(v.c[0]) for v in q.dlogmu]; dH=[float(q.dH[i][i].c[0]) for i in range(2)]
    out=[]
    for i in range(2):
        SY = npm(slots.SY_on_f(q.Y[i],0)); I=np.eye(15)
        C = -H[i]*dl[i]*I+2*H[i]*SY
        B = C-dH[i]*I
        Cm = H[i]*dl[i]*I+2*H[i]*SY
        n=lambda A: np.linalg.norm(A,2)
        out += [n(C), n(B), n(Cm), n(2*H[i]*SY), np.linalg.norm(C), np.sqrt(abs(C).sum(0).max()*abs(C).sum(1).max()), n(abs(C)), n((C+C.T)/2), n((C-C.T)/2), abs(H[i]*dl[i]),
                np.sqrt(abs(C.T@C).sum(1).max()), np.sqrt(abs(C@C.T).sum(1).max())]
    return out
pts=[(-.18+.36*i/24,-.3+.6*j/24) for i in range(25) for j in range(25) if max(abs(i-12),abs(j-12))>=6]
with Pool(8) as pool: r=np.array(pool.map(f,pts))
names=['C','B','C with + dlogmu','2H SY','Frobenius C','sqrt(1-norm*inf-norm)','| |C| |','sym C','skew C','|H dlogmu|','sqrt(max row sum C^T C)','sqrt(max row sum C C^T)']
for i in range(2):
    for k,nm in enumerate(names):
        c=r[:,i*len(names)+k]; j=c.argmax(); print(i+1, '%-24s max %.4f at (%.3f,%.3f)  min %.4f'%(nm,c[j],*pts[j],c.min()))
from adm_frame import adm_values
def g(args):
    z1, z2, sg = args
    q = Geo(arb(z1), arb(z2), params(t_of_sigma(sg), asqrt), 2); q.riemann()
    r2, K2, R2 = [float(v) for v in adm_values(q)]
    return K2**.5, 4*r2**.5+(12*K2+2*R2**.5)/N, z1, z2, float(int(sg.p)/int(sg.q))
with Pool(8) as pool: r = pool.map(g, [(a, b, s) for (a, b) in pts for s in (fmpq(54, 100), fmpq(57, 100))])
for k, nm in enumerate(('K_0', 'e')): print('largest %-4s %.6f at (%.3f,%.3f), sigma=%.2f' % (nm, *[max(r, key=lambda v: v[k])[m] for m in (k, 2, 3, 4)]))
