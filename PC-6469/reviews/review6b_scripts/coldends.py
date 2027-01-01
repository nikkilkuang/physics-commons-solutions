"""318 solutions with 0.01<=z<0.1: is there a colder solution with z<0.01 on the same line (Omega1,Omega2), (a) in the same run, (b) in any run of the same family?   usage: python3 -I coldends.py DATA_DIR"""
import json,glob,os,re,sys
D=sys.argv[1]; z=lambda r:r['xi2']*min(1,r['S']**(2/3)); good=lambda r,m:r['kerr']<1e-3 and z(r)<m and max(r.get('axes',[0]))<5e-3
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'own.py')).read().split('def z(r)')[0]
ns={}; exec(src,ns); RING,SAT=ns['RING'],ns['SAT']
RES=re.compile(r'(Q|W|ZA|A140|A150|A170|A200|A240|A280|A350)')
def run(tags,name):
    use=[]; bad=[]
    for t in tags:
        if RES.match(t): continue
        L=[json.loads(l) for l in open(os.path.join(D,t+'.jsonl'))]; i=0
        while i<len(L) and not good(L[i],.1): i+=1
        M=[]
        for r in L[i:]:
            if not good(r,.1): break
            if M and all(abs(M[-1][k]-r[k])<1e-9 for k in ('kap','O1','O2')): M[-1]=r; continue
            M.append(r)
        for r in M: (use if z(r)<.01 else bad).append((t,r['kap'],r['O1'],r['O2'],z(r),r['S']))
    same=lambda a,b:abs(a[2]-b[2])<1e-4 and abs(a[3]-b[3])<1e-4
    A=[b for b in bad if any(u[0]==b[0] and same(u,b) and u[1]<b[1]-1e-6 for u in use)]
    B=[b for b in bad if any(same(u,b) and u[1]<b[1]-1e-6 for u in use)]
    print(name,'used',len(use),' z>=0.01:',len(bad),' colder used solution on the same line in the same run:',len(A),' in any run:',len(B))
    from collections import Counter
    print('   runs:',Counter(b[0] for b in B).most_common(30)); print('   same run:',[(b[0],round(b[1],3),round(b[2],4),b[3],round(b[4],4)) for b in A][:12])
run(RING,'rings'); run(SAT,'Saturns')
