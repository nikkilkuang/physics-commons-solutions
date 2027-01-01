"""finer-grid repeats Q*: all of them, also those that fail the cut; S/S* with Phi from my net"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from own import *
OUT=sys.argv[2]; A=[dict(r,t=t) for f in ('rings_own.json','sats_own.json') for t,L in json.load(open(OUT+'/'+f)).items() for r in L]
for t in [t for t in tags if re.match(r'Q[mcS]',t)]:
    for q in load(t):
        c=[r for r in A if abs(r['kap']/q['kap']-1)<1e-5 and abs(r['O1']-q['O1'])<1e-6 and abs(r['O2']-q['O2'])<1e-6 and ('Sc' in r)==('Sc' in q)]
        fail=q['kerr']>1e-3 or max(q['axes'])>5e-3 or z(q)>.01
        for r in c:
            d=r['Phi']+q['kap']*q['S']/(2*pi)+(q['O1']-1)*q['J1']+(q['O2']-1)*q['J2']; ra=q['S']/sstar(d,q['J1'],q['J2'])[0]
            if fail or abs(ra-r['ratio'])>6e-4: print('%s%s in %s (%.4f,%.4f,%.2f) n %s->%s kerr %.1e->%.1e z %.0e->%.0e axes %.0e dS %+.1e dJ1 %+.1e dJ2 %+.1e ratio %.4f->%.4f'%('FAILS CUT ' if fail else '',t,r['t'],q['kap'],q['O1'],q['O2'],r['n'],q['n'],r['kerr'],q['kerr'],r['z'],z(q),max(q['axes']),q['S']/r['S']-1,q['J1']/r['J1']-1,(q['J2']/r['J2']-1) if q['O2'] else 0,r['ratio'],ra))
        if not c: print(t,'no partner',q['kap'],q['O1'],q['O2'],'fails' if fail else '',q['kerr'])
