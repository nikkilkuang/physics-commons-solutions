"""Markdown tables of section 6 of solution.md, built from the raw outputs in ../data/out and exponents_d{d}.json (no number typed by hand).
Run first: run_all_checks.py --only "^s6_(exponents|robustness|selfsim|ratio|strips|binning|one_period)_d<d>$" --force.     usage: make_tables.py d [main|onep|self|rob|ratio|strip|...]
Also: conv (truncation audits, section 6.4), corr (section 5), exact, shift (section 4.3), from s6_convergence_*, s5_sector_correction_*, s4_exact_vs_semiclassical_*; wide, ext (other strips, larger K) from exponents_wide*_d{d}.json, exponents_ext*_d{d}.json."""
import sys, os, json, re, glob
from analyze import DH
from final_exponents import RULE
d=int(sys.argv[1]); which=sys.argv[2] if len(sys.argv)>2 else 'all'; D='../data/'; C=RULE[d]; out=lambda n:open(f'{D}out/s6_{n}_d{d}.txt').read().split('\n'); SEC=('A2','E','T1','T2'); kf=lambda x:f"{x:.0f}" if x<1e4 else f"{x:.3g}".replace('e+0','e')
def main():
    O=json.load(open(f'{D}exponents_d{d}.json')); print(f"| sector | exponent 1+s | stat | syst | total | range of the {max(o['nfits'] for o in O.values())} fits | deviation from {1+DH[d]:.4f} | period averages, C = {' / '.join('%g'%c for c in C)} | zeros used (C = {C[-1]:g}), K range |\n|---|---|---|---|---|---|---|---|---|")
    for irr,o in O.items(): z=o['zeros'][str(C[-1])]; print(f"| {irr} | **{1+o['s']:.4f}** | {o['stat']:.4f} | {o['syst']:.4f} | **{o['err']:.4f}** | {1+o['lo']:.4f}-{1+o['hi']:.4f} | {(o['s']-DH[d])/o['err']:+.1f} sigma | "+' / '.join(f"{1+p[1]:.4f}" for p in o['period'])+f" | {z[0]}, {kf(z[1])}-{kf(z[2])} |")
def onep():
    R=[[x.strip() for x in l.split('|')[1:-1]] for l in out('one_period') if re.match(r'\| \d',l)]; print(f"| sector | raw counts, C = {' / '.join('%g'%c for c in C)} | sector correction removed, C = {' / '.join('%g'%c for c in C)} |\n|---|---|---|")
    for s in SEC: q=[r for r in R if r[1]==s]; print(f"| {s} | "+' / '.join('%.3f'%float(r[4]) for r in q)+" | "+(' / '.join('%.3f'%float(r[5]) for r in q) if s!='E' else 'the same')+" |")
def onepmean():
    R=[[x.strip() for x in l.split('|')[1:-1]] for l in out('one_period') if re.match(r'\| \d',l)]; f=float(re.search(r'f=([\d.]+)','\n'.join(out('one_period')))[1]); print(f"| sector | sector correction removed: mean over all K2 between {1e4/f:.0f} and 1e4 (range), C = {' / '.join('%g'%c for c in C)} |\n|---|---|")
    for s in SEC: print(f"| {s} | "+' / '.join(re.sub(r'^(\d\.\d{3})\d* ',lambda m:'%.3f '%float(r[6].split()[0]),r[6]) for r in R if r[1]==s)+" |")
def selfs():
    R=[re.match(r'\s+(\w+) C=([\d.]+) K=.*?1\+s=([\d.]+)\+-([\d.]+)\s+period P=\S+ \(factor ([\d.]+)\)\s+s\*P/ln3=([\d.]+)',l) for l in out('selfsim')]; R=[r.groups() for r in R if r]
    print(f"| sector | 1+s, C = {' / '.join('%g'%c for c in C)} | period factor e^P (expected {3**(1/DH[d]):.2f}) | growth of the density per period, exponent of 3 |\n|---|---|---|---|")
    for s in SEC: q=[r for r in R if r[0]==s]; print(f"| {s} | "+' / '.join(f"{r[2]}({round(float(r[3])*1e4)})" for r in q)+" | "+' / '.join(r[4] for r in q)+" | "+' / '.join(f"{float(r[5]):.3f}" for r in q)+" |")
def rob():
    for l in out('robustness'):
        if l.startswith('|'): c=l.split('|'); print('|'.join(c[:6])+'|')
def ratio():
    cur=None; print("| C | K range | "+' | '.join(SEC)+" | without the correction: "+', '.join(SEC)+" |\n|"+'---|'*7); keep={}
    for l in out('ratio'):
        m=re.match(r'\s*C=([\d.]+) K=(\S+?)\.\.(\S+) \d+ pts (corrected|uncorrected)\s*: (.*)',l)
        if m: keep.setdefault((m[1],m[2],m[3]),{})[m[4]]={a.split()[0]:(a.split()[1],a.split()[3]) for a in m[5].split(' | ')}
    for (c,a,b),q in keep.items(): print(f"| {float(c):g} | {kf(float(a))}-{kf(float(b))} | "+' | '.join(re.sub(r'\[.*','',q['corrected'][s][0])+', '+q['corrected'][s][1] for s in SEC)+" | "+', '.join(re.sub(r'\[.*','',q['uncorrected'][s][0]) for s in SEC)+" |")
def strip():
    for l in out('strips'):
        if l.startswith('|'): print('|'.join(l.split('|')[:6])+'|')          # the last column: averages of the log ratio over whole periods
