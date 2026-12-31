from hp import *
import numpy as np, pickle
def gaps(pool,l,al):
    r=pool.map(job,[(l,al,k,a) for a in order for k in ('out','in')],chunksize=1)
    out={a:r[2*i] for i,a in enumerate(order)}; inn={a:r[2*i+1] for i,a in enumerate(order)}
    return out,inn
def Djob(args):
    l,al,a,y,targets=args; p,q=field(l,al); return follow(p,q,a,y,targets)
def residual(pool,l,al,eta):
    out,inn=gaps(pool,l,al); b={a:left(a)*(out[a]-inn[a]) for a in order}
    e=lambda s:gmpy2.exp(-s); x1=e(eta/l[0]);x2=e(eta/l[1]);y1=e(eta/(2*l[1]));z1=e(eta/(2*l[0]))
    D=pool.map(Djob,[(l,al,"S2I'",inn["S2I'"]+left("S2I'")*x1,["I'I","I'M'"]),(l,al,"I'I",inn["I'I"]-left("I'I")*x2,['IS1','IS2']),
                     (l,al,'MI',inn['MI']-left('MI')*y1,['IS1','IS2']),(l,al,"S1I'",inn["S1I'"]+left("S1I'")*z1,["I'I","I'M'"])],chunksize=1)
    exp_t=["I'I",'IS1','IS2',"I'M'"]
    assert [d[0] for d in D]==exp_t,[d[0] for d in D]
    d=[left(t)*(D[i][1]-out[t]) for i,t in enumerate(exp_t)]   # left coordinate relative to the outgoing separatrix
    r=[b["S2I'"]-x1, b["I'I"]+d[0]+x2, b['IS1']+d[1], b['S1M'], b['MI']+y1, b['IS2']+d[2], b["S1I'"]-z1, b["I'M'"]+d[3], b["M'S2"]]
    return r,b,d
if __name__=='__main__':
    t0=time.time(); l=[mpfr(s) for s in sys.argv[1:4]]; eta=mpfr(sys.argv[4]); tag=sys.argv[5]
    fn='state_%s.pkl'%tag
    with Pool(4) as pool:
        if os.path.exists(fn):
            st=pickle.load(open(fn,'rb')); al=[mpfr(s) for s in st['al']]; Jinv=st['Jinv']; sel=st['sel']
        else:
            al=[mpfr(0)]*15; h=mpfr('1e-20'); base_=gaps(pool,l,al); J=np.zeros((9,15))
            for j in range(15):
                a2=list(al); a2[j]=h; g=gaps(pool,l,a2)
                for i,a in enumerate(order): J[i,j]=float(left(a)*((g[0][a]-g[1][a])-(base_[0][a]-base_[1][a]))/h)
            print('singular values of the 9x15 gap matrix',np.round(np.linalg.svd(J)[1],4))
            from scipy.linalg import qr
            _,_,piv=qr(J,pivoting=True); sel=sorted(piv[:9]); print('monomials',[MON[k] for k in sel],'cond',np.linalg.cond(J[:,sel]))
            Jinv=np.linalg.inv(J[:,sel]); st={'l':[str(x) for x in l],'eta':str(eta),'sel':sel,'Jinv':Jinv}
        for it in range(40):
            if time.time()-t0>42: break
            r,b,d=residual(pool,l,al,eta); m=max(abs(x) for x in r)
            print('it',it,'max residual %.3e'%float(m),'t %.1f'%(time.time()-t0),flush=True)
            if m<mpfr(10)**-52: break
            dl=[-sum(mpfr(Jinv[k,i])*r[i] for i in range(9)) for k in range(9)]
            for k,s in enumerate(sel): al[s]+=dl[k]
        st['al']=[str(x) for x in al]; st['res']=float(m); pickle.dump(st,open(fn,'wb'))
        print('max|alpha| %.3e'%max(abs(float(x)) for x in al))
