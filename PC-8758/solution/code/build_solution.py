#!/usr/bin/env python3
"""solution/template.md -> solution/solution.md, solution/README_template.md -> README.md, solution/status_template.json -> status.json. placeholders: @@T:name@@ table lines ('|') of solution/tables/name.txt, @@C:name@@ whole output as code block, @@N:d5.protocol.alpha:4@@ number from headline_d5.json with 4 decimals (4+: with sign), @@F:file@@ another file of solution/,
 @@X:name:regex@@ first group of the regular expression in tables/name.txt (error if it is not found), @@Y:name:regex@@ the same with 0.2541(0.0005) written as 0.2541(5), @@L:name:regex@@ the table head and the lines that match, @@K:name:n@@ first n columns of a table"""
import re,json,os,subprocess
S='./solution/'; H={}; NDIG={}; PH=r'@@([TCNFRXYLK]):([^@]+)@@'
def num(k,nd,sg=''):
    a=k.split('.'); d=a[0]
    if d not in H: H[d]=json.load(open(S+f'tables/headline_{d}.json'))
    q='.'.join(a[1:]); v=H[d]
    if q in v: v=v[q]
    else: k1,_,k2=q.rpartition('.'); v=v[k1][k2]
    return (f'{v:{sg}.{nd}f}' if nd is not None else str(v))
def rd(n): return open(S+f'tables/{n}.txt').read()
def f(m):
    k,a=m.group(1),m.group(2)
    if k=='T': return '\n'.join(l for l in rd(a).split('\n') if l.startswith('|'))
    if k=='K': n,_,c=a.partition(':'); return '\n'.join('|'.join(l.split('|')[:int(c)+1])+'|' for l in rd(n).split('\n') if l.startswith('|'))
    if k=='C': return '```\n'+rd(a).rstrip()+'\n```'
    if k=='R':
        d,_,q=a.partition('.'); v=lambda x: num(f'{d}.{q}.{x}',None); g=lambda x: float(v(x)); nd=int(NDIG.get(d,4)); return f"{g('alpha'):.{nd}f} +- {g('err'):.{nd}f} | {g('dev'):+.1f} | {g('upper95'):.3f} | {g('pub_dev'):.1f} errors"
    if k in 'XY':
        n,_,q=a.partition(':'); r=re.search(q,rd(n),re.M)
        if not r: raise SystemExit(f'pattern not found: {n}: {q}')
        return r.group(1) if k=='X' else re.sub(r'(\d+\.(\d+))\(0\.(\d+)\)',lambda q: f"{q.group(1)}({int(q.group(3)[:len(q.group(2))].ljust(len(q.group(2)),'0'))})",r.group(1))
    if k=='L':
        n,_,q=a.partition(':'); l=[x for x in rd(n).split('\n') if x.startswith('|')]; b=[x for x in l[2:] if re.search(q,x)]
        if not b: raise SystemExit(f'no table line: {n}: {q}')
        return '\n'.join(l[:2]+b)
    if k=='F': return re.sub(PH,f,open(S+a).read().rstrip())
    n,_,nd=a.partition(':'); return num(n,int(nd.rstrip('+')) if nd else None,'+' if nd.endswith('+') else '')
def sizes(t): # @@LMIN4@@, @@LMAX4@@, @@NOTE5@@ from the headline files
    for d in (4,5,6):
        q=S+f'tables/headline_d{d}.json'
        if not os.path.exists(q): continue
        l=json.load(open(q))['L']; a=[x for v in l.values() for x in v]; t=t.replace(f'@@LMIN{d}@@',str(min(a))).replace(f'@@LMAX{d}@@',str(max(a))); lo=min(l,key=lambda m:max(l[m])); t=t.replace(f'@@NOTE{d}@@','' if max(l[lo])==max(a) else f' (m = {lo} up to L = {max(l[lo])})')
    return t
def text(name): return open(S+name).read().rstrip() if os.path.exists(S+name) else ''
if __name__=='__main__':
    t=open(S+'template.md').read().replace('@@F:s10_val.md@@','@@F:s10_val.md@@\n\n@@F:s10c.md@@'); now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip(); t=re.sub(PH,f,t).replace('@@NOW@@',now)
    for key,name in (('STATEMENT','statement.md'),('C5ISO','tables/d5_isoamp.txt'),('EVAP2','s9b_d2.md'),('STRONG','s9c_strong.md'),('D4PUB','s11a_text.md'),('SKEW','s9f_skew.md'),('MODELS64','t_models64.md'),('BLOCKTEXT5','t_block5.md'),('DIMTEXT','s9g_text.md')): t=t.replace(f'@@{key}@@',re.sub(PH,f,text(name)))
    t=sizes(t); left=re.findall(r'@@[^@]*@@',t); MAIN=os.path.exists(S+'main/template.md'); open(S+('appendix.md' if MAIN else 'solution.md'),'w').write(t); print('appendix' if MAIN else 'solution',len(t),'characters; open placeholders:',left)
    if MAIN: # short main text; the detailed sections keep their numbers in appendix.md
        u=open(S+'main/template.md').read(); u=re.sub(r'@@F:main/([^@]+)@@',lambda m: open(S+'main/'+m.group(1)).read().rstrip() if os.path.exists(S+'main/'+m.group(1)) else f'(section {m.group(1)} not written yet)',u); u=re.sub(PH,f,u).replace('@@STATEMENT@@',re.sub(PH,f,text('statement.md'))).replace('@@NOW@@',now); u=sizes(u); open(S+'solution.md','w').write(u); print('solution',len(u),'characters; open placeholders:',re.findall(r'@@[^@]*@@',u))
    iso=subprocess.run(['date','-u','+%Y-%m-%dT%H:%M:%SZ'],capture_output=True,text=True).stdout.strip()
    for a,b in (('README_template.md','./README.md'),('status_template.json','./status.json')):
        if os.path.exists(S+a):
            u=sizes(re.sub(PH,f,open(S+a).read())).replace('@@NOW@@',now).replace('@@ISO@@',iso); bad=re.findall(r'@@[^@]*@@',u)
            if a.endswith('json'): json.loads(u)
            if bad: raise SystemExit(f'open placeholders in {a}: {bad}')
            open(b+'.tmp','w').write(u); os.replace(b+'.tmp',b); print('written',b)
