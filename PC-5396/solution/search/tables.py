"""Markdown tables used in ../solution.md, generated from ../data/classification.json."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); cls=json.load(open(os.path.join(H,'../data/classification.json')))
f=lambda c:'%s(%s)'%(c['name'],', '.join(''.join(map(str,s)) for s in c['substitution']))
g=lambda h:' / '.join((',' if max(h)>9 else '').join(map(str,h[a:b])) for a,b in ((0,5),(5,15),(15,25),(25,30),(30,31)))
S=[e for e in cls if e['status']!='entropic' and e['certificate']['name']!='ZY']; S.sort(key=lambda e:e['bbs'])
print('| type | orbit | rays | h: singles / pairs / triples / quadruples / N | certificate | value | second certificate | value |\n|---|---|---|---|---|---|---|---|')
for e in S:
    c=e['certificate']; d=e.get('second_certificate'); print('| %d | %d | %d | `%s` | %s | %d | %s | %s |'%(e['bbs'],e['id'],e['size'],g(e['h']),f(c),c['value'],f(d) if d else '',d['value'] if d else ''))
print()
for p in (2,3,5):
    L=[e for e in cls if e['status']=='entropic' and e['certificate']['p']==p]
    print('GF(%d): %d orbits, %d rays. Types: %s'%(p,len(L),sum(e['size'] for e in L),', '.join('modular' if e['bbs'] is None else str(e['bbs']) for e in sorted(L,key=lambda e:e['bbs'] or 0))),'\n')
Z=[e for e in cls if e['status']!='entropic' and e['certificate']['name']=='ZY']; from collections import Counter
print('ZY: values',sorted(Counter(e['certificate']['value'] for e in Z).items()),' only single variables substituted:',sum(all(len(s)==1 for s in e['certificate']['substitution']) for e in Z))
print('max dim',max(e['certificate']['dim'] for e in cls if e['status']=='entropic'),'max entry',max(max(e['h']) for e in cls))
