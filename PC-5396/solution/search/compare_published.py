"""Do published inequalities with more than four variables exclude one of the nine types that no four-variable inequality excludes (solution.md, section 6)?
Exact search over all groupings (each variable of the inequality is replaced by a subset of {1..5}, also the empty set, overlaps allowed) for
(1) the 53 auxiliary inequalities with five or six variables that are printed inside the proofs of R. Dougherty, C. Freiling, K. Zeger, arXiv:1104.3602
    (list AUX below in the notation of that paper: 3b.dr.a means 3 I(b;dr|a); the name is the inequality in whose proof it is printed; some coincide up to relabelling);
(2) the 13-variable inequality (S) of Physics Commons issue #10743 (file proof.md of its repository, commit 0a8463de).
Used only for the comparison with the literature (sections 5.2 and 7), not in the proofs.  Controls: 20 linear orbits (minimum 0) and 6 orbits excluded by ZY.  The latter
violate (S) already with L=ABpstu empty (then (S) contains the Zhang-Yeung inequality); so the search for (S) is also compared with brute force on functions that need a nonempty L.
usage: python3 compare_published.py "C compiler command" [processes]          (about 1 minute on 16 cores)"""
import json,os,random,re,subprocess,sys,tempfile,time
from functools import reduce
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','enum'))
from shannon import CARDLEX
AUX="""two copies, Lemma: -a.b. +a.b.c +a.b.d +c.d. +a.d.r +a.r.d +d.r.a
3.1 L: -2a.b. +ab.r. +a.b.c +a.b.d +2a.b.cr +2a.b.dr +a.c.b +a.d.b +b.c.a +b.d.a +c.d. +2c.d.r
3.2 L: -2a.b. +a.b.c +a.b.d +3a.b.r +2a.r.b +a.r.s +c.d. +b.r.a +b.s. +d.rs.ac
3.3 L: -2a.c. +3a.c.r +c.d. +2c.r.a +c.s. +a.b.d +a.r.c +a.r.s +a.cs.b
3.4 L: -a.d. +a.b.cr +a.d.s +a.d.r +a.d.br +2a.r.d +c.d.r +d.r.a +c.s.abr +r.s.
3.5 L: -a.b. +2b.dr.a +2a.dr.b +2a.b.dr +c.d. +a.b.c +a.b.ds +r.s.d
3.6 L: -2a.d. +a.b.c +ar.d.b +a.d.s +3a.d.r +2a.r.d +c.d. +d.r.a +c.s.abr +r.s.
3.7 L: -a.b. +3a.cr.b +3b.cr.a +2a.b.cr +a.b.dr +a.b.cs +a.b.ds +c.d.r +c.d.s +r.s.
3.8 L: -2a.c. +a.b.d +3ad.c.r +a.r.b +a.r.c +a.r.s +bd.s.ac +c.d. +c.r.ad +c.s.
3.9 L: -a.b. +3b.dr.a +3a.dr.b +a.b.cr +2a.b.dr +a.b.cs +a.b.ds +c.d.r +c.d.s +r.s.
3.10 L: -a.b. +a.br.d +3a.b.cr +a.b.cs +a.cr.b +b.c.rs +b.r.ac +c.d. +c.s.a +d.s.abc +r.s.c
3.11 L: -a.b. +2a.b.c +c.d. +2a.bc.r +c.r.a +a.r.bc +d.r.bc +a.b.ds +r.s.d
3.12 L: -a.b. +a.br.c +cd.r.b +a.d.b +c.d. +b.r.ad +d.r.b +3a.b.dr +d.s.a +a.b.ds +r.s.d +b.d.rs
3.13 L: -b.c. +a.b.c +a.b.d +cr.d. +a.r.c +c.r.ab +abd.r.c +3b.c.ar +a.s.b +c.s.a +a.s.r +b.r.as +a.c.brs
3.14 L: -b.c. +a.c.b +a.b.d +c.d. +a.r.b +b.r.ac +3b.c.ar +ad.r.b +c.r.bd +c.s.a +a.b.cs +a.s.r +b.r.as
3.15 L: -a.b. +2a.bs.c +b.c.a +a.b.d +c.d. +c.r.b +c.s.a +a.s.bc +a.b.cs +r.s.c +a.c.rs
3.16 L: -a.b. +a.b.c +a.d.b +c.d. +r.ac.b +d.r.b +3a.b.dr +b.r.ad +d.r.bc +d.s.a +a.b.ds +r.s.d +b.d.rs
3.17 L1: -a.b. +2a.brs.d +a.s. +a.br.cs +c.d.s +b.c.rs +d.r.as +a.d.brs
3.17 L2: -2a.b. +2a.br.c +5a.br.d +a.dr.b +2c.d. +2b.c.r +d.r.a +2a.d.br
3.18 L1: -a.b. +a.b.c +a.b.d +c.d. +a.d.r +a.r.d +d.r.a
3.18 L2: -2a.b. +2a.b.c +2a.b.d +2c.d. +a.c.r +a.r.c +c.r.a +a.d.r +a.r.d +d.r.a
3.19 L1: -a.b. +a.br.c +2a.br.d +c.d. +b.c.r +d.r.a +a.d.br
3.19 L2: -2a.b. +a.b.c +a.b.d +2c.d. +a.c.r +a.r.c +c.r.a +b.c.r +a.br.c +d.r.a +a.d.br +2a.br.d
3.20 L1: -2a.c. +2brs.c.a +2a.b.d +c.d. +2abs.c.r +a.r.c +a.c.br +2c.r.bd +c.ds. +a.s.bcd +a.r.cs +as.c.br +d.s.abr +d.r.abcs +2d.s.abcr
3.20 L2: -3a.b. +3a.br.c +2a.cr.b +2br.c.a +5a.br.d +2a.d.b +3c.d. +a.r.c +3b.c.r +d.r.a +5a.d.br +2c.r.bd +d.r.abc
3.21 L1: -2a.b. +a.bs.c +2a.br.d +2c.d. +b.c.r +a.br.c +d.r.a +a.ds.br +b.c.s +d.s.a +a.dr.bs +2a.brs.d +2c.s.bdr +c.r.abds +c.s.abdr
3.21 L2: -3a.c. +2a.cr.b +4a.br.d +3c.d. +8a.c.r +a.r.c +2c.r.a +2b.c.r +a.r.d +d.r.a +2a.d.br +d.r.abc
3.22 L1: -a.c. +a.brs.d +c.d. +cd.r.a +a.bs.dr +ab.c.s +d.s.a +a.dr.bs +c.r.abds +c.s.abdr
3.22 L2: -2a.c. +a.cr.b +2br.c.a +a.b.d +2c.d. +2cd.r.a +a.b.cr +5a.c.br +a.b.dr +a.d.br +a.br.d +d.r.ab +d.r.abc
3.23 L1: -3a.c. +a.crs.b +bs.c.a +a.b.d +c.d. +2a.bs.cr +5a.c.br +2c.br.a +2a.b.dr +d.r.ab +2c.dr. +a.br.cs +c.s.ad +3ad.s.bcr +2d.s.bcr +d.r.abcs
3.23 L2: -4a.c. +a.cr.b +3br.c.a +a.b.d +2c.d. +2a.b.cr +6a.c.br +4a.b.dr +10a.d.br +a.br.d +b.d.ar +d.r.ab +2c.dr. +c.r.ad +d.r.ac +d.r.abc
3.24 L1: -3a.d. +2a.b.c +3a.brs.d +3c.d. +a.brs.c +d.r.a +c.ds.r +2a.bdr.s +2d.s.a +3a.dr.bs +2d.s.bc +a.bd.rs +a.b.drs
3.24 L2: -4a.c. +4a.br.c +a.cr.b +a.b.d +3c.d. +a.r.c +11a.c.br +2b.c.ar +2d.r.a +a.b.dr +3a.d.br +6a.br.d +d.r.ab +c.d.r +d.cr. +2d.r.bc
3.25 L1: -2a.b. +2a.b.c +2b.d.a +2c.d. +d.ar.b +d.r.ac +a.b.drs +2a.brs.d +2a.rs.bd +a.bs.dr +d.ars.b +d.rs.ac
3.25 L2: -3a.b. +2a.c.b +2c.d. +5a.cr.b +5a.br.c +b.c.ar +a.b.dr +2a.dr.b +3a.br.d +b.d.ar +d.br.a +d.cr. +2d.r.ac
3.26 L1: -2a.c. +2c.d. +a.c.br +2d.r.a +a.c.bs +r.s.abc +s.dr.a +a.b.drs +2a.bd.rs +4a.brs.d +c.ds.r
3.26 L2: -2a.b. +2a.b.c +2c.d. +c.r.a +c.r.b +2a.b.cr +2c.r.ab +c.br.a +5c.ar.b +2d.r.a +a.b.dr +2a.d.br +4a.br.d +c.d.r
3.27 L1: -a.b. +c.d. +a.b.cs +b.as.d +c.rs.a +a.brs.c +a.bcs.r +d.r.bcs +d.r.abcs
3.27 L2: -2a.c. +a.c.b +a.b.d +2c.d. +c.r.a +a.b.cr +2a.bc.r +d.r.a +a.b.dr +4a.d.br +3a.br.d +c.d.r +d.r.bc +d.r.abc
3.28 L1: -a.brs. +a.rs. +c.s.br +2a.b.crs +b.c.ars +c.as.br +a.b.drs +c.d.rs
3.28 L2: -2a.d. +2a.b.cr +a.c.br +b.c.ar +a.b.dr +4a.d.br +b.d.ar +d.br.a +2d.cr.
3.29 L1: -2a.b. +2a.b.c +a.b.cr +a.b.dr +c.dr. +a.b.crs +2c.rs.ab +2c.brs.a +2c.ars.b +a.b.drs +c.drs.
3.29 L2: -3a.b. +3a.b.c +a.b.cr +a.c.br +b.c.ar +3c.r.ab +c.br.a +c.ar.b +d.r.a +d.r.b +4a.b.dr +2d.br.a +2d.ar.b +3c.dr.
3.30 L1: -a.s. +a.r. +a.b.cr +a.d.br +c.d.r +a.r.s +2a.s.dr +d.s.ar
3.30 L2: -2a.c. +2a.r. +a.b.cr +4a.c.br +a.br.c +b.c.ar +3a.b.dr +a.d.br +2c.d.r
3.31 L1: -a.b. +a.b.c +a.b.d +c.d. +a.d.s +a.s.d +d.s.a
3.31 L2: -3a.c. +2a.b.c +2a.d.b +3c.d. +6a.c.r +a.r.c +c.r.a +5a.r.d +d.r.a
3.32 L1: -a.c. +c.d. +r.cd.a +c.s.a +b.d.s +a.bs.d +2a.cr.bs +a.bs.cr +d.r.abcs +d.s.abcr
3.32 L2: -2a.c. +2c.d. +a.b.cr +2a.c.br +c.ar.b +a.b.dr +4a.d.br +2a.br.d +2d.br.a +2r.cd.a +d.r.abc
3.33 L1: -a.b. +a.b.c +a.b.d +c.d. +a.c.s +a.s.c +c.s.a
3.33 L2: -3a.c. +2a.b.c +2a.d.b +3c.d. +5a.c.r +c.r.a +a.d.r +6a.r.d +d.r.a
3.34 L1: -3a.d. +a.b.c +c.d. +2a.b.cr +c.r.ab +a.d.br +a.dr.b +2d.br.a +2d.cr. +d.bs.a +d.s.ac +a.br.ds +4a.ds.br +2a.bs.dr +2c.s.bdr +c.r.abds +3c.s.abdr
3.34 L2: -4a.c. +b.d.a +2c.d. +2a.b.cr +13a.c.br +c.br.a +c.ar.b +d.r.a +4a.b.dr +3a.d.br +2a.br.d +2d.br.a +2c.dr. +2d.r.ac +r.cd.ab"""
L6='abcdrs'; N13='ABCabcopqrstu'
def expand(text):
    d={}
    for t in text.split():
        m=re.fullmatch(r'([+-]?)(\d*)([a-s]+)\.([a-s]+)\.([a-s]*)',t); c=int(m[2] or 1)*(-1 if m[1]=='-' else 1); X,Y,Z=(sum(1<<L6.index(x) for x in set(s)) for s in m.groups()[2:])
        for k,v in ((X|Z,c),(Y|Z,c),(X|Y|Z,-c),(Z,-c)):
            if k: d[k]=d.get(k,0)+v
    return {k:v for k,v in d.items() if v}