def up(x): import math; return math.ceil(x*1e3-1e-9)/1e3
def free():
    """fixed, free and no additive constant; quoted error = total error (statistical and systematic) of the fits with a free constant, rounded up to three decimals"""
    O,F,N=[json.load(open(f'{D}exponents{t}_d{d}.json')) for t in ('','_freeb','_nocorr')]; chi=dict(A1=1,A2=-1,E=0,T1=-1,T2=1); b0=(d-2)/(4*3.141592653589793)
    print("| sector | constant fixed (the rule) | constant free: exponent (stat, syst, total) | range of the 18 fits | fitted constant, median (range) | predicted constant | no constant | **result** |\n|---|---|---|---|---|---|---|---|")
    for s,o in O.items(): f=F[s]; n=N[s]; print(f"| {s} | {1+o['s']:.4f} +- {o['err']:.4f} | {1+f['s']:.4f} ({f['stat']:.4f}, {f['syst']:.4f}, {f['err']:.4f}) | {1+f['lo']:.4f}-{1+f['hi']:.4f} | {f['b']:+.2f} ({f['blo']:+.2f} to {f['bhi']:+.2f}) | {chi[s]*b0:+.3f} | {1+n['s']:.4f} | **{1+o['s']:.3f} +- {up(f['err']):.3f}** |")
def mirror2():
    "the averages over all K > 300 at d/R = 8 and 10"
    print("| d/R | C | mirror trace | A1 alone | A2 alone | T1 alone | T2 alone | trace C3 | trace C2 | trace S4 |\n|"+'---|'*10)
    for q in (8,10):
        for l in [l for l in open(f'{D}out/s5_mirror_trace_d{q}.txt').read().split('\n') if l.startswith('|')][2:]: x=[y.strip() for y in l.split('|')[1:-1]]; print(f"| {q} | "+' | '.join(x[:1]+x[5:])+" |")
def mirror():
    L=[l for l in open(f'{D}out/s5_mirror_trace_d{d}.txt').read().split('\n') if l.startswith('|')]; H=[x.strip() for x in L[0].split('|')[1:-1]]; print("| C | mirror trace, K = "+' | '.join(H[1:6])+" | "+' | '.join(f"{h} alone" for h in H[6:10])+" | "+' | '.join(f"trace {h}" for h in H[10:])+" |"); print('\n'.join(L[1:]))
def sens():
    names=('1','(theta-mean)/sd','(amplitude-mean)/sd','cos(40 theta)*sqrt2'); R={}
    for f in glob.glob(f'{D}out/s4_shift_sensitivity_*.txt'):
        for l in open(f):
            m=re.match(r'd/R=(\d+) (\w+) \((.*?)\): (\d+) zeros (\S+) <= k <= (\S+)',l)
            if m: h=(int(m[1]),SEC.index(m[2]),float(m[5]),m[4])
            m=re.match(r'\s+c = (.*?)\s+k\*Re:.*k\*Im: mean \S+, rms (\S+), .*k\*\|shift\|: rms (\S+), max (\S+)',l)
            if m: R.setdefault(h,{})[m[1]]=f"{m[3]}, {m[4]} ({m[2]})"
    print("| d/R | sector | k near | zeros | "+' | '.join('c = '+n for n in names)+" |\n|"+'---|'*8)
    for h in sorted(R): print(f"| {h[0]} | {SEC[h[1]]} | {h[2]:.2g}".replace('e+0','e')+f" | {h[3]} | "+' | '.join(R[h].get(n,'.') for n in names)+" |")
def low():
    print('| sector | period averages of 1+s, C = 0.44 / 0.46 / 0.48 |\n|---|---|')
    for l in open(f'{D}out/s6_low_strips_d{d}.txt'):
        c=[x.strip() for x in l.split('|')[1:-1]]
        if len(c)>8 and c[0] in SEC: print(f"| {c[0]} | "+' / '.join(re.sub(r'^\S+: (\S+?)\+-.*',r'\1',x.strip()) for x in c[7].split(', '))+" |")
def variant(tag):
    """the same three kinds of fit for other strips (tag wide) or with the extension lists (tag ext)"""
    O,F,N=[json.load(open(f'{D}exponents_{tag}{t}_d{d}.json')) for t in ('','_freeb','_nocorr')]; chi=dict(A1=1,A2=-1,E=0,T1=-1,T2=1); b0=(d-2)/(4*3.141592653589793); c=[p[0] for p in next(iter(O.values()))['period']]
    print(f"| sector | constant fixed (stat, syst, total) | range of the 18 fits | period averages, C = {' / '.join('%g'%x for x in c)} | constant free (stat, syst, total); range of the 18 fits | fitted constant, median (range); predicted | no constant | zeros (C = {c[-1]:g}), K range |\n|---|---|---|---|---|---|---|---|")
    R=[(s,o,F[s],N[s]) for s,o in O.items()]
    if tag=='ext' and os.path.exists(f'{D}exponents_far_nocorr_d{d}.json'): O,F,N=[json.load(open(f'{D}exponents_far{t}_d{d}.json')) for t in ('','_freeb','_nocorr')]; R+=[(s,o,F[s],N[s]) for s,o in O.items()]          # one more decade (A2)
    for s,o,f,n in R: z=o['zeros'][str(c[-1])]; print(f"| {s} | **{1+o['s']:.4f}** ({o['stat']:.4f}, {o['syst']:.4f}, {o['err']:.4f}) | {1+o['lo']:.4f}-{1+o['hi']:.4f} | "+' / '.join(f"{1+p[1]:.4f}" for p in o['period'])+f" | {1+f['s']:.4f} ({f['stat']:.4f}, {f['syst']:.4f}, {f['err']:.4f}); {1+f['lo']:.4f}-{1+f['hi']:.4f} | {f['b']:+.2f} ({f['blo']:+.2f} to {f['bhi']:+.2f}); {chi[s]*b0:+.3f} | {1+n['s']:.4f} | {z[0]}, {kf(z[1])}-{kf(z[2])} |")
