import mpmath as mp, importlib.util
spec=importlib.util.spec_from_file_location('kl','reviews/scratch_N/k_levels.py'); kl=importlib.util.module_from_spec(spec); spec.loader.exec_module(kl)
import random
mp.mp.dps=15000
def lev(l,eta):
    cons={}
    rnd=random.Random(3)
    for v,cs in dict(I=['f12','f1','out','f23'],Ip=['f23','f12','out','f2'],S1=['f1','f12'],S2=['f23','f2'],M=['f1'],Mp=['f2']).items():
        for c in cs: cons[(v,c)]=mp.mpf(rnd.uniform(0.3,3))
    th={k:mp.mpf(0) for k in ['M','S1','I','Ip','S2','Mp']}
    l=[mp.mpf(v) for v in l]
    w,w2,wp,wp2,geo=kl.run(l,eta,th,cons)
    return w,w2,wp,wp2,geo
import time
# reduce number of steps by monkeypatching: run() uses 60 steps; restrict by editing the module source
src=open('reviews/scratch_N/k_levels.py').read().replace(',60)',',13)')
ns={}
exec(compile(src.split("if __name__=='__main__':")[0],'x','exec'),ns); mp.mp.dps=15000
kl.run=ns['run']
for l in [('2.60132','0.392877','1.16647'),('0.98914','0.368771','1.78894'),('1.13155','0.405836','2.50565'),('1.10343','0.406593','2.03256')]:
    t=time.time()
    w,w2,wp,wp2,geo=lev(l,60)
    print(l,kl.follows(w[:13],kl.cyc_g),kl.follows(wp[:13],kl.cyc_gp_b),[mp.nstr(-mp.log(o[1]-geo['x1'])*mp.mpf(l[0])/60,5) for o in w if o and o[0]=='S2Ip'],round(time.time()-t,1))
