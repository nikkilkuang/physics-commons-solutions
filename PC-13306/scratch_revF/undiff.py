import sys,re,difflib
def norm(p):
    s=open(p,encoding='utf-8').read()
    s=s.replace('\\_','_').replace('\\*','*')
    return s
a=norm('drafts/solution_v3_reviewed_by_E.md').split('\n')
b=norm('solution/solution.md').split('\n')
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    print('=====',tag,'old lines',i1+1,i2,'new lines',j1+1,j2)
    A=a[i1:i2];B=b[j1:j2]
    # word diff
    wa=re.findall(r'\S+|\n','\n'.join(A)); wb=re.findall(r'\S+|\n','\n'.join(B))
    s2=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
    for t,k1,k2,l1,l2 in s2.get_opcodes():
        if t=='equal':
            seg=wa[k1:k2]
            if len(seg)>16: print('   ...',' '.join(seg[:6]),' [..] ',' '.join(seg[-6:]))
            else: print('   ...',' '.join(seg))
        else:
            if k2>k1: print('   - ',' '.join(wa[k1:k2]))
            if l2>l1: print('   + ',' '.join(wb[l1:l2]))
