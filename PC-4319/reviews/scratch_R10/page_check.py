"""R10: page numbers used in the report. python3 -I page_check.py"""
import re
B='tmp_pip/pdf_v14/'; R='reviews/scratch_R9/'
def pages(f):
    p=0; out={}
    for l in open(f,encoding='utf-8',errors='replace'):
        m=re.match(r'^=== page (\d+)',l)
        if m: p=int(m.group(1)); out[p]=''; continue
        out[p]=out.get(p,'')+l
    return out
def n(s): return re.sub(r'[^A-Za-z0-9]+','',s).lower()
T=[(B+'1906.00860v2.txt',[('Theorem 8.1. Let',58),('in particular entails the smoothness of h across',9),('Proposition 9.1. The spectral family',70),('Proposition 1.3. (See',10),('(6.7)',42),('(7.33)',52),('(9.3b)',70)]),
 (B+'hep-th_0403239v2.txt',[('Theorem 1. For any spherically',2),('Proposition 1. For the Schwarzschild-Tangherlini',15)]),
 (B+'2601.17206v1.txt',[('Theorem 1.1',2)]),
 (B+'2612.45148v1.txt',[('Proposition 5.1. Let 1',21),('This explains our choice of a',5)]),
 (B+'2612.45232v1.txt',[('We will use a particular Kerr metric',3),('Proposition 2.3. The space',12)]),
 (B+'2612.46732v1.txt',[('Proposition 5.1. On either',28)]),
 (B+'2010.00593.txt',[('(4.71)',37),('Specializing to the case of D = 4',39)]),
 (B+'2611.32478v1.txt',[('the uniqueness of the unstable horizon and the topology',8)]),
 (B+'2303.07361v2.txt',[('Finally, we comment on [48]',4),('valuable discus',5)]),
 (B+'1711.07024v3.txt',[('Theorem 1.4',9)]),
 (B+'1503.03803v1.txt',[('Theorem C',5)]),
 (B+'MY2015.txt',[('Theorem 2.3. Suppose',6),('Lemma 2.2. In 3-dimension',5),('We thank an anonymous referee',7),('V and g are assumed to be regular',2)]),
 (R+'McC.txt',[('however it is now understood',2),('these results contradict the uniqueness',3),('Lemma 5.9. Let',21),('should give further solutions',28)]),
 (R+'LR1.txt',[('Lemma 4.4 (Invertibility on de Sitter',33)])]
for f,qs in T:
    P=pages(f)
    for q,p in qs:
        if q.startswith('('): hit=[k for k,t in P.items() if q in t]
        else: hit=[k for k,t in P.items() if n(q) in n(t)]
        print('OK ' if p in hit else 'BAD',f.split('/')[-1],q,'expected',p,'found',hit[:12])
print('(MY: pdf page k is printed page 376+k)')
