import sys,re,difflib
a=open(sys.argv[1],encoding='utf-8').read(); b=open(sys.argv[2],encoding='utf-8').read()
A=a.split('\n'); B=b.split('\n')
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    n+=1
    print(f'=== block {n} {tag} old lines {i1+1}-{i2} new lines {j1+1}-{j2}')
    old='\n'.join(A[i1:i2]); new='\n'.join(B[j1:j2])
    wa=re.findall(r'\s+|[^\s]+',old); wb=re.findall(r'\s+|[^\s]+',new)
    s2=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
    for t,k1,k2,m1,m2 in s2.get_opcodes():
        if t=='equal': continue
        print('   -',repr(''.join(wa[k1:k2]))[:1500]); print('   +',repr(''.join(wb[m1:m2]))[:6000])
print('blocks',n)
