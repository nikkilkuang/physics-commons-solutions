"""Stage 3: classification.json / .csv from the orbit list, the violations (stage 1) and the linear representations (stage 2).
usage: python3 assemble.py violations.json linear_reps.json outdir"""
import json,os,sys,csv
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
H=os.path.dirname(os.path.abspath(__file__)); bits=lambda m:[i+1 for i in range(5) if m>>i&1]
orb=json.load(open(os.path.join(H,'../enum/orbits.json'))); R=json.load(open(sys.argv[1])); lin=json.load(open(sys.argv[2])); out=[]
def cert(n,x): return {'type':'inequality','name':n,'substitution':[bits(s) for s in x['S']],'value':x['value']}
for o in orb:
    k=str(o['id']); e={'id':o['id'],'bbs':o['bbs'],'size':o['size'],'h':o['h']}; hit=[n for n in ('ZY','E1','E2','J','F','C') if n in R[k] and R[k][n]['min']<0]
    if k in lin:
        assert not hit,('linear orbit violates an inequality',k); e['status']='entropic'; e['certificate']={'type':'linear',**{x:lin[k][x] for x in ('p','scale','dim','V')}}
    elif hit:
        e['status']='not almost entropic'; e['certificate']=cert(hit[0],R[k][hit[0]])
        more=[n for n in ('J','F','C') if n in hit[1:]]                                  # a second certificate, where there is one (for ZY it is J with E=B)
        if hit[0]!='ZY' and more: e['second_certificate']=cert(more[-1] if hit[0] in 'JF' else more[0],R[k][more[-1] if hit[0] in 'JF' else more[0]])
    else: e['status']='undecided'; e['certificate']=None
    out.append(e)
json.dump(out,open(os.path.join(sys.argv[3],'classification.json'),'w'))
s=lambda c:'%s; %s; value %d'%(c['name'],' '.join('%s=%s'%(v,''.join(map(str,x))) for v,x in zip('ABCDE',c['substitution'])),c['value'])
with open(os.path.join(sys.argv[3],'classification.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['orbit','bbs_number','orbit_size','status','certificate','second certificate','h (nonempty subsets of 12345 by size, then lexicographic)'])
    for e in out:
        c=e['certificate']; w.writerow([e['id'],e['bbs'] if e['bbs'] is not None else 'modular' if max(e['h'])==1 and sum(e['h'][:5])==1 else '',e['size'],e['status'],'' if c is None else 'linear over GF(%d), dimension %d'%(c['p'],c['dim']) if c['type']=='linear' else s(c),s(e['second_certificate']) if 'second_certificate' in e else '',' '.join(map(str,e['h']))])
print({s:(sum(e['status']==s for e in out),sum(e['size'] for e in out if e['status']==s)) for s in ('entropic','not almost entropic','undecided')})
