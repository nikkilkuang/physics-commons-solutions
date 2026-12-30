import re,sys
A=open('reviews/solution_v2_reviewed.md',encoding='utf-8').read()
B=open('solution/solution.md',encoding='utf-8').read()
def stm(T):
    L=T.split('\n'); out={}
    i=0
    while i<len(L):
        m=re.match(r'\*\*(Theorem|Lemma|Proposition|Corollary) ([0-9.]+)',L[i]) or re.match(r'\*\*\((\d+\.\d+)\)\*\*',L[i])
        if m:
            key=' '.join(m.groups())
            j=i; buf=[]
            while j<len(L) and not re.match(r'\*(Proof|Step|\*Overview)',L[j]) and not L[j].startswith('*Proof') and not (j>i and L[j].startswith('**')) and not L[j].startswith('#'):
                buf.append(L[j]); j+=1
            out[key]='\n'.join(buf).strip(); i=j if j>i else i+1
        else: i+=1
    return out
a,b=stm(A),stm(B)
print(len(a),len(b)); print(sorted(a)==sorted(b))
for k in a:
    print(('SAME ' if a[k]==b.get(k) else 'DIFF ')+k, len(a[k]))
# all numbered equations
ta=re.findall(r'\\tag\{([^}]*)\}',A); tb=re.findall(r'\\tag\{([^}]*)\}',B); print('tags equal',ta==tb,len(ta))
# display equations comparison
da=re.findall(r'\$\$(.*?)\$\$',A,re.S); db=re.findall(r'\$\$(.*?)\$\$',B,re.S)
print('display eqs',len(da),len(db))
for x,y in zip(da,db):
    if x!=y: print('DISPLAY DIFF\n  ',x,'\n  ',y)
