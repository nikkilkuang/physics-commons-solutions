"""Compares the files in ../results (written by run_all.sh) with the statements made in ../solution.md.  Prints PASS/FAIL per file; exit code 0 only if all pass."""
import glob, os, re, sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','results'); num=r'[-+]?\d+\.?\d*(?:e[-+]?\d+)?'; bad=0; n=0
fl=lambda s: [float(a) for a in re.findall(num,s)]
def true_only(t,k): return 'False' not in t and t.count('True')>=k
def ratios(line): return [float(a) for a in re.findall(r"'([\d.]+)'",line.split('ratio')[1])]
def c01(t): r=[abs(float(a)) for a in re.findall(r'direct 5D = (%s)'%num,t)]; return len(r)==7 and max(r)<1e-38
def c02(t): return t.count('equation: [0]')==4 and 'b3 operator check (0,0): 0 0' in t and 'structure checks (0,0): 0 0' in t and 'order 1 (b-eq): 0' in t
def c03(t):
    L=t.splitlines(); s=[ratios(l) for l in L if l.startswith('u,v,lam')]; c=[ratios(l) for l in L if l.startswith('CONTROL')]
    return len(s)==4 and all(abs(r[0]-16)<.1 and min(abs(r[1]-32),abs(r[2]-32))<.1 for r in s) and all(abs(r[1]-8)<.1 for r in c)
def c04(t): return all(k in t for k in ('h2 : 0','F2 : 0','P2 : 0','b1 : 0','L_1 b3 - S3 : 0','must vanish): [0, 0, 0, 0]'))
def c05(t): return 's-(8+lam^2) q)/(s-lam q) = 0' in t and 'Ob+1024 q^3/(3s) = 0' in t and 'check: 0' in t
def c06(t,f):
    lam1=f.endswith('_1.txt'); zero='sqrt' in f and f.endswith('1_2.txt'); un=all(abs(float(a))<1e-20 for a in re.findall(r'trace-2=(%s)'%num,t)) and t.count('trace-2')==3
    if lam1: return un and all(float(a)<1e-20 for a in re.findall(r'linear part - 1 = (%s)'%num,t))
    o=float(re.search(r'\|c tau\| = (%s)'%num,t).group(1)); return un and (o<1e-15 if zero else o>.1)
def c07(t): return '= -pi' in t and re.search(r'fixed q\):\s+0\n',t) is not None
def c08(t): return true_only(t,6) and t.count(' = 0')>=2
def c09(t):
    g=lambda k: fl([l for l in t.splitlines() if l.strip().startswith(k)][0].split(':')[1]); return all(abs(a/b-1)<2e-4 for K in (('h2 nonlinear','h2 formula'),('b3 nonlinear','b3 explicit')) for a,b in zip(g(K[0]),g(K[1])))
def c10(t): return true_only(t,19)
def passes(t,k): return 'FAIL' not in t and t.count('PASS')>=k
def c11(t): return passes(t,12)
def c12(t):
    ok=True
    for l in t.splitlines():
        if '3rd-order prediction' in l and 'g+ ' not in l:
            a,b=[complex(m.replace('(','').replace(')','').replace(' ','')) for m in re.findall(r'(?:solution|prediction) (\([^)]*\))',l)]; ok&=abs(a-b)<.03*abs(b)
    return ok
def c13(t): r=re.findall(r'residual (\S+)',t); return len(r)==14 and set(r)=={'0'} and t.rstrip().splitlines()[-2].strip().endswith('= 0')
def c14(t): return 'for all k: True' in t and 'False' not in t and float(re.search(r'on K = (%s)'%num,t).group(1))<.04
def c15(t): return t.count('= 0\n')>=6 and all(float(a)>0 for a in re.findall(r'(?:\(S-\)|H_\+>0\)|\(V-\)) = (%s)'%num,t))
def c16(t): return true_only(t,14) and '= 1 -1' in t and '(x-x_+)/(x-x_-) = 0 ;  u_S = 0' in t
def c17(t): return true_only(t,1)
def c18(t):
    L=t.splitlines(); s,c=[[ratios(l) for l in L if l.startswith(k)][0] for k in ('solution','CONTROL')]; ok=lambda r,e: all(abs(a-b)<.1 for a,b in zip(r,e)); return ok(s,(16,32,16,32)) and ok(c,(16,32,16,8))
