# verify that every added snippet of the diff occurs in v5, and reconstruct the new text of every excerpt
import re,sys
d=open('reviews/v5/diff_v4_v5.txt',encoding='utf8').read()
s=open('reviews/v5/solution_v5.md',encoding='utf8').read()
norm=lambda t: re.sub(r'\s+',' ',t).strip()
S=norm(s)
paras=[p for p in d.split('\n\n') if p.strip()]
print(len(paras),'paragraphs in diff')
for i,p in enumerate(paras):
    adds=re.findall(r'\{\+(.*?)\+\}',p,flags=re.S)
    dels=re.findall(r'\[-(.*?)-\]',p,flags=re.S)
    new=re.sub(r'\[-(.*?)-\]','',p,flags=re.S)
    new=re.sub(r'\{\+(.*?)\+\}',r'\1',new,flags=re.S)
    new=norm(new); new=new.strip('…').strip()
    ok=[norm(a) in S for a in adds]
    print(i,'adds',len(adds),'dels',len(dels),'all adds found:',all(ok), 'excerpt found as whole:', new in S)
    if not all(ok):
        for a,o in zip(adds,ok):
            if not o: print('   NOT FOUND:',norm(a)[:120])