def result():
    """headline table: for every distance and sector the fits with the largest range of K (extension lists where they exist); last column: the first result, K <= 1.2e6"""
    import os; S2={6:0.469892,8:0.411850,10:0.376943}; J=lambda t,x:json.load(open(f'{D}exponents{t}_d{x}.json')) if os.path.exists(f'{D}exponents{t}_d{x}.json') else {}
    print("| d/R | sector | growth exponent | constant fixed at the prediction | constant free | 1 + d_H | strips C | range of K | first result, K <= 1.15e6 |\n|---|---|---|---|---|---|---|---|---|")
    for x in (6,8,10):
        O,F,OE,FE,OF,FF=[J(t,x) for t in ('','_freeb','_ext','_ext_freeb','_far','_far_freeb')]
        for s in SEC:
            if s not in O or s not in F: continue
            q=lambda o,f:f"{1+o['s']:.3f} +- {up(f['err']):.3f}"; o,f=(OF[s],FF[s]) if s in OF and s in FF else (OE[s],FE[s]) if s in OE and s in FE else (O[s],F[s]); z=o['zeros'][str(RULE[x][-1])]
            print(f"| {x} | {s} | **{q(o,f)}** | {1+o['s']:.4f} +- {o['err']:.4f} | {1+f['s']:.4f} +- {f['err']:.4f} | {1+DH[x]:.4f} ({int((1+S2[x])*1e4)/1e4:.4f}-{1+DH[x]:.4f}) | {RULE[x][0]:g}-{RULE[x][-1]:g} | {kf(z[1])}-{kf(z[2])} | {q(O[s],F[s])} |")
def excl():
    """values of the exponent that at least one of the 18 fits allows at three standard errors; everything outside is rejected by every single fit"""
    import os; J=lambda t,x:json.load(open(f'{D}exponents{t}_d{x}.json')) if os.path.exists(f'{D}exponents{t}_d{x}.json') else {}
    print("| d/R | range of K | constant | "+' | '.join(SEC)+" | 1 + d_H |\n|"+'---|'*8)
    for x in (6,8,10):
        for e in ('','_ext','_far'):
            for t,n in (('','predicted'),('_freeb','free')):
                o=J(e+t,x); I=[(1+min(f[3]-3*f[4] for f in o[s]['fits']),1+max(f[3]+3*f[4] for f in o[s]['fits'])) if s in o else None for s in SEC]
                if any(I): Z={s:o[s]['zeros'][str(RULE[x][-1])] for s in SEC if s in o}; z=next(iter(Z.values())); low=[s for s in Z if Z[s][2]<0.9*z[2]]; print(f"| {x} | {kf(z[1])}-{kf(z[2])}"+(f" ({', '.join(low)}: {kf(Z[low[0]][2])})" if low else '')+f" | {n} | "+' | '.join(f"{i[0]:.3f}-{i[1]:.3f}" if i else '.' for i in I)+f" | {1+DH[x]:.4f} |")
def oos():
    """out-of-sample test (extrapolate.py)"""
    for l in open(f'{D}out/s6_ext_extrapolate_d{d}.txt'):
        if l.startswith('|'): print(l.strip())
def farpred():
    """out-of-sample test one and two decades ahead for A2 at d/R = 8 and 10 (extrapolate.py --fit --new)"""
    print("| d/R | fits on | constant | exponent fitted | exponent 1 + d_H | exponent too low by 0.02 | too high by 0.02 | posing paper's exponent | scatter of the single points | points, zeros |\n|"+'---|'*10)
    for x in (8,10):
        for n,r in (('one','K <= 1.15e7'),('two','K <= 1.15e6')):
            for t,b in (('','predicted'),('_freeb','free')):
                f=f'{D}out/s6_far_extrapolate_{n}{t}_d{x}.txt'
                if not os.path.exists(f): continue
                for l in open(f):
                    if l.startswith('| A2 '): c=[y.strip() for y in l.split('|')[1:-1]]; print(f"| {x} | {r} | {b} | "+' | '.join(c[1:7])+f" | {', '.join(c[7].split(', ')[:2])} |")
def const():
    """sector constant from differences of sectors, all distances (sector_constant.py)"""
    import os; print("| d/R | C | (N_E/2-N_A2)/c | (N_T2-N_T1)/2c | (N_E/2-N_T1/3)/(c/3) | (N_T2/3-N_E/2)/(c/3) |\n|---|---|---|---|---|---|")
    for x in (6,8,10):
        f=f'{D}out/s5_sector_constant_d{x}.txt'
        if os.path.exists(f):
            for l in open(f):
                if re.match(r'\| \d',l): c=[y.strip() for y in l.split('|')[1:-1]]; print(f"| {x} | "+' | '.join(c[:5])+" |")
def sums():
    """sums of two sectors in which the constant cancels (sector_sums.py)"""
    import os; print("| d/R | range of K | T1 + T2 | A2 + T2 | 1 + d_H |\n|---|---|---|---|---|")
    for x in (6,8,10):
        for t in ('','_ext'):
            f=f'{D}out/s6{t}_sums_d{x}.txt'
            if os.path.exists(f):
                R=[[y.strip() for y in l.split('|')[1:-1]] for l in open(f) if re.match(r'\| [AT]\d\+',l)]
                if R: print(f"| {x} | {R[0][6].replace('e+0','e')} | "+' | '.join(f"{r[1]} +- {r[4]} ({r[5]})" for r in R)+f" | {1+DH[x]:.4f} |")
