#!/usr/bin/env python3
"""builds solution/draft_d5.md from its parts and from the current data (tables are the unedited output of the scripts)"""
import subprocess,os
W='./'; env=dict(os.environ,OMP_NUM_THREADS='1'); run=lambda *a:subprocess.run(['python3',*a],capture_output=True,text=True,env=env,cwd=W).stdout
rd=lambda f:open(W+'solution/'+f).read()
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
S2='16,24,32,48,64,96,128,192,256'
P=[('protocol',['src/protocol.py','5']),('omega',['src/omega_scan.py','5']),('data',['src/mk_data_table.py','5']),('aeff',['src/aeff.py','5','1,0','12:24,16:32,24:48,32:64']),('permode',['src/permode_tab.py','5','1,0','16']),('bulk',['src/bulkfit.py','5','1,0','0.8','16']),
 ('forms5',['src/forms.py','5','1,0','16','0.8']),('v5',['src/vjoint.py','5','1,0','6,8,10,12']),('ratq1',['src/ratq.py','5','0.6','16,24,32,48,64','1:0']),('ratq2',['src/ratq.py','5','0.8','16,24,32,48,64','1:0']),('ratq3',['src/ratq.py','5','1.0','16,24,32,48,64','1:0']),
 ('p2',['src/protocol.py','2','1,0',S2]),('forms2a',['src/forms.py','2','1,0','16','0.8','','0.3869','48']),('forms2b',['src/forms.py','2','1,0','32','0.8','','0.3869']),('forms2c',['src/errlike.py']),('permode2',['src/permode_tab.py','2','1,0','32',S2]),('v2',['src/vjoint.py','2','1,0','16,24,32']),('ratq2a',['src/ratq.py','2','0.4','32,48,64,96,128,192,256','1:0']),('ratq2b',['src/ratq.py','2','0.8','32,48,64,96,128,192,256','1:0']),
 ('p2m3',['src/protocol.py','2','3',S2]),('p2all',['src/protocol.py','2','1,0,3',S2]),('ratq2c',['src/ratq.py','2','0.4','32,48,64,96,128,192','3:0']),('ratq2d',['src/ratq.py','2','0.4','32,48,64,96,128,192','3:1'])]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as ex: O=dict(zip([k for k,_ in P],ex.map(lambda a:run(*a[1]),P)))
tab=lambda x:'\n'.join(l for l in x.split('\n') if l.startswith('|'))
def ratq(*ks): # table: window, chi2(q)-min for selected q, best q
    out=['| window | '+' | '.join(f'q = {q}' for q in ('0.5','1.0','1.5','2.0','2.5','3.0'))+' | best q (chi^2 + 1) | chi^2/ndf |','|---'*9+'|']
    for lab,k in ks:
        L=[l for l in O[k].split('\n') if l.startswith('|')]; h=[x.strip() for x in L[0].split('|')]; r=[x.strip() for x in L[-1].split('|')]; out.append(f'| {lab} | '+' | '.join(r[h.index(f'q={q}0')] for q in ('0.5','1.0','1.5','2.0','2.5','3.0'))+f' | {r[-4]} | {r[-2]} |')
    return '\n'.join(out)
def sub(x):
    R=dict(FORMS5=tab(O['forms5']),PERMODE=O['permode'].strip(),BULK=O['bulk'],V5=O['v5'],RATQ=ratq(('k <= 0.6','ratq1'),('k <= 0.8','ratq2'),('k <= 1.0','ratq3')),P2='\n'.join(l for l in O['p2'].split('\n')[1:] if not l.startswith('    '))[:3200].rsplit('\n',1)[0]+'\n',FORMS2A=tab(O['forms2a']),FORMS2B=tab(O['forms2b']),FORMS2C=tab(O['forms2c']),PERMODE2=O['permode2'].strip(),V2=O['v2'],RATQ2=ratq(('m = 1 / m = 0, k <= 0.4','ratq2a'),('m = 1 / m = 0, k <= 0.8','ratq2b'),('m = 3 / m = 0, k <= 0.4','ratq2c'),('m = 3 / m = 1, k <= 0.4','ratq2d')),P2M3=O['p2m3'].split('\n')[1]+'\n'+O['p2all'].split('\n')[1]+'\n')
    for a,b in R.items(): x=x.replace('@@'+a+'@@',b)
    return x
t=f"""# Stationary KPZ roughness exponent in d = 5 (draft for review, built {now} UTC)

{rd('statement_d5.md')}
{rd('part1_method.md')}
{rd('part2_fit.md').split('## 7. Checks')[0]}
## 6. Data and results for d = 5

### 6a. Data
z = 2 - 1/d is used only to express run lengths. Errors are statistical (scatter of the block means).

{O['data']}
### 6b. Effective exponents without any fit
alpha_eff = ln[P_n(L2)/P_n(L1)] / (2 ln(L2/L1)); k is the wave number at the smaller size.

{O['aeff']}
### 6c. Protocol fits (unedited output of `python3 src/protocol.py 5`)
Coefficients: i2, i4 = isotropic k^2, k^4; iw = isotropic k^omega; cw, c4 = K4 k^omega, K4 k^4; in brackets the model.

```
{O['protocol']}```

### 6d. omega free (unedited output of `python3 src/omega_scan.py 5`)
dREML is -2 ln(restricted likelihood) relative to its minimum.

```
{O['omega']}```

{sub(rd('part_6e.md'))}
## 7. Checks{rd('part2_fit.md').split('## 7. Checks')[1]}
{sub(rd('part_7b.md'))}
{rd('part3_limits_d5.md')}
## 9. Reproduction
```
python3 src/reduce.py 5          # raw runs (data/d5) -> data/red
python3 src/protocol.py 5        # section 6c
python3 src/omega_scan.py 5      # section 6d
python3 src/aeff.py 5 1,0 12:24,16:32,24:48,32:64
python3 src/forms.py 5 1,0 16 0.8 ; python3 src/permode_tab.py 5 1,0 16           # section 6e
python3 src/bulkfit.py 5 1,0 0.8 16                                              # section 6f
python3 src/vshift.py 5 1 6,8,10,12,16,20,24,32,48 (and 5 0 ...); python3 src/vjoint.py 5 1,0 6,8,10,12   # section 6g
python3 src/ratq.py 5 0.8 16,24,32,48 1:0                                        # section 6h
python3 src/reduce.py 2; python3 src/protocol.py 2 1,0 16,24,32,48,64,96,128,192,256; python3 src/forms.py 2 1,0 16 0.8 "" 0.3869 48   # section 7b
```
The run commands with seeds are in data/jobs.txt, start and end times in data/jobs.log. Build: src/build3.sh.
"""
open(W+'solution/draft_d5.md','w').write(t); print(len(t),'characters')
