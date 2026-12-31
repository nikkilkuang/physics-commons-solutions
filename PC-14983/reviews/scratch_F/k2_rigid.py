# Resumable version of k_rigid.py: state (al, J, sel) is stored between runs, each run < 1 min.
# usage: k2_rigid.py eps kappa l1 l2 l3 ; quasi-Newton (Broyden update of J on the 9 selected monomials) at fixed kappa, starting from kappa=0
import sys, time, pickle, os
import numpy as np, gmpy2
from gmpy2 import mpfr
import k_rigid as K
from hp import *
if __name__=='__main__':
    t0=time.time(); eps=mpfr(sys.argv[1]); kap=mpfr(sys.argv[2]); l=[mpfr(s) for s in sys.argv[3:6]]
    f='k2_%s_%s.pkl'%(sys.argv[1],sys.argv[2]); K.setup(eps); names=list(hp_sad:=__import__('hp').sad0)
    from scipy.linalg import qr
    from multiprocessing import Pool
    st0={k:(mpfr(v[0]),mpfr(v[1])) for k,v in __import__('hp').sad0.items()}
    with Pool(4) as pool:
        if os.path.exists(f):
            s=pickle.load(open(f,'rb')); al=[mpfr(x) for x in s['al']]; J=s['J']; sel=s['sel']; st={k:(mpfr(a),mpfr(b)) for k,(a,b) in s['st'].items()}; b=None; hist=s['hist']; kk=s['kk']
        else:
            al=[mpfr(0)]*15; st=st0; b0=K.gapsv(pool,l,al,mpfr(0),eps,st); h=mpfr('1e-25'); J=np.zeros((9,15))
            for j in range(15):
                a2=list(al);a2[j]+=h; b1=K.gapsv(pool,l,a2,mpfr(0),eps,st)
                for i in range(9): J[i,j]=float((b1[i]-b0[i])/h)
            sc=1/np.linalg.norm(J,axis=1); _,_,piv=qr(sc[:,None]*J,pivoting=True); sel=sorted(piv[:9]); hist=[]; kk=0
        def ev(al,st,kv):
            p,q=K.fld(l,al,kv); st={k:K.newton(p,q,*v) for k,v in st.items()}
            return K.gapsv(pool,l,al,kv,eps,st),st
        A=J[:,sel].copy(); KS=[0.25,0.5,0.75,1.0]
        done=False
        while time.time()-t0<44:
            kv=kap*mpfr(KS[kk]); b,st=ev(al,st,kv); m=max(abs(x) for x in b)
            while m>mpfr(10)**(-6 if kk<3 else -25) and time.time()-t0<46:
                d=K.msolve(A,[-x for x in b]); al2=list(al)
                for k,j in enumerate(sel): al2[j]+=d[k]
                b2,st2=ev(al2,st,kv)
                if b2 is None: d=[x/4 for x in d]; al2=list(al); [al2.__setitem__(j,al2[j]+d[k]) for k,j in enumerate(sel)]; b2,st2=ev(al2,st,kv)
                df=np.array([float(b2[i]-b[i]) for i in range(9)]); dd=np.array([float(x) for x in d]); n2=dd@dd
                if n2>1e-60: A=A+np.outer(df-A@dd,dd)/n2
                al,st,b=al2,st2,b2; m=max(abs(x) for x in b); hist.append('%.0e'%float(m))
            if m<=mpfr(10)**(-6 if kk<3 else -25):
                if kk==3: done=True; break
                kk+=1
        J[:,sel]=A
        pickle.dump({'al':[str(x) for x in al],'J':J,'sel':sel,'st':{k:(str(a),str(c)) for k,(a,c) in st.items()},'hist':hist,'kk':kk},open(f,'wb'))
        p,q=K.fld(l,al,kap*mpfr(KS[kk])); lam={}
        for k,v in st.items(): a,c,_=K.eig(p,q,v); lam[k]=float(-c/a)
        print('eps',sys.argv[1],'stage kappa',float(kap)*KS[kk],'done',done,'max gap %.1e'%float(m),'t %.1f'%(time.time()-t0),'hist',hist[-8:])
        if done: print('  exponents',{k:round(v,5) for k,v in lam.items()}); print('  products: p %.6f  q %.6f'%(lam['I']*lam['S1']*lam['M'],lam["I'"]*lam['S2']*lam["M'"]))