def conv():
    print("| d/R | sector | k | production (m,q,n) | reference | zeros | matched | median shift | largest shift |\n|---|---|---|---|---|---|---|---|---|"); R=[]
    for f in glob.glob(f'{D}out/s6_convergence_d*.txt')+glob.glob(f'{D}out/s6_ext_convergence_d*.txt')+glob.glob(f'{D}out/s6_far_convergence_d*.txt'):
        m=re.search(r'd=(\d+) (\w+) k=(\S+) width (\S+): prod \((.*?)\) (\d+) zeros .*?, better \((.*?)\) (\d+) zeros .*?; matched (\d+), \|dk\| median (\S+) max (\S+);',open(f).read())
        if m: R.append((int(m[1]),float(m[3]),SEC.index(m[2]),m))
    e=lambda x:x.replace('e-0','e-')
    for a,k,_,m in sorted(R,key=lambda r:r[:3]): print(f"| {a} | {m[2]} | {k:.3g}".replace('e+0','e')+f" | ({m[5].replace(' ','')}) | ({m[7].replace(' ','')}) | {m[6]} / {m[8]} | {m[9]} | {e(m[10])} | {e(m[11])} |")
def _first():
    "rows of the raw outputs of first_correction.py exact: {(d, sector): {range: columns}}"
    R={}
    for q in (6,8,10):
        for s in SEC:
            for f in sorted(glob.glob(f'{D}out/s4_first_exact_d{q}_{s}.txt'))+sorted(glob.glob(f'{D}out/s4_first_exact[0-9]*_d{q}_{s}.txt')):
                for l in open(f):
                    c=[x.strip() for x in l.split('|')[1:-1]]
                    if len(c)==6 and re.match(r'\d+-\d+$',c[0]): R.setdefault((q,s),{})[c[0]]=c
    return R
def first():
    "k^2*abs(observed-predicted) by range of k, one line for every distance and sector"
    B=('2-10','10-20','20-50','50-100','100-200','400-600'); print("| d/R | sector | poles | 2-10 | 10-20 | 20-50 | 50-100 | 100-200 | near 500 |\n|"+'---|'*9)
    for (q,s),r in _first().items(): print(f"| {q} | {s} | {sum(int(c[1]) for c in r.values())} | "+' | '.join(r[b][5].replace(', ',' (')+')' if b in r else '.' for b in B)+' |')
def first2():
    "observed and predicted shifts for the two highest ranges of k, rounded once from the stored positions (first_d*.npz); the numbers of poles are checked against the raw outputs"
    import numpy as np
    print("| d/R | sector | range of k | poles | observed k*Re(shift): median (range) | predicted | observed k*Im(shift): range | predicted |\n|"+'---|'*8)
    for (q,s),r in _first().items():
        for b,n in (('100-200','100-200'),('400-600','near 500')):
            if b in r: o,p=_shifts(f"{D}first_d{q}_{s}_{'0_200' if b=='100-200' else '500'}.npz",b,int(r[b][1])); h=lambda x:f"{float(x):+.3f}"; print(f"| {q} | {s} | {n} | {r[b][1]} | {h(o[0])} ({h(o[1])} to {h(o[2])}) | {h(p[0])} ({h(p[1])} to {h(p[2])}) | {h(o[3])} to {h(o[4])} | {h(p[3])} to {h(p[4])} |")
def k1000():
    "complete windows near k = 1000: matching (exact_vs_sc.py) and predicted shifts (first_correction.py exact)"
    print("| d/R | sector | Re k | exact poles | matched one-to-one | exact / semiclassical without partner | observed k*Re(shift): median (range) | predicted | k^2*abs(observed - predicted): median (largest) |\n|"+'---|'*9); a=b=0; W=dict(A2='1003',E='1001.5',T1='1001',T2='1001')
    for q in (6,8,10):
        f=f'{D}out/s4_k1000_vs_sc_d{q}.txt'; t=open(f).read() if os.path.exists(f) else ''
        for s in SEC:
            m=re.search(rf'exact_d{q}_{s}_1000.npz: (\d+) exact, matched (\d+), .*?; unmatched exact (\[.*?\]), semiclassical (\[.*?\])',t); g=f'{D}out/s4_k1000_first_d{q}_{s}.txt'
            if not m or not os.path.exists(g): continue
            c=[x.strip() for l in open(g) if l.startswith('| 900-1100') for x in l.split('|')[1:-1]]; o,p=_shifts(f'{D}k1000/first_d{q}_{s}_1000.npz','900-1100',int(m[1])); h=lambda x:f"{float(x):+.3f}"; n=lambda x:'none' if x=='[]' else x[1:-1].replace('j','i'); a+=int(m[1]); b+=int(m[2])
            print(f"| {q} | {s} | 1000-{W[s]} | {m[1]} | {m[2]} | {n(m[3])} / {n(m[4])} | {h(o[0])} ({h(o[1])} to {h(o[2])}) | {h(p[0])} ({h(p[1])} to {h(p[2])}) | {c[5].replace(', ',' (')}) |")
    print(f"| all | | | {a} | {b} | | | | |")
def _shifts(f,b,n):
    "k*(exact - semiclassical) and k*(predicted shift) of the poles in the range b: median, smallest, largest real part, smallest, largest imaginary part"
    import numpy as np
    q=np.load(f); k=q['semiclassical'].real; lo,hi=map(float,b.split('-')); m=(k>lo)&(k<=hi); assert m.sum()==n,(f,b,m.sum(),n); g=lambda x:(np.median(x.real),x.real.min(),x.real.max(),x.imag.min(),x.imag.max()); return g((k*(q['exact']-q['semiclassical']))[m]),g((k*q['predicted'])[m])
