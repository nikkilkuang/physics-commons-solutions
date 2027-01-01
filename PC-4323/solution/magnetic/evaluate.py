"""[N] Evaluates the stored numerical solutions of Section 8.8 (l is called k in the programs): c_1, range of Gamma, and the equations (8.18), which were not imposed.  Output: evaluate.txt.
k<l>_p<p>.npz : hp finite elements of degree p (hp_cone.py).  The large elements end at theta = 1.178; nearer to the pole theta = pi/2, chi = 0 the elements are small and the second derivatives of the finite element functions,
which enter C11, are less accurate; both regions are listed.
independent/sol_k<l>_N<N>.npz : spectral code in isothermal coordinates, in which everything is smooth at the pole (independent/e4_global.py; the solutions were made by e4_root.py)."""
import os,sys,warnings,numpy as np
H_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H_,os.path.join(H_,'independent')]; warnings.filterwarnings('ignore')
import scipy.sparse.linalg as sl, hp_cone as hp, e4_global as eg
bad=0
def pts(edges,lo,hi,n):
    # n+1 points in every element (one-sided limits at its ends), restricted to [lo,hi]
    o=[]
    for a,b in zip(edges[:-1],edges[1:]):
        a,b=max(a,lo),min(b,hi)
        if b>a: o.append(np.linspace(a+1e-12*(b-a),b-1e-12*(b-a),n+1))
    return np.concatenate(o)
print('hp finite elements for (8.16), (8.17); C11, C12 of (8.18): maximum over 41 x 41 points in every element, one-sided limits at the element boundaries included, 0 <= chi <= c_1')
for l,ps in ((2,(5,6,7,8)),(3,(5,6,7))):
    for p in ps:
        z=np.load(os.path.join(H_,'k%d_p%d.npz'%(l,p))); c,u=float(z['c1']),z['u']; H=hp.HP(c,p,int(z['nt']),int(z['nc'])); R,J=H.asm(u,1-1/l); s=abs(sl.spsolve(J,-R)).max(); G=np.exp(u[:H.N])
        ch=pts(H.C.e,0,c,40); m=[]
        for lo,hi in ((.1,1.17),(1.178098,1.2)): th=pts(H.T.e,lo,hi,40); C11,C12=map(abs,hp.constraints(H.fields(u,th,ch),th)); m.append((C11.max(),C12.max()))
        print('  l=%d degree %d: Newton step %.0e  c_1=%.6f  Gamma in [%.5f, %.5f]  0.1<=theta<=1.17: max|C11|=%.1e max|C12|/Gamma=%.1e   1.1781<=theta<=1.2: max|C11|=%.1e'%(l,p,s,c,G.min(),G.max(),m[0][0],m[0][1],m[1][0])); bad|=not s<1e-8
print('independent spectral code for (8.6), (8.7), (8.9); |T| = size of the trace-free tensor (8.8), i.e. of both components, at all interior nodes')
for l,N in ((2,26),(3,24)):
    z=np.load(os.path.join(H_,'independent','sol_k%d_N%d.npz'%(l,N))); d=eg.Dom(l,float(z['delta']),N); u=z['u']; F,A=eg.resjac(d,u); s=abs(np.linalg.solve(A,-F)).max(); r=eg.analyse(d,u)
    print('  l=%d N=%d: Newton step %.0e  c_1=%.6f  Gamma in [%.5f, %.5f]  max|T|=%.1e'%(l,N,s,r['c1'],r['G'].min(),r['G'].max(),r['T'][d.int].max())); bad|=not s<1e-8
print('ALL OK (every stored function solves its discrete equations)' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
