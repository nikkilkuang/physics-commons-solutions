import mpmath as mp, random
src=open('reviews/scratch_N/k_levels.py').read().replace(',60)',',13)').split("if __name__=='__main__':")[0]
ns={}; exec(compile(src,'x','exec'),ns); mp.mp.dps=15000
def cons(seed):
    rnd=random.Random(seed); th={k:mp.mpf(rnd.uniform(-0.001,0.001)) for k in ['M','S1','I','Ip','S2','Mp']}; C={}
    for v,cs in dict(I=['f12','f1','out','f23'],Ip=['f23','f12','out','f2'],S1=['f1','f12'],S2=['f23','f2'],M=['f1'],Mp=['f2']).items():
        for c in cs: C[(v,c)]=mp.mpf(rnd.uniform(0.3,3))
    return th,C
for l in [('2.60132','0.392877','1.16647'),('0.98914','0.368771','1.78894'),('1.13155','0.405836','2.50565'),('2.41273','0.423682','1.28445'),('1.24532','0.446004','2.39828'),('2.32378','0.388992','1.39625'),('0.982149','0.372339','1.92978'),('1.10343','0.406593','2.03256')]:
    L=[mp.mpf(v) for v in l]; r=[]
    for seed in (1,2,3):
        th,C=cons(seed); w,w2,wp,wp2,geo=ns['run'](L,60,th,C)
        r.append((ns['follows'](w[:13],ns['cyc_g']),all(o[0]==['IS2','S2Ip','IpI'][i%3] for i,o in enumerate(w2[:12])),ns['follows'](wp[:13],ns['cyc_gp_b']),all(o[0]==['S1Ip','IS1','IpI'][i%3] for i,o in enumerate(wp2[:12]))))
    print(l,'return exponents',mp.nstr(L[2]**2/(L[0]*L[1]),4),mp.nstr(L[0]**2/(L[1]*L[2]),4),r)
