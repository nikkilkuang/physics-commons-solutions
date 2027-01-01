"""Tables of solution.md that are printed from the stored output of a validation program:
stored_tables.py tau    tau_alpha of the scalar model (section 1.3; data/validate_s0.json, made by: validate_s0.py out.json 64 20)
stored_tables.py ttau   tau_alpha of the tensorial model (section 6.1; data/validate_tensor_comp5_L{64,128}.json, made by validate_tensor.py)
stored_tables.py const  constants of Theorem 1 (Appendix A.3; data/theorem_constants_all_L.txt, made by theorem_constants.py)
stored_tables.py long   scalar model, e = 0: long runs and runs with other starts (section 5.1; data/guided_E0_long.json, made by scan_guided.py)
stored_tables.py prop   scalar model, e = 0: old and improved event proposals (section 4.2; data/proposals_test.json, made by scan_guided.py)
stored_tables.py unit   tensorial model, e = T, where s = 0 and k = k(0) exactly (Appendix E.7; data/tensor_unit_test.json, made by scan_tensor.py)"""
import sys,os,re,json,math
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); w=sys.argv[1]
def v(x,e):
    """x(e) with two digits of the error; powers of ten from 10^4 on"""
    q=int(math.floor(math.log10(x))) if x>=1e4 else 0; x,e=x/10**q,e/10**q; d=max(0,1-int(math.floor(math.log10(float('%.1e'%e))))); s='%.*f(%s)'%(d,x,'%.0f'%(e*10**d) if e<.995 or d==0 else '%.*f'%(d,e)); return s+('e%d'%q if q else '')
if w=='tau':
    R=json.load(open(os.path.join(D,'validate_s0.json'))); print('| T | τ_α (this work) | published | ratio |\n|---|---|---|---|')
    for T,r in R.items(): x=r['ref']; print('| %.3f | %s | %s | %.3f(%.0f) |'%(float(T),v(r['tau'],r['err']),'%.4g'%x if x<1e4 else '%.4ge%d'%(x/10**int(math.log10(x)),int(math.log10(x))),r['tau']/x,1e3*r['err']/x))
if w=='ttau':
    A,B=[{r['T']:r for r in json.load(open(os.path.join(D,'validate_tensor_comp5_L%d.json'%L)))} for L in (128,64)]; print('| T | τ_α, L = 128 (this work) | published | ratio, L = 128 | ratio, L = 64 |\n|---|---|---|---|---|')
    for T,r in A.items(): q=int(math.log10(r['ref'])); print('| %.3f | %s | %.3ge%d | '%(T,v(r['tau'],r['err']),r['ref']/10**q,q)+' | '.join('%.3f(%.0f)'%(s['tau']/s['ref'],1e3*s['err']/s['ref']) for s in (r,B[T]))+' |')
if w=='const':
    print('| L | C_J | C₁ | C₂ | C | \\|B\\|C | log(\\|B\\|C) |\n|'+'---|'*7)
    for l in open(os.path.join(D,'theorem_constants_all_L.txt')):
        m=re.match(r'L=\s*(\d+) .*C_J=([\d.]+).*C_1=([\d.]+) C_2=([\d.]+).* C=([\d.]+) \|B\|C=(\d+) ln=([\d.]+)',l)
        if m and int(m[1]) in (6,8,16,32,64): print('| %s | %s | %s | %s | %s | %s | %.2f |'%(*m.groups()[:6],float(m[7])))
rd=lambda n:json.load(open(os.path.join(D,n))); tt=lambda T:'∞' if T is None else '%g'%T
if w=='long':
    print('| T | L | M | events per site | X/N at the start | log ρ̃ | T k(s*⁻)/r₀ | X/N at the end |\n|'+'---|'*8)
    for r in sorted(rd('guided_E0_long.json'),key=lambda r:(r['L'],r['T'] or 99,r['u0'])): print('| %s | %d | %d | %g | %g | %.4f(%.0f) | %.3f | %.2f |'%(tt(r['T']),r['L'],r['M'],r['nu'],r['u0'],r['lnrho'],max(1,1.5e4*r['err']),r['kT'],r['q'][1]))
if w=='prop':
    G={}; [G.setdefault((r['nc']<0,r['M']),[]).append(r) for r in rd('proposals_test.json')]; print('| proposals | M | runs | log ρ̃ | T k(s*⁻)/r₀ |\n|'+'---|'*5); m=lambda x:sum(x)/len(x); sd=lambda x:(sum((q-m(x))**2 for q in x)/max(1,len(x)-1)/len(x))**.5
    for (n,M),v in sorted(G.items()): l=[r['lnrho'] for r in v]; print('| %s | %d | %d | %.4f(%.0f) | %.3f |'%('improved' if n else 'old',M,len(v),m(l),max(1,1e4*sd(l)),m([r['kT'] for r in v])))
if w=='unit':
    K={r['T']:r['k16'] for r in rd('k0_table.json') if r['model']=='tensor'}; print('| T | M | (α₁, α₂) | factor of the one-body part | s | k/k(0) |\n|'+'---|'*6)
    for r in sorted(rd('tensor_unit_test.json'),key=lambda r:(r['a2']==0,r['T'],r['aq'],r['M'])): print('| %g | %d | (%.2f, %.2f) | %g | %.4f(%.0f) | %.3f |'%(r['T'],r['M'],r['alpha'],r['a2'],r['aq'],r['lnrho']+math.log(r['T']),max(1,1e4*r['err']),r['kT']/r['T']/K[r['T']]))
