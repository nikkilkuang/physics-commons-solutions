import re
d=open('reviews/v4/diff_v3_v4.txt',encoding='utf8').read(); s=open('reviews/v4/solution_v4.md',encoding='utf8').read()
norm=lambda t:re.sub(r'\s+',' ',t).strip()
S=norm(s)
body=d.split('\n',2)[2]
plus=re.findall(r'\{\+(.*?)\+\}',body,flags=re.S); minus=re.findall(r'\[-(.*?)-\]',body,flags=re.S)
print('inserted chunks',len(plus),' removed chunks',len(minus))
for p in plus:
    q=norm(p)
    if q not in S: print('NOT FOUND in v4:',q[:160])
print('--- removed chunks (>12 chars) still present in v4:')
for m in minus:
    q=norm(m)
    if len(q)>12 and q in S: print('  ',q[:140])
# new version of each diff paragraph reconstructed: must be a substring of v4 (up to ellipses)
bad=0
for para in body.split('\n\n'):
    t=re.sub(r'\[-(.*?)-\]','',para,flags=re.S); t=re.sub(r'\{\+(.*?)\+\}',r'\1',t,flags=re.S)
    t=norm(t).strip('…').strip()
    for piece in [z.strip() for z in t.split('…')]:
        if len(piece)<15: continue
        a=re.sub(r'\s','',piece); b=re.sub(r'\s','',s)
        if a not in b:
            bad+=1; print('paragraph not literally in v4:',piece[:110],'...')
print('paragraph mismatches:',bad)
