"""A priori / a posteriori checks of the floating point allowances used in growth.py and evolve.py.
(1) growth.py evaluates polynomials sum a_n T_n(w) at complex w in the ellipse E_rho by Clenshaw's scheme in float64 and allows 2e-13+1e-13*sum|a_n|cosh(n ln rho)
    for the rounding.  A priori: b_k=2w b_{k+1}-b_{k+2}+a_k, |b_k|<=sum_{j>=k}|a_j|U_{j-k}, U_m:=(m+1)rho^m>=|U_m(w)|, every step makes an error
    <=6u(2|w||b_{k+1}|+|b_{k+2}|+|a_k|), propagated by U_k(w):  |error|<=sum_k U_k*6u*(2|w||b_{k+1}|+|b_{k+2}|+|a_k|).   (complex products: relative error <=2 sqrt2 u<3u)
(2) evolve.py uses the matrices T_m(t_q), T_m'(t_q) in 80-bit arithmetic and allows gamma_{Mt+8}, resp. gamma_{Mt+8}m^2: compared with exact values.
(3) evolve.py allows 2e-18*sum k|K_k| for the rounding of k*S (<=8u relative); it is dominated by the unused part 2e-16*sum|K_k| of the operator allowance if h1<=100.
(4) fate.py bounds the rounding error of the evaluation of the polynomials of manifold.py a priori (function rnd); here: comparison with the true error (80-bit evaluation) on some boxes.
usage: verify_rounding.py background_cert.npz kmatrix.npz [mA.npz mNneg.npz mNpos.npz]"""
import sys,os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, fc, growth as gr, evolve; from numpy.polynomial import chebyshev as C; from flint import arb,ctx
a=sys.argv; d=np.load(a[1]); semi=(80,1000); fc.setup(tuple(int(v) for v in d['b']),tuple(int(v) for v in d['semi']),120); rho=float(fc.rho_of(fc.X.bb,semi).upper())*(1+1e-12); F=gr.setup_float(gr.functions(d),rho); u=2.**-53; wmax=(rho+1/rho)/2; b=float(d['b'][0])/float(d['b'][1]); worst=0
for k,o in F.items():
    out=[]
    for c in (o['c'],o['dc']):
        A=(abs(c)*o['w'][:,None]).sum(0); n=len(A); U=(np.arange(n+2)+1)*rho**np.arange(n+2); B=np.array([(A[i:]*U[:n-i]).sum() for i in range(n)]+[0,0]); err=sum(U[i]*6*u*(2*wmax*B[i+1]+B[i+2]+A[i]) for i in range(n)); out.append(err)
    print('%-4s degree %3d  a priori rounding bound: value %.1e, derivative %.1e;  allowance in growth.py %.1e (total error radius %.1e)'%(k,o['c'].shape[1],out[0],out[1],2e-13+1e-13*o['n'],o['e'])); worst=max(worst,out[0]/o['e'])
print('largest ratio (a priori rounding bound of the value)/(error radius used) = %.2g'%worst)
LD=np.longdouble; ul=2.**-64; ctx.prec=200; Mt,dd=24,14
for Q in (Mt+dd+1,):
    tq=-np.cos(np.pi*(np.arange(Q)+.5)/Q); V,D=evolve.cheb_exact(tq,Mt); ev=ed=0.
    for q in range(Q):
        t=arb(float(tq[q])); T=[arb(1),t]; U=[arb(1),2*t]
        for m in range(2,Mt+1): T.append(2*t*T[-1]-T[-2]); U.append(2*t*U[-1]-U[-2])
        toarb=lambda x:(lambda h:arb(h)+arb(float(x-LD(h))))(float(x))
        for m in range(Mt+1): ev=max(ev,float(abs(toarb(V[q,m])-T[m]).upper())/ul); ed=max(ed,float(abs(toarb(D[q,m])-(m*U[m-1] if m else arb(0))).upper())/ul/max(1,m*m))
    print('80-bit matrices: |T_m-exact|<=%.1f u, |T_m\'-exact|<=%.1f u m^2  (allowed: %d u)  %s'%(ev,ed,Mt+8,'OK' if max(ev,ed)<4 else 'FAILS'))
K=np.load(a[2]); print('h1=%d  (needs <=100) %s'%(len(K['Kre'])-1,'OK' if len(K['Kre'])<=101 else 'FAILS'))

if len(a)>3:
    import fate; x=np.linspace(-1,1,801)
    for fn,keys in ((a[3],'qHp'),(a[4],'qHpgk'),(a[5],'qHpgk')):
        d=np.load(fn); A=fn==a[3]; n=int(d['P']) if A else len(d['box']); w={}
        for i in sorted({0,n//3,2*n//3,n-1}):
            for k in keys:
                c=d['%s%s%d'%(k,'' if A else '_',i)]; cs=[(k,c,None)]+([('Z',fate.dc(c,2,fate.B0),c)] if k=='H' else [])
                for kk,f,h in cs:
                    v=f.sum((0,1)); e=v.astype(LD) if h is None else C.chebder(h.astype(LD).sum((0,1)))*(LD(40)/21); w[kk]=max(w.get(kk,0),float(abs(C.chebval(x,v)-C.chebval(x.astype(LD),e)).max())/fate.rnd(f,h))
        print('%s: (true rounding error)/(a priori bound): %s  %s'%(os.path.basename(fn),' '.join('%s %.3f'%z for z in w.items()),'OK' if max(w.values())<=1 else 'EXCEEDED'),flush=True)
