import json,glob,re,os
base='solution/code/fem/out/'
R={}
for f in glob.glob(base+'square_*_h1.0.txt'):
    t=open(f).read(); r=[l for l in t.split('\n') if 'RESULT ' in l]
    if not r: print('NO RESULT',f); continue
    d=json.loads(r[0].split('RESULT ')[1]); R[(d['order'],d['m'],d['s'])]=d
print(len(R),'result files; keys example',list(R)[0], list(R[list(R)[0]].keys()))
sol=open('solution/solution.md',encoding='utf-8').read()
rows=re.findall(r'^\| \$(10\^\{-\d\}|s-s\^\{-2\})\$ \|(.*)\|$',sol,re.M)
ss=[0.7,0.85,1.0,1.2,1.5]
for lab,rest in rows:
    vals=[float(v) for v in re.findall(r'\$([-+][\d.]+)\$',rest)]
    if lab.startswith('10'):
        m=float('1e'+re.search(r'-\d',lab).group())
        for s,v in zip(ss,vals):
            L=R[(4,m,s)]['L']; mean=sum(L)/len(L)
            print(f'm={m:.0e} s={s}: printed {v:+.4f}  raw {L} mean {mean:+.6f}  rounding ok: {abs(v-mean)<=0.5e-4+1e-9}  hole diff {abs(L[0]-L[1]):.6f}  dev from s-s^-2 {mean-(s-s**-2):+.4f}  gamma {R[(4,m,s)]["gamma_form"]:+.6f} dev {mean-R[(4,m,s)]["gamma_form"]:+.5f}')
    else:
        for s,v in zip(ss,vals): print(f'leading s={s}: printed {v:+.4f} true {s-s**-2:+.6f} ok {abs(v-(s-s**-2))<=0.5e-4+1e-9}')
print('max hole difference order 4:',max(abs(d['L'][0]-d['L'][1]) for k,d in R.items() if k[0]==4))
for m in (1e-3,1e-4,1e-5):
    dv=[sum(R[(4,m,s)]['L'])/2-R[(4,m,s)]['gamma_form'] for s in ss]; dl=[sum(R[(4,m,s)]['L'])/2-(s-s**-2) for s in ss]
    print(f'm={m:.0e}: dev from gamma form {min(dv):.4f}..{max(dv):.4f} mean {sum(dv)/5:.4f};  dev from leading {min(dl):.4f}..{max(dl):.4f} mean {sum(dl)/5:.4f}')
import math
for s in ss:
    d=[sum(R[(4,m,s)]['L'])/2-(s-s**-2) for m in (1e-3,1e-4,1e-5)]
    print(f's={s}: exponents of deviation per decade {math.log10(d[0]/d[1]):.3f} {math.log10(d[1]/d[2]):.3f}')
