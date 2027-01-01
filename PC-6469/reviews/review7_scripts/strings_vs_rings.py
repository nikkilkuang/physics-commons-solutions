import json,sys,os,numpy as np; sys.path.insert(0,'scratch/r7/run/solution/code')
import limit_table as lt
D='scratch/review7/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; z=lambda r:r['xi2']*min(1,r['S']**(2/3)); E=lambda r:r['delta']+r['J1']+r['J2']
A=[dict(r,tag=t) for t,q in R.items() for r in q if z(r)<.01]
for o in (0.,.5,1.,1.1,1.15,1.2,1.25,1.3,1.5):
    L=lt.line(o); k=np.array([r['kap'] for r in L]); q=np.array([lt.ratio(r['kap'],o,r['fI'],r['Se'],r['J2e'])[0] for r in L]); qd=np.array([lt.ratio(r['kap'],o,r['f'],r['Se'],r['J2e'])[0] for r in L]); i=np.argsort(k); k,q,qd=k[i],q[i],qd[i]
    B=[(r['ratio']-np.interp(r['kap'],k,q),r['kap'],r['O1'],r['ratio'],float(np.interp(r['kap'],k,q)),float(np.interp(r['kap'],k,qd)),r['tag']) for r in A if abs(r['O2']-o)<1e-6 and k[0]<=r['kap']<=k[-1]]
    if not B: print(o,'no rings'); continue
    a=max(B); b=min(B); print('O2=%.2f: ring - string: largest %+.4f at kap=%.3f O1=%.3f (%.4f vs %.4f [direct %.4f]) %s; smallest %+.4f at kap=%.3f O1=%.3f'%(o,*a[:6],a[6],*b[:3]))
# examples of 6.4
def ring(o1,o2,k):
    L=sorted([r for r in A if abs(r['O1']-o1)<2e-4 and abs(r['O2']-o2)<1e-4],key=lambda r:r['kap']); return float(np.interp(k,[r['kap'] for r in L],[r['ratio'] for r in L])),L[0]['kap']
def string(o,k,d=False):
    L=lt.line(o); L=sorted(L,key=lambda r:r['kap']); return float(np.interp(k,[r['kap'] for r in L],[lt.ratio(r['kap'],o,r['f' if d else 'fI'],r['Se'],r['J2e'])[0] for r in L]))
for o1,o2,k in ((1.1,0,.919),(1.03,1.1,.380),(1.03,1.15,.314),(1.05,1.25,.163),(1.05,1.25,.26),(1.03,1.25,.26),(1.02,0,1.04),(1.02,0,1.26),(1.02,0,1.60)): print((o1,o2,k),'ring %.4f'%ring(o1,o2,k)[0],'string %.4f direct %.4f'%(string(o2,k),string(o2,k,True)))
print('string at .204, 1.2: %.4f direct %.4f'%(string(1.2,.204),string(1.2,.204,True)))
for k in (1.04,1.26,1.60): m=lt.membranes(k,0.); print(k,'membrane',[2*x[0]/(1+x[0]**2) for x in m])
# linear continuation of lines to kappa=0
W=[dict(r,tag=t) for t,q in R.items() for r in q]
G={}
for r in W: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
print('linear continuation to kappa=0:')
for g,L in sorted(G.items()):
    if g[1]<=1.0: continue
    for lab,cut in (('z<.01',.01),('z<.1',.1)):
        M=sorted([r for r in L if z(r)<cut],key=lambda r:r['kap']); N=[]
        for r in M:
            if not N or r['kap']>N[-1]['kap']*1.005: N.append(r)
        if len(N)<4: continue
        s=(N[1]['ratio']-N[0]['ratio'])/(N[1]['kap']-N[0]['kap']); s3=np.polyfit([r['kap'] for r in N[:3]],[r['ratio'] for r in N[:3]],1); s5=np.polyfit([r['kap'] for r in N[:5]],[r['ratio'] for r in N[:5]],1)
        if s<0: print(g,lab,'coldest %.4f (%.3f)'%(N[0]['ratio'],N[0]['kap']),'2-pt -> %.4f, 3-pt -> %.4f, 5-pt -> %.4f'%(N[0]['ratio']-s*N[0]['kap'],s3[1],s5[1]))
print('line (1.03,1.25):'); [print('  %.4f  %.5f  z=%.1e kerr=%.1e %s E=%.1f S=%.2f J1=%.1f J2=%.2f'%(r['kap'],r['ratio'],z(r),r['kerr'],r['tag'],E(r),r['S'],r['J1'],r['J2'])) for r in sorted(G[(1.03,1.25)],key=lambda r:r['kap'])]