def firstlarge():
    "predicted k*(shift) at large k (first_correction.py large)"
    print("| d/R | sector | Im k | k | (m,q,n) | zeros (interval of k) | predicted k*Re(shift): median (range) | k*Im(shift): rms, range | finite-memory term |\n|"+'---|'*9); R=[]
    for f in glob.glob(f'{D}out/s4_first_large_d*.txt')+glob.glob(f'{D}out/s4_first_deep_d*.txt'):
        t=open(f).read(); q=re.search(r'_d(\d+)_(\w+?)_(\S+)\.txt',f); m=re.search(r'd/R=\S+ \w+ (\(.*?\)): (\d+) zeros (\S+) <= k <= \S+ \(interval (\S+)\), (\S+) <= Im k <= (\S+); .*?real part median (\S+), range (\S+) to (\S+); imaginary part median \S+, rms (\S+), range (\S+) to (\S+); .*?term \(estimate\) (\S+); (\d+) zeros missed',t)
        if m and 'exit code 0' in t: R.append((int(q[1]),SEC.index(q[2]),'deep' in f,float(m[3]),q[2],m.groups()))
    e=lambda x:f"{float(x):.1e}".replace('e+0','e').replace('e-0','e-'); ek=lambda x:f"{float(x)*(1+1e-9):.2e}".replace('e+0','e')
    for a,_,_,k,s,m in sorted(R): h=lambda x:f"{float(x):+.3f}"; print(f"| {a} | {s} | {float(m[4]):.2f} to {float(m[5]):.2f} | {ek(k)} | {m[0].replace(', ',',')} | {m[1]} ({float(m[3]):.2g}) | {h(m[6])} ({h(m[7])} to {h(m[8])}) | {float(m[9]):.3f}, {h(m[10])} to {h(m[11])} | {'< 1e-3' if float(m[12])<1e-3 else e(m[12])} |"+(f' {m[13]} missed' if m[13]!='0' else ''))
def firstmemory():
    "k*Re(delta k) with three memories m and the factor per letter (first_correction.py memory)"
    print("| d/R | sector | k | zeros | median of k*Re(delta k) with m = 4 | m = 5 | m = 6 | factor per letter: median (range) | k*abs(difference of the corrected positions, m = 5 and 6): largest |\n|"+'---|'*9); R=[]
    for f in glob.glob(f'{D}out/s4_first_memory_d*.txt'):
        t=open(f).read(); m=re.findall(r'd/R=(\d+) (\w+) k=(\S+), (\d+) zeros, m=(\d): median of k\*Re\(dk\) (\S+);',t); q=re.search(r'\|: median (\d+), range (\d+) to (\d+);',t); c=re.search(r'\|: median \S+, largest (\S+)\n# exit code 0',t)
        if len(m)==3 and q and c: assert [x[4] for x in m]==['4','5','6']; R.append((int(m[0][0]),SEC.index(m[0][1]),float(m[0][2]),m,q.groups(),c[1]))
    for d,_,k,m,q,c in sorted(R): print(f"| {d} | {m[0][1]} | {k:.2e} | {m[0][3]} | {float(m[0][5]):+.3f} | {float(m[1][5]):+.3f} | {float(m[2][5]):+.3f} | {q[0]} ({q[1]} to {q[2]}) | {float(c):.1e} |".replace('e+0','e').replace('e-0','e-'))
def firstcount():
    "zeros of det(1-L) and det(1-L-L1/(ik)) in windows (first_correction.py count)"
    print("| d/R | sector | window | (m,q,n) | zeros in the list | zeros of det(1 - L) | zeros of det(1 - L - L^(1)/(ik)) | largest relative change of the determinant on the boundary |\n|"+'---|'*8); R=[]
    for f in glob.glob(f'{D}out/s4_first_count_d*.txt'):
        t=open(f).read(); m=re.search(r'd/R=(\d+) (\w+) (\(.*?\)) \[(\S+?),(\S+?)\] Im k > -(\S+): zeros in the list (\d+), of det\(1-L\) (\S+), of det\(1-L-L1/\(ik\)\) (\S+); largest \|ratio-1\| on the boundary (\S+);',t)
        if m and 'exit code 0' in t: R.append((int(m[1]),float(m[4]),SEC.index(m[2]),m.groups()))
    for a,k,_,m in sorted(R): print(f"| {a} | {m[1]} | [{m[3]}, {m[4]}], Im k > -{m[5]} | {m[2].replace(', ',',')} | {m[6]} | {m[7]} | {m[8]} | {float(m[9]):.1e} |".replace('e-0','e-'))
def scan():
    "exponent of a single strip against its width (strip_scan.py); K range only where it is not 1.15e7"
    d=int(sys.argv[1]); print("| C | A2 | E | T1 | T2 |\n|"+'---|'*5)
    for l in open(f'{D}out/s6_strip_scan_d{d}.txt'):
        c=[x.strip() for x in l.split('|')[1:-1]]
        if len(c)==5 and re.match(r'0\.\d+$',c[0]):
            o=[]
            for x in c[1:]:
                m=re.match(r'(\S+) \((\S+)-(\S+)\) \[(\S+)\], to (\S+)',x); o.append(f"{m[1]}({round(float(m[4])*1e4)})"+('' if m[5]=='1.15e7' else f", K <= {m[5]}") if m else '.')
            print(f"| {c[0]} | "+' | '.join(o)+' |')
