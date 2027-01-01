import sys,re
from collections import Counter
from flint import fmpz_mat
def gt(f):
    s=open(f).read().strip().replace('{','[').replace('}',']'); M=eval(s,{'__builtins__':{}})
    if not M: return '0'
    m=fmpz_mat(M); r,c=m.nrows(),m.ncols(); d=m.snf(); D=[abs(int(d[i,i])) if i<r else 0 for i in range(c)]
    if 0 in D: return 'INFINITE'
    pp=Counter()
    for x in D:
        p=2
        while x>1:
            e=1
            while x%p==0: x//=p; e*=p
            if e>1: pp[e]+=1
            p+=1
    return ' x '.join(f'Z_{k}^{v}' for k,v in sorted(pp.items())) or '0'
for t in sys.argv[1:]: print(f'  {t}:  C = {gt(t+"_C.txt")}   W1 = {gt(t+"_W.txt")}')
