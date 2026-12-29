import re,sys,collections
def scan(path,lo=1,hi=10**9):
    L=open(path,encoding='utf-8').read().split('\n')
    d=collections.OrderedDict()
    for i,l in enumerate(L,1):
        if i<lo or i>hi: continue
        for m in re.finditer(r'\\mathsf\s*(?:\{([^{}]*)\}|(\\?[A-Za-z]+))',l):
            tok=m.group(1) if m.group(1) is not None else m.group(2)
            if m.group(1) is None and not tok.startswith('\\'):
                tok=tok[0]
            d.setdefault(tok,[]).append(i)
    return d,L
c,LC=scan('carryover.md')
p,LP=scan('/workspace/prior/package/proof.md',490)
pa,_=scan('/workspace/prior/package/proof.md',1,489)
def runs(v):
    cc=collections.Counter(v)
    return ' '.join(f'{k}'+(f'x{n}' if n>1 else '') for k,n in cc.items())
print('letters in carryover.md: lines (count)')
for k in sorted(c):
    print(f'  {k:8s} carry: {runs(c[k])}')
    print(f'           [A] (l.>=490): {runs(p.get(k,[]))[:300]}')
    if k in pa: print(f'           App A/Part I (l.<490): {runs(pa[k])[:200]}')
