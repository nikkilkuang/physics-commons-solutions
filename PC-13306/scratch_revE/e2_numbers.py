# Compare every number quoted in Section 6, items 8-12 (and Sections 7, 8 / README) with the stored outputs.
import re
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
N='num/'
R=lambda f: open(N+f).read()
def rd(x,nd):   # round to nd significant digits as string in 'e' form
    return f'{x:.{nd-1}e}'
bad=[]
def chk(name, text, val, nd=None, dec=None):
    """text: number as printed in the solution; val: value from output"""
    t=float(text)
    if dec is not None: r=round(val,dec); ok=abs(r-t)<0.5*10**(-dec)*1e-6 or abs(val-t)<=0.5*10**(-dec)*(1+1e-9)
    else: r=float(rd(val,nd)); ok=abs(val-t)<=0.5*10**(__import__('math').floor(__import__('math').log10(abs(t)))-nd+1)*(1+1e-9)
    print(('ok  ' if ok else 'BAD ')+name, 'text',text,'output',val)
    if not ok: bad.append(name)
# --- item 8
s=R('out_duality_defect.txt'); g1,rest=s.split('2. slope'); g2,g3=rest.split('3. controls')
def blocks(t):
    out=[]
    for b in re.split(r'(?=alpha=)',t)[1:]:
        al=float(re.search(r'alpha=([\d.]+)',b)[1]); th=re.search(r'theta=(\(.*?\))',b)[1]
        D={}
        for m in re.finditer(r'delta=(\S+)\s+int W d_tau psi=(\S+)\s+velocity part=([^,]+),(\S+)\s+defect=(\S+)(?:\s+local exponent=(\S+))?',b):
            D[m[1]]=(float(m[2]),float(m[3]),float(m[4]),float(m[5]),None if m[6] is None else float(m[6]))
        out.append((al,th,D))
    return out
B1=blocks(g1); B2=blocks(g2)
print(len(B1),'blocks in group 1;',len(B2),'in group 2')
v3=[abs(D['1e-03'][3]) for _,_,D in B1]; print('1e-3 range',min(v3),max(v3))
chk('min at 1e-3','1.7e-3',min(v3),2); chk('max at 1e-3','5.6e-3',max(v3),2)
for al,lo,hi in ((.05,'0.5e-3','1.2e-3'),(.1,'1.7e-4','4.3e-4'),(.1667,'0.4e-4','1.0e-4')):
    w=[abs(D['1e-08'][3]) for a,_,D in B1 if abs(a-al)<1e-3]; e=[D['1e-07'][4] for a,_,D in B1 if abs(a-al)<1e-3]; e8=[D['1e-08'][4] for a,_,D in B1 if abs(a-al)<1e-3]
    chk(f'min 1e-8 a={al}',lo,min(w),dec=4 if al==.05 else 5); chk(f'max 1e-8 a={al}',hi,max(w),2)
    print('   exponents 1e-6->1e-7:',e,'  1e-7->1e-8:',e8)
vp=[abs(x) for _,_,D in B1 for d in D for x in D[d][1:3]]; print('velocity parts range',min(vp),max(vp))
print('group 2, sums:'); 
for a,th,D in B2: print('  ',th,[D[d][3] for d in D],'max |.| at 1e-8 <1e-4:',abs(D['1e-08'][3])<1e-4)
print('controls:'); print(g3.split('real')[0])
# --- item 10
T={'1e-3':{},'1e-4':{},'1e-5':{},'1e-6':{}}
def par(t):
    out={}
    for b in re.split(r'(?=al=)',t)[1:]:
        d=float(re.search(r' d=(\S+)',b)[1]); out[d]={float(m[1]):(float(m[2]),float(m[3]),float(m[4]),float(m[5]),float(m[6])) for m in re.finditer(r'tau=\s*(\S+) t=(\S+) tangent angle=(\S+)\s+P/P_lin: fixed frame (\S+), along the tangent (\S+) \(without bump \S+\)\s+\|\|psi\|\|=(\S+)',b)}
    return out
P=par(R('out_pairing_a.txt')); P.update(par(R('out_pairing_b.txt'))); P.update(par(R('out_pairing_c.txt'))); Pd=par(R('out_pairing_d.txt'))
tab={2:('1.055','1.025','1.006','1.001'),4:('-0.493','1.015','1.030','1.007'),6:('0.585','-0.131','1.019','1.019'),8:('-0.033','-1.113','0.530','1.015')}
for tau in tab:
    for d,x in zip((1e-3,1e-4,1e-5,1e-6),tab[tau]): chk(f'table tau={tau} d={d}',x,P[d][float(tau)][2],dec=3)
dev={1e-4:('0.061','0.281','0.718','1.138'),1e-5:('0.012','0.053','0.142','0.310'),1e-6:('0.003','0.010','0.025','0.054')}
for d in dev:
    for tau,x in zip((2.,4.,6.,8.),dev[d]): chk(f'1-P/Plin tangent tau={tau} d={d}',x,1-P[d][tau][3],dec=3)
chk('angle','0.86',P[1e-4][8.][1],dec=2); chk('t','0.37',P[1e-4][8.][0],dec=2); print('norm ratio',P[1e-4][0.][4]/P[1e-4][8.][4], ' 10^(4/6)=',10**(4/6))
print('half vs full density, max change:',max(abs(P[1e-5][t][j]-Pd[1e-5][t][j]) for t in P[1e-5] for j in (2,3)))
for a,b in ((1e-4,1e-5),(1e-5,1e-6)): print('ratio per decade of 1-P/Plin (tangent)',a,b,[round((1-P[a][t][3])/(1-P[b][t][3]),2) for t in (2.,4.,6.,8.)])
print('fixed frame |1-P/Plin| :',{d:[round(abs(1-P[d][t][2]),4) for t in (2.,4.,6.,8.)] for d in P})
print('tangent     |1-P/Plin| :',{d:[round(abs(1-P[d][t][3]),4) for t in (2.,4.,6.,8.)] for d in P})
print('BAD:',bad)