def strippairs():
    "exponent of a wide strip minus exponent of a narrow one from the ratio of the densities (strip_ratio.py), all distances"
    print("| d/R | strips | range of K | sector | K > 300 | K > 3000 | K > 3e4 | log ratio, averages over whole periods, low to high K |\n|"+'---|'*8)
    for x,n in ((6,'s6_ext_strips_d6'),(6,'s6_wide_strips_d6'),(8,'s6_ext_strips_d8'),(8,'s6_ext_strips2_d8'),(8,'s6_far_strips_d8'),(8,'s6_far_strips2_d8'),(10,'s6_ext_strips_d10'),(10,'s6_ext_strips2_d10'),(10,'s6_far_strips_d10'),(10,'s6_far_strips2_d10')):
        if not os.path.exists(f'{D}out/{n}.txt'): continue
        t=open(f'{D}out/{n}.txt').read(); C1,C2=re.search(r'C=(\S+) -> (\S+):',t).groups()
        for l in t.split('\n'):
            m=re.match(r'\| (\w+) \| (.*) \| +\(K=(\S+?)\.\.(\S+)\)',l)
            if m: c=[y.strip() for y in m[2].split('|')]; print(f"| {x} | {C1} -> {C2} | {m[3]}-{m[4].replace('e+0','e')} | {m[1]} | "+' | '.join((c[:-1]+['.'])[:3])+f" | {c[-1]} |")
def abscount():
    "listed and calculated number of zeros where no band crosses the edge of the strip (absolute_count.py)"
    print("| d/R | sector | stretches | m | zeros listed | zeros calculated | largest difference in one stretch | constant from complete lists | constant from windows | predicted constant |\n|"+'---|'*10); a=b=n=0
    for f in ('d6','d8','d10','wide_d6'):
        t=open(f'{D}out/s5_absolute_count_{f}.txt').read().split('per sector, all lists together')[1]
        if f[0]=='w': print(f"| all | A2, E, T1, T2 (sum without A1) | {n} | | {a} | {b:.1f} | | | | |")          # the wide lists contain many zeros of the main lists again, so they are not in the sum
        for l in t.split('\n'):
            c=[x.strip() for x in l.split('|')[1:-1]]
            if len(c)==10 and c[0].isdigit():
                if f[0]=='w': c[0]+=', C = 0.95'
                print('| '+' | '.join(c)+' |')
        m=re.search(r'A2, E, T1, T2: (\d+) runs or intervals, (\d+) zeros listed, (\S+) calculated',t); n+=int(m[1]); a+=int(m[2]); b+=float(m[3])
def positions():
    "positions of the steps of the density in the four sectors (absolute_count.py): mean and spread"
    import math; print("| d/R | strip | K of the steps: mean of the four sectors (largest/smallest - 1) | ratio of neighbouring steps, 3^(1/D_H) |\n|"+'---|'*4)
    for d in (6,8,10):
        t=open(f'{D}out/s5_absolute_count_d{d}.txt').read().split('exponent 1+s from')[1]; pred=float(re.search(r'= (\S+?)\)',t)[1])-1; Cs=re.findall(r'C = (\S+?):',t); R={}
        for l in t.split('\n'):
            c=[x.strip() for x in l.split('|')[1:-1]]
            if c and c[0] in SEC: R[c[0]]=[[float(y) for y in x.split(';')[0].split(',')] if ';' in x else [] for x in c[1:-1]]
        for i,C in enumerate(Cs):
            P=[]
            for s in SEC:
                for K in R[s][i]:
                    p=[p for p in P if abs(math.log(K/p[0]))<0.4]
                    if p: p[0].append(K)
                    else: P.append([K])
            P=sorted(p for p in P if len(p)==4); M=[math.exp(sum(math.log(x) for x in p)/4) for p in P]; f=lambda x:(f"{x:.0f}" if x<1e4 else f"{x:.3g}").replace('e+0','e')
            print(f"| {d} | {C} | "+', '.join(f"{f(m)} ({100*(max(p)/min(p)-1):.1f} %)" for m,p in zip(M,P))+" | "+', '.join(f"{b/a:.2f}" for a,b in zip(M[:-1],M[1:]))+f"; {3**(1/pred):.2f} |")
def stripsteps():
    "shift of the steps between strips, level by level (strip_steps.py)"
    print("| d/R | strips C, C0 | sectors | step 2 to 3 | 3 to 4 | 4 to 5 | 5 to 6 | 6 to 7 | difference of the exponents that follows |\n|"+'---|'*9)
    for d in (6,8,10):
        t=open(f'{D}out/s6_strip_steps_d{d}.txt').read(); C0=re.search(r'C0 = (\S+?):',t)[1]
        for l in t.split('\n'):
            c=[x.strip() for x in l.split('|')[1:-1]]
            if c and re.match(r'0\.\d+$',c[0]): print(f"| {d} | {c[0]}, {C0} | {c[1]} | "+' | '.join((c[2:-2]+['.']*5)[:5])+f" | {c[-1]} |")
def levels():
    "number of significant eigenvalues of L_k against the multiplicity in the permutation representation (operator_levels.py)"
    R={}; g=[]; same=tot=0
    for q in (6,8,10):
        for f in (f's5_operator_levels_d{q}',f's5_operator_levels_high_d{q}'):
            if not os.path.exists(f'{D}out/{f}.txt'): continue
            for l in open(f'{D}out/{f}.txt'):
                c=[x.strip() for x in l.split('|')[1:-1]]
                if len(c)>=9 and c[0] in SEC+('A1',): R[(c[0],int(c[1]),q)]=(int(c[2]),int(c[3])); 
    M=sorted({k[1] for k in R}); F=dict(A2='(3^m - 3)/6',E='3^m/3',T1='(3^m - 1)/2',T2='(3^m + 1)/2',A1='(3^m + 3)/6')
    print("| sector | predicted number | "+' | '.join(f'm = {m}' for m in M)+" |\n|"+'---|'*(len(M)+2))
    for s in SEC+('A1',):
        row=[]
        for m in M:
            v=[(q,)+R[(s,m,q)] for q in (6,8,10) if (s,m,q) in R]; p={x[1] for x in v}; assert len(p)==1
            row.append(f"{p.pop()}: found "+', '.join(str(x[2]) for x in v)+('' if len(v)==3 else f" (d/R = {', '.join(str(x[0]) for x in v)})"))
        print(f"| {s} | {F[s]} | "+' | '.join(row)+' |')
