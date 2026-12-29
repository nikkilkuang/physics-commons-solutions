import re
T=open('/workspace/prior/package/proof.md',encoding='utf-8').read().split('\n')
pat=re.compile(r'Theorem 4\.1|Section 5\b|\b5\.[1-5]\b|§5|Schauder|Leray|fixed point|fixed-point|H.lder|De Giorgi|Meyers|C\^\{?[12],|Proposition 5\.1|S\\le C_\*|\(S1\)')
for i in range(1249,1734):
    for m in pat.finditer(T[i-1]): print('l.%d [%s] ...%s...'%(i,m.group(0),T[i-1][max(0,m.start()-90):m.end()+110].replace('\n',' ')))