def vec(h):
    f=[0]*32
    for m,x in zip(CARDLEX,h): f[m]=x
    return f
def value6(f,q,g): return sum(c*f[reduce(int.__or__,(g[i] for i in range(6) if m>>i&1),0)] for m,c in q.items())
def value13(f,g):
    v=dict(zip(N13,g)); v['L']=reduce(int.__or__,(v[x] for x in 'ABpstu')); k=lambda s: f[reduce(int.__or__,(v[x] for x in s))]
    left=2*(k('c')+k('cL')-k('L'))+2*(k('o')+k('CL')-k('L'))+(k('a')+k('qL')-k('L'))+(k('pqr')+k('aL')-k('L')-k('abp')+k('ab'))+4*(k('cCq')+k('cL')-k('L'))+(k('cCr')+k('cL')-k('L'))
    right=3*(k('cCs')+k('ocs')-k('s'))+3*(k('cqt')+k('act')-k('t'))+3*(k('CqA')+k('oaA')-k('A'))+(k('cru')+k('bcu')-k('u'))+(k('CrB')+k('obB')-k('B'))
    return right-left
def job(t):
    exe,kind,h,text=t; f=vec(h); out=list(map(int,subprocess.run([exe,kind],input=' '.join(map(str,f))+'\n'+text,capture_output=True,text=True,check=True).stdout.split()))
    return out[0],out[1:]
