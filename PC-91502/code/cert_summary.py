# summary of the certificate output files: usage cert_summary.py [glob]
import re,glob,sys,itertools
pat=re.compile(r'd=(\d) \((\d+), (\d+), (\d+)\): verified boxes (\d+) \(spread ([\d.e+-]+)\) lambda=([\d.]+) C=([\d.]+) r=\(([^)]*)\) \| min rel dU ([\d.e+-]+) \(n=(\d+)\) rel dD2 ([\d.e+-]+) g/r1 ([\d.e+-]+) \| boxes (\d+) time ([\d.]+)')
for d in (2,3):
    rows=[];bad=[];md=set()
    for f in sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/data/cert_final/cert16')+f'_d{d}_*.txt')):
        for l in open(f):
            if l.startswith('code md5'): md.add(l.split()[2]); continue
            m=pat.match(l)
            if m: rows.append(m.groups())
            elif 'zeros of b_1' not in l and l.strip(): bad.append(l.strip()[:150])
    T={tuple(map(int,r[1:4])) for r in rows}; M=max(t[2] for t in T); miss=set(itertools.combinations(range(1,M+1),3))-T
    print(f'd={d}: branches 1..{M}, index triples decided {len(T)} of {M*(M-1)*(M-2)//6}, missing {len(miss)}, other lines {bad}, code md5 {sorted(md)}')
    print('   largest cluster spread',max(float(r[5]) for r in rows),' surviving boxes per triple <=',max(int(r[4]) for r in rows),' boxes examined',sum(int(r[13]) for r in rows),' cpu seconds %.0f'%sum(float(r[14]) for r in rows))
    print('   min rel gap of U_n',min((float(r[9]),r[1:4],'n='+r[10]) for r in rows),'\n   min rel gap of D_2',min((float(r[11]),r[1:4]) for r in rows),'\n   min g/r_1',min((float(r[12]),r[1:4]) for r in rows),'\n   lambda in',(min(float(r[6]) for r in rows),max(float(r[6]) for r in rows)))
