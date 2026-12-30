"""Compare the prose of solution.html with solution.md: remove formulas on both sides, then compare word sequences."""
import re, html, difflib, sys
md=open('solution/solution.md',encoding='utf-8').read()
h=open('solution/solution.html',encoding='utf-8').read()
print('html bytes',len(h.encode()),'math elements',len(re.findall(r'<math\b',h)))
b=re.search(r'(?is)<body.*?>(.*)</body>',h); body=b.group(1) if b else h
body=re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',body)
ann=re.findall(r'(?is)<annotation[^>]*>(.*?)</annotation>',body)
print('annotations',len(ann))
body2=re.sub(r'(?is)<math\b.*?</math>',' MATH ',body)
txt=html.unescape(re.sub(r'(?s)<[^>]+>',' ',body2))
m=re.sub(r'(?s)\$\$.*?\$\$',' MATH ',md)
m=re.sub(r'(?s)\$[^$]+?\$',' MATH ',m)
def words(s):
    s=re.sub(r'[*`#|>_\\]',' ',s)
    s=re.sub(r'(?m)^\s*[-:| ]{3,}\s*$',' ',s)
    return re.findall(r"[A-Za-zÀ-ž0-9][A-Za-zÀ-ž0-9'’.\-]*",s)
a,bw=words(m),words(txt)
print('words md',len(a),'html',len(bw))
sm=difflib.SequenceMatcher(None,a,bw,autojunk=False)
n=0
for op in sm.get_opcodes():
    if op[0]!='equal':
        n+=1
        if n<=40: print(op[0],a[op[1]:op[2]][:14],'->',bw[op[3]:op[4]][:14])
print('differences',n,'ratio',sm.ratio())
# formulas
mdm=[x for x in re.findall(r'(?s)\$\$(.*?)\$\$|\$([^$]+?)\$',md)]
mdm=[ (x[0] or x[1]).strip() for x in mdm]
norm=lambda s: re.sub(r'\s+','',re.sub(r'\\tag\{[^}]*\}','',html.unescape(s)))
A=[norm(x) for x in mdm]; B=[norm(x) for x in ann]
print('formulas md',len(A),'annotations html',len(B))
if B:
    s2=difflib.SequenceMatcher(None,A,B,autojunk=False); k=0
    for op in s2.get_opcodes():
        if op[0]!='equal':
            k+=1
            if k<=20: print(op[0],[t[:80] for t in A[op[1]:op[2]][:3]],'->',[t[:80] for t in B[op[3]:op[4]][:3]])
    print('formula differences',k)