def steps():
    "exponents from the positions of the steps of the density (absolute_count.py), no fit"
    print("| d/R | strip | A2 | E | T1 | T2 |\n|"+'---|'*6)
    for d in (6,8,10):
        t=open(f'{D}out/s5_absolute_count_d{d}.txt').read().split('exponent 1+s from')[1]; pred=re.search(r'= (\S+?)\)',t)[1]; Cs=re.findall(r'C = (\S+?):',t); R={}
        for l in t.split('\n'):
            c=[x.strip() for x in l.split('|')[1:-1]]
            if c and c[0] in SEC: R[c[0]]=c[1:]
        for i,C in enumerate(Cs): print(f"| {d} | {C} | "+' | '.join(R[s][i].split('; ')[1] if ';' in R[s][i] else '.' for s in SEC)+' |')
        print(f"| {d} | mean (prediction {pred}) | "+' | '.join(R[s][-1] for s in SEC)+' |')
        x=re.search(r'crossing of the level.*?mean: (.*)',t)[1].split('; '); H={x[i].split()[0]:x[i+1] for i in range(0,len(x)-1,2)}
        print(f"| {d} | mean, steps at the level m + 1/2 | "+' | '.join(H[s] for s in SEC)+' |')
def phase():
    "sum of the phase velocities of the significant eigenvalues against the density formula (operator_levels.py --phase)"
    print("| d/R | m | A2 | E | T1 | T2 | largest relative difference |\n|"+'---|'*7)
    for d in (6,8,10):
        R={}
        for l in open(f'{D}out/s5_phase_velocity_d{d}.txt'):
            c=[x.strip() for x in l.split('|')[1:-1]]
            if len(c)==7 and c[0] in SEC: R.setdefault(int(c[1]),{})[c[0]]=(c[3].split()[0],c[4],abs(float(c[5])))
        for m in sorted(R): print(f"| {d} | {m} | "+' | '.join(f"{R[m][s][0]} ({R[m][s][1]})" for s in SEC)+f" | {max(R[m][s][2] for s in SEC):.1e} |".replace('e-0','e-'))
def tied():
    "the rule without the predicted period: period free, or tied to the fitted exponent (tied_period.py)"
    R={w:{(r[0],r[1]):r for r in ([x.strip() for x in l.split('|')[1:-1]] for l in open(f'{D}out/s6_ext_{w}_period.txt') if re.match(r'\| (6|8|10) \|',l))} for w in ('free','tied')}
    print("| d/R | sector | 1+s, period and constant free | period factor e^P in these fits (range of the 18) | 3^(1/d_H) | 1 + ln 3/P from these periods | 1+s, P = ln 3/s, constant free | 1+d_H |\n"+"|---"*8+"|")
    for (q,i),r in R['free'].items(): print(f"| {q} | {i} | {r[3].split(',')[0]} | {r[5]} | {r[6]} | {r[8]} | {R['tied'][q,i][3].split(',')[0]} | {r[7]} |")
def common():
    "the same deviation in all sectors at the same K (common_excess.py), one decade: K = 1.27e6 to 1.15e7"
    print("| d/R | E | T1 | T2 | scatter expected for independent counts | largest deviation of a single density from the fits |\n"+"|---"*6+"|")
    for q in (6,8,10):
        m=[re.search(r'all strips: .*?ratio (\S+), scatter of the single ratios (\S+) \(independent counts: (\S+?)\); largest .*? prediction (\S+) %',open(f'{D}out/s6_ext_common_excess_d{q}_{i}.txt').read()).groups() for i in SEC[1:]]
        print(f"| {q} | "+' | '.join(f"{a}, {b}" for a,b,_,_ in m)+f" | {max(x[2] for x in m)} | {max(float(x[3]) for x in m):.0f} % |")
def second():
    "one-to-one comparison of two determinations of the lists (compare_lists.py); the wide lists at d/R = 6 (C = 0.95) are compared with the same second lists and are not in the sum"
    print("| d/R | sector | first list | zeros compared: k <= 1e4 / windows, K = 1.15e4 to 1.15e6 / above | missing in the second list | missing in the first list | groups of zeros closer than 4e-3 | median distance | largest distance | zeros with distance > 1e-3 / > 2e-3 |\n"+"|---"*10+"|"); S=[0,0,0]; L=('full_1e4','log_4_5','log_4_6','log_5_6','ext_6_7'); e=lambda v:f"{v:.0e}".replace('e-0','e-'); n2=0; far=[0,0]
    for q,k,w,sec in ((6,'second','C = 0.70',SEC),(6,'wide','C = 0.95 (not in the sum)',('A2','E')),(8,'second','C = 0.56',SEC),(10,'second','C = 0.47',SEC)):
        for s in sec:
            R={}
            for r in L:
                f=f"{D}out/s3_compare_{k}_{'' if k=='wide' else f'd{q}_'}{s}_{r}.txt"
                if os.path.exists(f) and 'exit code 0' in open(f).read(): R[r]=re.search(r'\): (\d+) zeros of the first list .*? compared, (\d+) of the second; median distance (\S+), 99\.9 % \S+, largest (\S+);.*?\n   one to one in all clusters except (\d+); more zeros in the first list: (\d+); more zeros in the second list: (\d+); clusters with several zeros of both lists: (\d+)',open(f).read()).groups()+re.search(r'farther apart than 1e-3: (\d+), than 2e-3: (\d+)',open(f).read()).groups()
            if not R: continue
            N=[sum(int(R[r][0]) for r in g if r in R) for g in (L[:1],L[1:4],L[4:])]; a,b,c=[sum(int(v[x]) for v in R.values()) for x in (5,6,7)]; count=k=='second'; g=[sum(int(v[x]) for v in R.values()) for x in (8,9)]
            if count: S=[S[0]+sum(N),S[1]+a,S[2]+b]; n2+=c; far=[far[0]+g[0],far[1]+g[1]]
            print(f"| {q} | {s} | {w} | "+' / '.join(str(v) if v else '.' for v in N)+f" | {a} | {b} | {c} | {e(max(float(v[2]) for v in R.values()))} | {e(max(float(v[3]) for v in R.values()))} | {g[0]} / {g[1]} |")
    print(f"| all | | | {S[0]} | {S[1]} | {S[2]} | {n2} | | | {far[0]} / {far[1]} |")
