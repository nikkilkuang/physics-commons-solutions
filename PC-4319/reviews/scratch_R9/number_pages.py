# Pages (PDF) on which numbered items of [McC], [LR1], [LR2] are stated.
import re
def pages(f):
    t=open('reviews/scratch_R9/'+f,encoding='utf-8').read()
    p=re.split(r'=== page (\d+)',t); return {int(p[i]):p[i+1] for i in range(1,len(p),2)}
items={'McC.txt':['Definition 2.1','Lemma 3.1','Lemma 3.2','Proposition 3.3','Lemma 3.4','Lemma 3.5','Proposition 3.7','Proposition 4.1','Theorem 4.2','Lemma 4.3','Lemma 4.4','Proposition 4.5','Proposition 4.6','Proposition 4.7','Theorem 5.1','Corollary 5.2','Lemma 5.3','Lemma 5.4','Lemma 5.5','Lemma 5.6','Lemma 5.7','Proposition 5.8','Lemma 5.9','Proposition 5.10','Proposition 5.11','Lemma 5.12','Proposition 5.13','Lemma 5.14','Proposition 5.15','Lemma 5.16','Remark 5.17','Remark 5.18','Proposition 5.20','Lemma A.1','Lemma A.2','Lemma A.3','Lemma A.4','Lemma A.5','Lemma A.6','Proposition A.7','Lemma A.8','Appendix B','Appendix C'],
 'LR1.txt':['Proposition 3.5','Proposition 3.6','Lemma 4.4','Proposition 4.5','Proposition 4.6','Proposition 4.7','Proposition 5.1','Theorem 5.6','Lemma 6.1','Theorem 6.2'],
 'LR2.txt':['Proposition 3.5','Proposition 4.2','Lemma 6.2','Proposition 6.3','Lemma 6.4','Proposition 6.5','Lemma 7.4','Lemma 7.5','Proposition 7.7','Lemma 7.9','Proposition 7.10','Corollary 8.5','Proposition 8.8']}
for f,L in items.items():
    P=pages(f)
    for it in L:
        r=re.compile(r'^\s*'+re.escape(it)+r'(\.|\s*\()',re.M)
        print(f[:-4],it,'stated on p.',[k for k,s in P.items() if r.search(s)])
eqs={'McC.txt':[3,8,10,11,12,13,14,22,24,26,27,28,31,32,33,36,37,38,39,40]}
for f,L in eqs.items():
    P=pages(f)
    for e in L:
        r=re.compile(r'^\s*\(%d\)\s|\s\(%d\)\s*$'%(e,e),re.M)
        print(f[:-4],f'({e})','p.',[k for k,s in P.items() if r.search(s)])
P=pages('LR1.txt')
for e in ['2.12','2.13','3.9','3.10','3.11','3.12','3.13','3.14','3.22','4.4','4.5','4.6b','4.22','4.27','4.35','4.36','5.27','5.28','5.29','6.5','6.10b','B.5a','B.5b','B.5c','B.7a','B.7b']:
    r=re.compile(r'\(%s[a-c]?\)\s*$'%re.escape(e),re.M); print('LR1',f'({e})','p.',[k for k,s in P.items() if r.search(s)])
P=pages('LR2.txt')
for e in ['1.23','4.3','4.6','6.1','6.2','6.17','6.18','7.22','7.23','7.30','7.45','7.46']:
    r=re.compile(r'\(%s\)\s*$'%re.escape(e),re.M); print('LR2',f'({e})','p.',[k for k,s in P.items() if r.search(s)])