def c19(t): m=[float(a) for a in re.findall(r'max K = (%s)'%num,t)]; return len(m)==2 and abs(m[0])<1e-6 and abs(m[1]-16/19)<1e-4
def c20(t,f):
    if '_nearmp' in f: return passes(t,1)
    if '_mp' in f: L=[fl(l.split(':')[1].replace('J1h','').replace('xi^2','')) for l in t.splitlines() if 'N=(20, 10)' in l]; return len(L)==4 and max(abs(a) for r in L for a in r)<2e-6
    if '_ode' in f: L=[fl(l.split('differences')[1].split('(')[0]) for l in t.splitlines() if 'differences' in l]; return len(L)==6 and max(abs(a) for r in L for a in r)<3e-6
    if '_pert' in f:
        L=[l for l in t.splitlines() if 'extrapolated' in l]; g=lambda l,k: float(re.search(re.escape(k)+r' (%s)'%num,l).group(1))
        return len(L)==3 and all(abs(g(l,k)-1)<e for l in L for k,e in (('M',1e-3),('Q',1e-3),('area',1e-3),('mu1/J1',3e-3))) and all(abs(g(l,'(without g_*)')-1)>.5 for l in L) and all(abs(g(l,'mu2/J2')-1)<3e-3 for l in L[1:])
    L=re.findall(r'Smarr (%s) xi\^2 (%s)'%(num,num),t); return len(L)==3 and all(abs(float(a))<1e-5 and float(b)<2e-7 for a,b in L)
def c21(t,f): return passes(t,{'A':7,'B':5,'C':7,'D':2,'E':5}[f[-5]])
def c22(t,f): lam=f[:-4].split('_')[-1]; one=f.endswith(('4_1.txt','_-1.txt')); return passes(t,3 if one else 5) and ('{0: 1}' in t if one else '{0: 10, 2: 24}' in t)
def c24(t): return passes(t,6)
def c25(t,f): return passes(t,{'A':7,'B':13,'C':7}[f.split('_')[3][0]])
def c26(t): return passes(t,8)
def c27(t,f): return 'ALL PASS' in t and passes(t,3 if 'verify' in f else 5 if '1_2' in f else 7)
def c28(t,f): return 'ALL PASS' in t and passes(t,{'A':30,'B':14,'C':8,'D':10}[f[-5]])
def c29(t): return 'ALL PASS' in t and passes(t,13)
def c30(t,f): return 'ALL PASS' in t and passes(t,{'A':8,'B':5,'C':2,'D':10,'E':26}[f[-5]])
def c31(t): return 'NOT ALL PASS' not in t and passes(t,28)
def c32(t,f): return 'ALL PASS' in t and passes(t,{'A':14,'B':5,'C':5}[f[-5]])
def c33(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':6,'B':4,'C':3}[f[-5]])
def c34(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':6,'B':2,'C':3,'D':4}[f[-5]])
def c35(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':3,'B':5}[f[-5]])
def c36(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':11,'B':5,'C':7,'D':6}[f[-5]])
def c37(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':13,'B':14,'C':5,'D':5}[f[-5]])
def c38(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':11,'B':4}[f[-5]])
def c39(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':4,'B':14,'C':8,'D':8}[f[-5]])
def c40(t,f): return 'NOT ALL PASS' not in t and 'ALL PASS' in t and passes(t,{'A':14,'B':4,'C':4,'D':2,'E':1,'F':7}[f[-5]])
def c23(t,f): return passes(t,6 if 'slopes' in f else 1)
for f in sorted(glob.glob(os.path.join(D,'*.txt'))):
    b=os.path.basename(f); t=open(f).read(); n+=1; k='c'+b[:2]
    try: ok='exit code 0' in t and (globals()[k](t,b) if k in ('c06','c20','c21','c22','c23','c25','c27','c28','c30','c32','c33','c34','c35','c36','c37','c38','c39','c40') else globals()[k](t))
    except Exception as e: ok=False; print('   ',type(e).__name__,e)
    bad+=not ok; print('PASS' if ok else 'FAIL',b)
print('%d result files, %d failed'%(n,bad)); sys.exit(bad>0 or n<int(os.environ.get('EXPECTED_RESULTS','99')))   # threshold made configurable for the subset of scripts in this package (verify/run.sh sets it)
