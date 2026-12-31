# automatic comparison of my independent results with the author's output: table 2 (72 entries) and table 1 (54 exponents, 9 ratios)
import re
R='reviews/repro/scratch/runs/'; A='reviews/repro/solution/code/'
tot=same=0
for x in 'abc':
    a=[l.split(':',1)[1] for l in open(A+'hp_%s.log'%x) if ' side' in l]; o=[l.split(':',1)[1] for l in open(R+'own_pair_%s.log'%x) if re.match(r"(u\(I\)|s\(I'\))",l)]
    assert len(a)==len(o)==4
    for p,q in zip(a,o):
        for u,v in zip(p.split()[:6],q.split()[:6]):
            u=u.replace("s-0","s-e^-inf"); tot+=1; same+=u==v
            if u!=v: print('case',x,'author',u,'own',v)
print('table 2: entries compared',tot,'equal',same)
own={}
for l in open(R+'own_tprime.log'):
    m=re.match(r'd=(\S+) eps=(\S+)',l)
    if m: own[(float(m[1]),float(m[2]))]=re.findall(r"(?:M|S1|I|I'|S2|M'|ratio) (\d\.\d{4})",l)
n=e=0
for d in ('0.1','0.05','0.02'):
    for l in open(R+'tri_d%s_literal.log'%d):
        m=re.match(r'eps=(\S+)',l)
        if m:
            v=re.findall(r"(?:M|S1|I|I'|S2|M'|ratio) (\d\.\d{4})",l); w=own[(float(d),float(m[1]))]; assert len(v)==len(w)==7; n+=7; e+=sum(s==t for s,t in zip(v,w))
print('table 1: values compared',n,'equal',e)
