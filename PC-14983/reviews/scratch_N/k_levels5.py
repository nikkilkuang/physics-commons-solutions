# the eight cases that failed in k_levels2.py, with their ORIGINAL eta=150, constants and exponent errors, but more digits
import mpmath as mp, random, sys, time
part=int(sys.argv[1]); dps=int(sys.argv[2])
src=open('reviews/scratch_N/k_levels.py').read().replace(',60)',',13)').split("if __name__=='__main__':")[0]
ns={}; exec(compile(src,'x','exec'),ns)
bad=['2.60132','0.98914','1.13155','2.41273','1.24532','2.32378','0.982149','1.10343']
mp.mp.dps=1200
rnd=random.Random(5); cases=[]
for n in range(378):
    while True:
        l=[mp.e**mp.mpf(rnd.uniform(-1.0,1.0)) for _ in range(3)]
        if l[2]**2>1.1*l[0]*l[1] and l[0]**2>1.1*l[1]*l[2]: break
    if mp.nstr(l[0],6) in bad: cases.append((n,l))
def test(l,seed,dig,eta=150,delta=0.001):
    mp.mp.dps=dig
    r=random.Random(seed); th={k:mp.mpf(r.uniform(-delta,delta)) for k in ['M','S1','I','Ip','S2','Mp']}; C={}
    for v,cs in dict(I=['f12','f1','out','f23'],Ip=['f23','f12','out','f2'],S1=['f1','f12'],S2=['f23','f2'],M=['f1'],Mp=['f2']).items():
        for c in cs: C[(v,c)]=mp.mpf(r.uniform(0.3,3))
    w,w2,wp,wp2,geo=ns['run'](l,eta,th,C)
    return ns['follows'](w,ns['cyc_g']),all(o not in(None,'hit') and o[0]==['IS2','S2Ip','IpI'][i%3] for i,o in enumerate(w2)),ns['follows'](wp,ns['cyc_gp_b']),all(o not in(None,'hit') and o[0]==['S1Ip','IS1','IpI'][i%3] for i,o in enumerate(wp2))
if part==0: print('cases found',len(cases),'backend',mp.libmp.BACKEND)
for i,(n,l) in enumerate(cases):
    if i%3!=part: continue
    t=time.time(); print(n,[mp.nstr(v,6) for v in l],'1200 digits',test(l,n,1200),f'{dps} digits',test(l,n,dps),'t',round(time.time()-t,1),flush=True)
