# break only the common edge E by eps (left coordinate on I->S1, left = side of int gamma), keep E1..E4 : points of D near Sigma
from hp import *
import hp_solve as hs, hp_follow as hf, pickle
def main(tag,epss,n):
    st=pickle.load(open('state_%s.pkl'%tag,'rb')); l=[mpfr(s) for s in st['l']]; eta=mpfr(st['eta']); Jinv=st['Jinv']; sel=st['sel']; t0=time.time()
    al0=[mpfr(s) for s in st['al']]
    with Pool(4) as pool:
        out,inn=hs.gaps(pool,l,al0); p,q=field(l,al0)
        for e in epss:
            eps=mpfr(e); al=list(al0)
            # fixed gap targets: b-values of alpha_0, only b_IS1 changed by -eps ; then E1..E4 must be corrected (they depend on alpha through D)
            for it in range(30):
                r,b,d=hs.residual(pool,l,al,eta)
                r[2]=r[2]+eps       # (out - D - in) = -eps  <=> incoming separatrix of S1 lies at +eps (left) of E
                m=max(abs(x) for x in r)
                if m<mpfr(10)**-50: break
                dl=[-sum(mpfr(Jinv[k,i])*r[i] for i in range(9)) for k in range(9)]
                for k,s in enumerate(sel): al[s]+=dl[k]
            out,inn=hs.gaps(pool,l,al); p,q=field(l,al)
            e1=follow(p,q,"S2I'",out["S2I'"],["I'I","I'M'"]); eE=follow(p,q,"I'I",e1[1],['IS1','IS2'])
            gap=left('IS1')*(inn['IS1']-eE[1])
            refs={"S2I'":out["S2I'"],"I'I":e1[1],'IS1':eE[1],'S1M':out['S1M'],'MI':out['MI'],'IS2':inn['IS2'],"S1I'":out["S1I'"],"I'M'":inn["I'M'"],"M'S2":out["M'S2"]}
            J=[('w ',l,al,('IS1',out['IS1']),1,refs,n,eta),("w'",l,al,("S2I'",inn["S2I'"]),-1,refs,n,eta)]
            print('eps target %s  realised %.3e  (res %.1e)'%(e,float(gap),float(m)))
            for name,o in pool.imap(hf.job2,J):
                sides=[(a,s) for a,s,*_ in o if isinstance(s,str)]
                print('   ',name,' '.join('%s:%s'%x for x in sides))
            print('    t %.1f'%(time.time()-t0),flush=True)
main(sys.argv[1],sys.argv[3:],int(sys.argv[2]))