if __name__=='__main__':
    t0=time.time(); cls=json.load(open(os.path.join(H,'../data/classification.json'))); by={e['bbs']:e for e in cls}; random.seed(1); name=lambda e:(e['certificate'] or {}).get('name')
    nine=[333,346,419,492,612,973,981,1000,1313]; lin=random.sample([e['bbs'] for e in cls if e['status']=='entropic' and e['bbs']],20); zy=random.sample([e['bbs'] for e in cls if name(e)=='ZY'],6)
    Q=[(l.split(':')[0],expand(l.split(':')[1])) for l in AUX.strip().split('\n')]; assert len(Q)==53
    with tempfile.TemporaryDirectory() as D:
        exe=os.path.join(D,'cp'); subprocess.run(sys.argv[1].split()+['-O3','-march=native','-o',exe,os.path.join(H,'compare_published.c')],check=True)
        for H12 in ((5,12,30),(9,10,26),(13,4,25)):                    # h({1}), h({2}), h({1,2}) of a function of the labels 1, 2; with L empty the minimum would be only -26, -14, -16
            h=[((0,)+H12)[m&3] for m in CARDLEX]; b=int(subprocess.run([exe,'brute'],input=' '.join(map(str,vec(h))),capture_output=True,text=True,check=True).stdout)
            m,g=job((exe,'13',h,'')); assert m==b==value13(vec(h),g); print('control of the search for (S): function',H12,'minimum',m,'= brute force over all groupings')
        line=lambda q: '%d %s\n'%(len(q),' '.join('%d %d'%(c,m) for m,c in q.items()))
        J=[(b,n,(exe,'6',by[b]['h'],line(q))) for b in nine+lin+zy for n,q in Q]+[(b,'(S)',(exe,'13',by[b]['h'],'')) for b in nine+lin+zy]
        with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 14) as P: R=P.map(job,[j[2] for j in J],chunksize=1)
    neg={}; D=dict(Q)
    for (b,n,_),(m,g) in zip(J,R):
        f=vec(by[b]['h']); assert (value13(f,g) if n=='(S)' else value6(f,D[n],g))==m           # the reported instance has the reported value
        if m<0: neg.setdefault(b,[]).append((n,m,[''.join(str(i+1) for i in range(5) if x>>i&1) or '-' for x in g]))
    print('nine types, violated auxiliary inequalities of arXiv:1104.3602 and (S):',{b:neg.get(b,[]) for b in nine})
    print('controls: linear orbits with a negative value: %d of %d ; orbits excluded by ZY: number of violated inequalities %s'%(sum(b in neg for b in lin),len(lin),[len(neg.get(b,[])) for b in zy]),' time %.0f s'%(time.time()-t0))
    assert [b for b in nine if b in neg]==[981] and [x[:2] for x in neg[981]]==[('3.11 L',-1),('3.20 L1',-2)] and not any(b in neg for b in lin) and all(b in neg and neg[b][-1][0]=='(S)' for b in zy); print('the statements in solution.md are confirmed')