def corr(name='s5_sector_correction_d%d'):
    R=[[x.strip() for x in l.split('|')[1:-1]] for l in open(f'{D}out/{name%d}.txt').read().split('\n') if l.startswith('|')]; h=R[0]; c=(d-2)/(4*3.141592653589793)
    print(f"| C | N_E/2 - N_A2 (pred. c) | N_T2 - N_T1 (2c) | N_E/2 - N_T1/3 (c/3) | N_T2/3 - N_E/2 (c/3) | N_A1 - N_A2 (2c) | trace C3 | trace C2 | trace S4 |\n|"+'---|'*9)
    for r in R[2:]: q=dict(zip(h,r)); print(f"| {float(r[0]):g} | "+' | '.join(f"{float(q[n]):.3f}" for n in ('E/2-A2','T2-T1','E/2-T1/3','T2/3-E/2','A1-A2'))+" | "+' | '.join(f"{float([v for n,v in q.items() if n.startswith(g)][0]):+.3f}" for g in ('C3','C2','S4'))+" |")
def exl():
    T={}; cur=None
    for l in open(f'{D}out/s4_exact_vs_semiclassical_d{d}.txt'):
        m=re.match(r'exact_d\d+_(\w+?)_(\S+)\.npz: (\d+) exact, matched (\d+), median k\|diff\|=(\S+); unmatched exact \[(.*?)\], semiclassical \[(.*?)\]  \[(\S+)\]',l)
        if m: cur=(m[1],m[2]); T[cur]=dict(n=m[3],ok=m[4],med=m[5],ue=m[6].replace('(','').replace(')','').replace('j','i'),us=m[7].replace('(','').replace(')','').replace('j','i'),r={}); continue
        m=re.match(r'\s+(\d+)<k<=(\d+)\s+n=\s*(\d+)\s+k\*Re diff: median (\S+) \[.*?\]\s+k\*Im diff: median (\S+),',l)
        if m and cur: T[cur]['r'][(int(m[1]),int(m[2]))]=(int(m[3]),m[4],m[5])
    return T
def exact():
    T=exl(); print("| sector | list | exact poles | matched one-to-one | median k*abs(diff) | exact poles without partner | semiclassical zeros without partner |\n|---|---|---|---|---|---|---|"); a=b=0
    for (s,w),q in sorted(T.items(),key=lambda t:(t[0][0]=='A1',not t[0][1].startswith('0_'),float(t[0][1].split('_')[0]),(SEC+('A1',)).index(t[0][0]))): a+=int(q['n']); b+=int(q['ok']); print(f"| {s} | {w.replace('_','-') if '_' in w else 'near '+w} | {q['n']} | {q['ok']} | {q['med']} | {q['ue'] or 'none'} | {q['us'] or 'none'} |")
    print(f"| all | | {a} | {b} | | | |")
def shift():
    T=exl(); K=sorted({k for q in T.values() for k in q['r']}); print("| sector | "+' | '.join(f"{a}-{b}" if a<400 else "near 500 and above" for a,b in K)+" |\n|"+'---|'*(len(K)+1))
    for part,x in (('Re',1),('Im',2)):
        for s in SEC+('A1',):
            if not any(t[0]==s for t in T): continue
            row=[]
            for k in K: v=[q['r'][k] for t,q in T.items() if t[0]==s and k in q['r']]; row.append(' / '.join(f"{y[x]} ({y[0]})" for y in v) or '.')
            print(f"| {s}, k*{part}(diff) | "+' | '.join(row)+" |")
for n,f in (('main',main),('onep',onep),('self',selfs),('rob',rob),('ratio',ratio),('strip',strip),('conv',conv),('corr',corr),('exact',exact),('shift',shift),('free',free),('mirror',mirror),('mirror2',mirror2),('second',second),('tied',tied),('common',common),('abscount',abscount),('steps',steps),('phase',phase),('levels',levels),('positions',positions),('stripsteps',stripsteps),('first',first),('first2',first2),('firstlarge',firstlarge),('k1000',k1000),('firstcount',firstcount),('firstmemory',firstmemory),('scan',scan),('strippairs',strippairs),('sens',sens),('low',low),('onepmean',onepmean),('result',result),('const',const),('excl',excl),('oos',oos),('farpred',farpred),('sums',sums),('wide',lambda:variant('wide')),('ext',lambda:variant('ext')),('wide_ext',lambda:variant('wide_ext'))):
    if which==n or which=='all' and n not in ('wide','ext','wide_ext','oos'): print(f"\n[{n}]" if which=='all' else '',flush=True); f()
