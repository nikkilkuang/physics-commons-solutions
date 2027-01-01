"""M_I: f_0 continued once and twice around t=-1/2 on circles |t+1/2|=r (Remark 2.3): order 1 if all zeros at t=-1/2-r are real there, order 2 if -1/2-r lies between the two branch points of the same k."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, mi_branch as mi
from multiprocessing import Pool
def job(r):
    mp.mp.dps=40; r=mp.mpf(r); h=mp.mpf(10)**(-15); z=mp.findroot(lambda z:mi.NI(z,mp.mpf(3)/4),(mp.mpf(-2.0),mp.mpf(-1.2))); L0=mp.log(mp.mpf(5)/4); L1=mp.log(r)
    z=mi.follow(z,lambda u:mp.exp(L0+(L1-L0)*u)-0.5,h); out=[z]; half=[]
    for k in range(3):
        a=mi.follow(out[-1],lambda u:r*mp.expj(mp.pi*u)-0.5,h); half.append(a); out.append(mi.follow(a,lambda u:r*mp.expj(mp.pi*(1+u))-0.5,h))
    return mp.nstr(r,6),"f_0 after 0,1,2,3 turns: "+", ".join(mp.nstr(mp.chop(x,1e-12),8) for x in out)+";  at t=-1/2-r after 1/2,3/2,5/2 turns: "+", ".join(mp.nstr(mp.chop(x,1e-12),8) for x in half)
if __name__=="__main__":
    with Pool(6) as p:
        for r in p.imap(job,("0.12","0.1005","0.0995","0.095","0.0922","0.08495"),chunksize=1): print(*r,flush=True)
