import re,ast
sol=open('review_pack2/solution.md').read(); D='reviews/scripts2_thm3/pack/data/'
rd=lambda n: open(D+n+'.txt').read()
# branch point table
rows=[l for l in rd('mi_branch').splitlines() if l.startswith('(') and 'None' not in l]; dat={}
for l in rows:
    k,sg,v=ast.literal_eval(l); dat[(k,sg)]=(float(v[1]),float(v[0]),float(v[3]),v[4],float(v[5]),float(v[6]))
tab=sol[sol.index('Branch points of $f_0$ of $M_{\\rm I}$'):]; tab=tab[:tab.index('The real zero $f_0(t)$')]
bad=0
for l in tab.splitlines():
    c=[x.strip().strip('$') for x in l.split('|')[1:-1]]
    if len(c)==5 and c[0].isdigit():
        k=int(c[0])
        for sg,(a,b) in ((-1,(c[1],c[2])),(1,(c[3],c[4]))):
            if a=='' : print(k,sg,'empty in table; data:',(k,sg) in dat); continue
            t,s=dat[(k,sg)][:2]; ok=(f"{t:.10f}"==a and f"{s:.6f}"==b); bad+=not ok; print(k,sg,a,b,'data %.10f %.6f'%(t,s),'OK' if ok else 'MISMATCH')
print('max distance to s*:',max(v[2] for v in dat.values()),'; one turn ratio',set(v[4] for v in dat.values()),'; two turns',max(v[5] for v in dat.values()),'; k range',min(k for k,_ in dat),max(k for k,_ in dat),'; Im s>0 at arrival:',set(v[3] for v in dat.values()))
# scans
nz=nt=0; m=[]
for n in ('scan_real','scan_realL','scan_cplx','scan_cplx2','scan_cplxL'):
    r=rd(n); nt+=int(re.search(r'\((\d+) values\)',r)[1]); nz+=int(re.search(r'(\d+) zeros',r)[1]); m.append(float(re.search(r'max regularised speed=([\d.]+)',r)[1])); print(n,re.search(r'number of zeros found: \d+',r)[0], 'max|f\'|=',re.search(r"max\|f'\|=([\d.]+)",r)[1])
print('t values',nt,'zeros',nz,'max reg speed',max(m))
print('large t: total',re.search(r'total number of zeros (\d+)',rd('mii_large_t'))[1], re.findall(r"r\^\(1/2\)=([\d.]+)",rd('mii_large_t')))
r=rd('mii_real_bp'); L=[tuple(map(float,x.split(',')[:2])) for x in r.splitlines()[1].split(';')]; print('real branch points',len(L),L[:4],L[-1],'; t*-(k-1/4):',[round(t-(2*i+2-0.25),3) for i,(t,_) in enumerate(L)])
print('pencil:',re.findall(r'\[(.*?)\]',rd('mi_pencil'))[0],'sum',sum(map(int,re.findall(r'\[(.*?)\]',rd('mi_pencil'))[0].split(','))))
g=dict((int(a),float(b)) for a,b in re.findall(r'(\d+): ([\d.e+-]+)',rd('mi_pencil').splitlines()[-1])); print('gap*2^k:',{k:round(v*2**k,2) for k,v in g.items()})
