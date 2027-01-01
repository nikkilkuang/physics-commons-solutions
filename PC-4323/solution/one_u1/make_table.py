"""table of the rigorous constants (Section 10.5) from data/part1_n*.json, part2_n*.json and out_n*.txt; upper bounds are rounded up, enclosures are printed as mid(+-radius in the last digits)."""
import json,re,os,math,glob
HERE=os.path.dirname(os.path.abspath(__file__))
def up3(v,d=3):                                 # round a positive upper bound up to d significant digits
    e=math.floor(math.log10(v)); f=10.0**(d-1-e); x=math.ceil(v*f*(1+1e-12))/f; return ('%.*e'%(d-1,x)) if (v<1e-3 or v>=1e4) else ('%.*f'%(max(d-1-e,0),x))
def ball(s):                                    # '[8.75 +/- 3.4e-7]' -> mid, rad
    m=re.match(r'\[([-0-9.e]+) \+/- ([0-9.e-]+)\]',s); return m.group(1),float(m.group(2))
num=lambda pat,t: re.search(pat+r'\[([-0-9.e]+) \+/- ([0-9.e-]+)\]',t)
rows=[]
for n in range(2,17):
    f=HERE+'/out_n%d.txt'%n
    if not os.path.exists(f): continue
    t=open(f).read(); assert 'RESULT n=%d: PROVED'%n in t; g=lambda pat: (lambda m: float(m.group(1))+float(m.group(2)))(num(pat,t))
    K,N,m=re.search(r'K=(\d+) N=(\d+) m=(\d+)',t).groups(); J=num(r'J=',t[t.rindex('sup|h_i|'):]); V=num(r'Vol/2pi\^2=',t); P=num(r'P/2pi=',t)
    rows.append('| %d | %s, %s, %s | %s | %s | %s | %s | %s | %s | %s | %s ± %s | %s ± %s |'%(n,K,N,m,up3(g(r'\|\|A\|\|<=')),up3(g(r' FT ')),up3(g(r' TF ')),up3(g(r' TT ')),up3(g(r'Z1<=')),up3(g(r'Y0<=')),up3(g(r'radius r=')),J.group(1),up3(float(J.group(2)),2),V.group(1),up3(float(V.group(2)),2)))
print('| n | K, N, m | ‖A‖ ≤ | z_FT ≤ | z_TF ≤ | z_TT ≤ | Z₁ ≤ | Y₀ ≤ | radius ϱ | J | Vol/2π² |\n|---|---|---|---|---|---|---|---|---|---|---|'); print('\n'.join(rows))
