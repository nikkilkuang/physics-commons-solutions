"""Counts of stored solutions and of different parameter values, per family; also how E, ratio extremes compare with the text."""
import json
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json')); S=json.load(open(D+'rows_saturns.json'))
def flat(x): x=x['rows'] if 'rows' in x else x; return [r for t in x for r in x[t]]
A=flat(R); B=flat(S)
key=lambda r:(round(r['kap'],4),round(r['O1'],4),round(r['O2'],3))
one=[r for r in A if r['O2']<1e-9]; two=[r for r in A if r['O2']>1e-9]; s1=[r for r in B if r['O2']<1e-9]; s2=[r for r in B if r['O2']>1e-9]
for n,x in (('rings one spin',one),('rings two spins',two),('Saturns O2=0',s1),('Saturns O2>0',s2)):
    print('%-16s stored rows %d, different (kappa,O1,O2) %d, max S/S* %.4f, keys %s'%(n,len(x),len({key(r) for r in x}),max(r['ratio'] for r in x),sorted(x[0])[:12]))
print('sum rows',len(A)+len(B),' sum different',sum(len({key(r) for r in x}) for x in (one,two,s1,s2)))
