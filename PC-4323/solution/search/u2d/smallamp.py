"""leading coefficient of the branches that leave the 2009 family at the zero modes cos(m phi), m = 3, 4, 5, 6 (states st/c{m}_p_0.npz of dcross.py):  beta - 4 = c a^2 + O(a^4) , a = maximum over the disc of |first-order change of phi|.
phi_1 is largest on the axis r = 1 at the angle 0; the value there comes from the interpolating polynomial, not from the nearest grid point (dbr.py uses the largest value at a grid point).  usage: smallamp.py"""
from auto import *
for m in (3,4,5,6):
    d=np.load('st/c%d_p_0.npz'%m); A=U2(m,int(d['Nr']),int(d['Na']),1.,kap=float(d['kap']) or None); c=[]
    for Nr,Na in ((28,14),(36,18)):
        B=U2(m,Nr,Na,1.); U0=transfer(A,B,d['U']); v=np.concatenate([A.interp(f,B.R,B.A) for f in A.split(d['v'][:3*A.N])]); p=v[B.N:2*B.N]; r=np.linspace(0,1,201); ang=(0.,np.pi/m); w=np.array([[abs(B.interp(p,[x],[t])[0]) for t in ang] for x in r]); i=np.unravel_index(w.argmax(),w.shape); v=v/w.max(); assert np.abs(v[B.N:2*B.N]).max()<=1+1e-12
        k=B.N+np.argmax(np.abs(v[B.N:2*B.N])); row=np.append(v,0.); a=np.array([.02,.03,.04]); q=[]
        for s in a: U,b,nd,_,_,_=newton(B,U0+s*v,4.,row,row@np.append(U0+s*v,4.),it=25,tol=1e-11); assert nd<1e-9; q.append((b-4)/s**2)
        c.append(np.polyfit(a**2,q,2)[-1])
    print('m = %d: maximum of |phi_1| at r = %.3f, angle %.3f ; (beta-4)/a^2 for a = .02, .03, .04: %.4f %.4f %.4f ; extrapolated to a = 0: %.3f (28x14 grid), %.3f (36x18 grid)'%(m,r[i[0]],ang[i[1]],*q,*c),flush=True); assert abs(c[0]-c[1])<.03
