"""Mutation test of inclusion.py (evidence for solution.md, section 10; not part of the proof).
Plants one programming error at a time in a temporary copy of the C++ sources and counts the violations that the inclusion test finds."""
import os,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
S=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); T=tempfile.mkdtemp()
M=[("sine/cosine: maxima and minima inside the interval ignored","iv.hpp","if (hits(x.lo, x.hi, m)) {","if (false) {"),
("square of an interval containing 0: lower end not 0","iv.hpp","double n = (a.lo <= 0 && a.hi >= 0) ? 0 : std::min(l, h);","double n = std::min(l, h);"),
("only the first cell of s used","inner.cpp","for (int j = j0 + 1; j < j1; j++) { b1 = hull","for (int j = j1; j < j1; j++) { b1 = hull"),
("lower bound for Q2 too large","model.hpp","I(0.35) * g","I(-0.35) * g"),
("Legendre bound for h too small","model.hpp","a = cut(a, -Bh, Bh);","a = cut(a, -0.3 * Bh, 0.3 * Bh);"),
("neck lemma: factor 1/2 forgotten","model.hpp","double th = dn(0.5 * dn(std::sqrt(g.lo)));","double th = dn(1.5 * dn(std::sqrt(g.lo)));"),
("difference quotient: only the end part of the segment","inner.cpp","I((double)i / m, (double)(i + 1) / m) * t","I(1) * t"),
("sign of the h_phi term in F (outer)","model.hpp","+ tid / I(4)","- tid / I(4)"),
("tide derivative e with wrong sign (inner DQ)","inner.cpp","qi = qi + c * g.hfR;","qi = qi - c * g.hfR;"),
("coefficient 16P -> 15P in G (outer)","model.hpp","I G = o - I(16) * p3","I G = o - I(15) * p3"),
("cut-off radius of the empty test too large","model.hpp","double lim = dn(dn(T1CUT * T1CUT) * x2.lo);","double lim = dn(dn(4 * T1CUT * T1CUT) * x2.lo);")]
dirs=[]
for n,(name,f,a,b) in enumerate(M):              # builds one after the other (parallel zig processes block each other)
    d='%s/m%02d'%(T,n); os.makedirs(d,exist_ok=True); s=open(S+'/'+f).read(); assert s.count(a)==1,(name,s.count(a))
    for g in ('iv.hpp','model.hpp','orbit.hpp','inner.cpp','outer.cpp','probe.cpp','inclusion.py','build.sh'): shutil.copy(S+'/'+g,d)
    if not os.path.exists(d+'/num'): os.symlink(S+'/num',d+'/num')
    open(d+'/'+f,'w').write(s.replace(a,b)); r=subprocess.run(['./build.sh','probe.cpp'],cwd=d,capture_output=True,text=True); assert r.returncode==0,r.stderr[:500]; dirs.append(d)
def t(d): return subprocess.run([sys.executable,'inclusion.py','600','21'],cwd=d,capture_output=True,text=True).stdout.splitlines()
with ThreadPoolExecutor(5) as ex:
    for (name,*_),o in zip(M,ex.map(t,dirs)):
        v=[l.split('violations ')[1].split(';')[0] for l in o if ' violations ' in l and not l.startswith('total')]; print("%-62s violations (outer, inner, tide; tiny, wide, mixed): %s  %s"%(name,v,'detected' if any(int(q) for q in v) else 'NOT DETECTED'),flush=True)
