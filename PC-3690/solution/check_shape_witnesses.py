"""Independent exact checks of higher-dimensional splitting and KZ exponents."""
import json
from collections import Counter
from itertools import combinations, product

from flint import arb
import sympy as sp

from lines import DATA


def split_witnesses():
    forms = {r['id']:r for r in json.loads((DATA/'strata_catalogue.json').read_text())}
    saved = json.loads((DATA/'split_classes.json').read_text())
    counts=Counter()
    for key, record in saved.items():
        row=forms[key]
        p=sp.Matrix(record['projector'])
        assert p*p==p and all(t.is_Integer for t in p) and p.rank()==record['rank'] in (1,2)
        assert all(p.T*sp.Matrix(f)==sp.Matrix(f)*p for f in row['forms'])
        counts[row['dim']]+=1
    return dict(sorted(counts.items()))


def slopes():
    variables=sp.symbols('x:4')
    v=[sum(variables[:j],sp.Integer(0)) for j in range(5)]
    out=[]
    for k in range(1,5):
        l=5-k
        a=sum(v[:k])/k
        b=sum(v[k:])/l
        upper=[]
        for p in range(1,5):
            for j in range(max(0,p-l),min(k,p)+1):
                h=p-j
                for s2 in ([6,5] if p in (1,3) else [6]):
                    t=(5*j-k*p)*sp.Rational(s2,2)+sp.Rational(5*(k-j)*h,2)
                    e=sp.Rational(2,5)*t
                    if (s2==6 and j==min(k,p)) or (s2==5 and e==0):
                        continue
                    def coeffs(left,right):
                        y=(b-a)*e-(s2-h)*sum((v[i]-a for i in left),sp.Integer(0))
                        y-=(s2-k+j)*sum((v[i]-b for i in right),sp.Integer(0))
                        return [sp.diff(y,x) for x in variables]
                    if s2==5:
                        assert all(c>=0 for c in coeffs(range(j),range(k,k+h)))
                        assert all(sp.diff((b-a)*e,x)>=0 for x in variables)
                    else:
                        for u,w in product(combinations(range(k),j),combinations(range(k,5),h)):
                            upper.append(sum(max(0,c) for c in coeffs(u,w)))
        out.append(str(max(upper)))
    assert arb(3).sqrt()/2 > (-arb(5)/32).exp()
    return out


if __name__=='__main__':
    s, m=split_witnesses(),slopes()
    assert list(s.values())==[1,12,23,24,21,9,6,3,1,1]
    assert m==['47/5','13','13','47/5']
    print('integral splittings',sum(s.values()),s)
    print('maximal slopes',m)
