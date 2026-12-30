import sys, re, difflib
a=open(sys.argv[1],encoding='utf-8').read().split('\n')
b=open(sys.argv[2],encoding='utf-8').read().split('\n')
# line-level alignment then word-level inside changed blocks
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
n=0
tok=lambda s: re.findall(r'\s+|[^\s]+',s)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal': continue
    A=tok('\n'.join(a[i1:i2])); B=tok('\n'.join(b[j1:j2]))
    s2=difflib.SequenceMatcher(None,A,B,autojunk=False)
    # merge
    ops=[o for o in s2.get_opcodes()]
    # print merged groups separated by >=6 equal tokens
    groups=[];cur=None
    for o,x1,x2,y1,y2 in ops:
        if o=='equal':
            if x2-x1>=8:
                if cur: groups.append(cur);cur=None
            else:
                if cur: cur[1]=x2;cur[3]=y2
        else:
            if cur is None: cur=[x1,x2,y1,y2]
            else: cur[1]=x2;cur[3]=y2
    if cur: groups.append(cur)
    print(f"==== block old lines {i1+1}-{i2} -> new lines {j1+1}-{j2} ({op}), {len(groups)} groups")
    for x1,x2,y1,y2 in groups:
        n+=1
        # line numbers
        lo=i1+1+''.join(A[:x1]).count('\n'); ln=j1+1+''.join(B[:y1]).count('\n')
        ctx1=''.join(A[max(0,x1-12):x1]); ctx2=''.join(A[x2:x2+12])
        print(f"--- D{n}  old L{lo}  new L{ln}")
        print("   ctx: ..."+ctx1[-100:].replace('\n','\\n'))
        print("   OLD: "+''.join(A[x1:x2]))
        print("   NEW: "+''.join(B[y1:y2]))
        print("   ctx: "+ctx2[:100].replace('\n','\\n')+"...")
print("total",n)
