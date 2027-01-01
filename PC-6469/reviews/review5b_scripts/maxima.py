"""Are the 'interior' maxima of S/S* along the lines real?  drop from the maximum to the coldest solution against the accuracy there."""
import json,numpy as np,collections
D='scratch/review5/solution/data/'
for n in ('rings','saturns'):
    R=json.load(open(D+'rows_%s.json'%n))['rows']; A=[dict(r,tag=t) for t in R for r in R[t]]; G=collections.defaultdict(list)
    for r in A: G[(round(r['O1'],3),round(r['O2'],2))].append(r)
    print('\n'+n+': lines with >=6 solutions whose maximum is not the coldest solution:  (O1,O2) kappa_max ratio | coldest kappa ratio | drop %% | z and kappa error at the maximum / coldest')
    for k in sorted(G):
        L=sorted(G[k],key=lambda r:r['kap']); 
        if len(L)<6 or L[-1]['kap']/L[0]['kap']<1.3: continue
        i=max(range(len(L)),key=lambda j:L[j]['ratio']); z=lambda r:r['xi2']*min(1,r['S']**(2/3)); d=100*(1-L[0]['ratio']/L[i]['ratio'])
        if i==0: print('   (%.3f,%.2f) still rising at the coldest: kappa %.4f ratio %.4f z %.1e'%(k+(L[0]['kap'],L[0]['ratio'],z(L[0])))); continue
        print('   (%.3f,%.2f) %.4f %.4f | %.4f %.4f | drop %.2f %% | z %.1e kerr %.1e / z %.1e kerr %.1e %s'%(k+(L[i]['kap'],L[i]['ratio'],L[0]['kap'],L[0]['ratio'],d,z(L[i]),L[i]['kerr'],z(L[0]),L[0]['kerr'],'<-- drop below 1 %' if d<1 else '')))
