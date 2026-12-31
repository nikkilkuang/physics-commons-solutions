# recomputes every number of item 5 (version given as argument) from the logs / json files; usage: j_item5.py
import re,json,math
C='solution/code/'
def log(tag):
    t=open(C+f'sp_{tag}.log').read(); w={int(n):float(v) for n,v in re.findall(r"^w  n=(\d+): -ln eps = ([\d.]+)",t,re.M)}; v={int(n):float(x) for n,x in re.findall(r"^w' n=(\d+): -ln eps = ([\d.]+)",t,re.M)}
    m=re.search(r"ln lambda\(gamma\) = ([\d.]+)\s+\|ln lambda\(gamma'\)\| = ([\d.]+)\s+phi = ([\d.]+)",t); return [w[k] for k in sorted(w)],[v[k] for k in sorted(v)],tuple(map(float,m.groups())),t
rat=lambda a:[(z-y)/(y-x) for x,y,z in zip(a,a[1:],a[2:])]
for tag in 'ab':
    w,v,(L,L1,phi),t=log(tag); print('---',tag)
    print('w  :',[f'{x:.2f}' for x in w],' ratios',[f'{x:.4f}' for x in rat(w)],[f'{x:.6f}' for x in rat(w)],' lambda',f'{math.exp(L):.4f} {math.exp(L):.6f}')
    print("w' :",[f'{x:.2f}' for x in v],' ratios',[f'{x:.4f}' for x in rat(v)],[f'{x:.6f}' for x in rat(v)],' 1/lambda1',f'{math.exp(L1):.4f} {math.exp(L1):.6f}')
    print('phi from the log',phi,' -> 4 decimals',f'{phi:.4f}',' quotient of the printed logarithms',L/L1)
    print('all converged/sides:',t.count('converged True'),t.count('): True'),' number of values',len(w)+len(v),' residual',re.search(r'nine gaps (\S+)',t).group(1),' bits of the single values',sorted(int(b) for b in re.findall(r'bits (\d+)\s+time',t)))
    for lim in (min(w[-1],v[-1]),): print('nu,nu1 for -ln eps<=',lim,':',sum(x<=lim for x in w),sum(x<=lim for x in v))
D=json.load(open(C+'sp_a.json')); print('json a:',{k:(D[k] if k!='p' else '...') for k in D}); print('phi(a) from json',D['ln_lambda_gamma']/D['abs_ln_lambda_gamma1'])
l=(1.5,1,1.7); A1=math.log(l[2]**2/(l[0]*l[1])); A2=math.log(l[0]**2/(l[1]*l[2])); print('A1/A2 =',A1/A2)
J=json.load(open(C+'local_0.05_0.1_1.5_1_1.7.json')); V=J['vertices']; print({k:J[k] for k in J if k in('d','eps','l','c')}); print({k:[round(float(x),4) for x in a] for k,a in V.items()})
for T in (('M','S1','I'),("I'",'S2',"M'")):
    P=[tuple(map(float,V[k])) for k in T]; s=[math.dist(P[i],P[(i+1)%3]) for i in range(3)]; print(T,'sides',[round(x,4) for x in s],' root of the sum of squares',round(math.sqrt(sum(x*x for x in s)),4))
