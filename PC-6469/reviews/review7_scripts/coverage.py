import re,sys,json,numpy as np; sys.path.insert(0,'scratch/r7/scripts'); import marks as M
T=open('scratch/review7/solution/data/checks/check_lines.txt').read(); rg,st=T.split('black Saturns in equilibrium, Omega1 varies')[0],'black Saturns'+T.split('black Saturns in equilibrium, Omega1 varies')[1]
def cov(t):
    C={}
    for m in re.finditer(r'\(([\d.]+),([\d.]+)\)-\(([\d.]+),([\d.]+)\): kappa=([\d.]+)-([\d.]+);',t):
        for k in ((float(m[1]),float(m[2])),(float(m[3]),float(m[4]))): C.setdefault(k,[]).append((float(m[5]),float(m[6])))
    return C
for name,t,f in (('RINGS',rg,'rows_rings.json'),('SATURNS',st,'rows_saturns.json')):
    R,_=M.load(f); G=M.lines(R); C=cov(t); print(name,'lines with at least 4 kappa values; kappa range, kappa of the maximum, range of the second test')
    n0=n1=0; miss=[]; part=[]
    for k,L in sorted(G.items()):
        q=sorted({round(r['kap'],4) for r in L})
        if len(q)<4 or q[-1]/q[0]<1.2: continue
        a,m,c,_=M.mark(L); kk=next((x for x in C if abs(x[0]-k[0])<6e-3 and abs(x[1]-k[1])<1e-6),None); w=C.get(kk); n0+=1
        if not w: miss.append((k,'max %.4f at %.3f'%(m['ratio'],m['kap']))); continue
        lo=min(x[0] for x in w); 
        if lo>m['kap']*1.01: part.append((k,'max %.4f at %.3f, line down to %.3f, test down to %.3f'%(m['ratio'],m['kap'],q[0],lo)))
    print(n0,'lines; not in the second test at all:'); [print('   ',*x) for x in miss]; print('test does not reach the maximum:'); [print('   ',*x) for x in part]
