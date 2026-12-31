# compares the table and all numbers of the FINAL version of item 5 with the stored json files (roundings, number of values, ratios, limits, phi)
import re,json,math,sys
C='solution/code/'; t=open(sys.argv[1],encoding='utf-8').read(); ok=True
R=[[c.strip() for c in L.strip().strip('|').split('|')] for L in t.split('\n') if L.startswith('| (') or L.startswith('|  |')]; assert len(R)==4
D={k:json.load(open(C+f'sp_{k}.json')) for k in 'ab'}
for r,(k,key,lk) in zip(R,(('a','minus_ln_eps','ln_lambda_gamma'),('a','minus_ln_eps1','abs_ln_lambda_gamma1'),('b','minus_ln_eps','ln_lambda_gamma'),('b','minus_ln_eps1','abs_ln_lambda_gamma1'))):
    a=D[k][key]; rat=[(z-y)/(y-x) for x,y,z in zip(a,a[1:],a[2:])]; T=[x.strip() for x in r[2].split(',')]; U=[x.strip() for x in r[3].split(',')]
    g=(T==[f'{x:.2f}' for x in a],U==[f'{x:.4f}' for x in rat],r[4]==f'{math.exp(D[k][lk]):.4f}'); ok&=all(g); print(k,r[1],len(T),'values',g[0],len(U),'ratios',g[1],' limit',g[2])
for k in 'ab': f=D[k]['ln_lambda_gamma']/D[k]['abs_ln_lambda_gamma1']; g=f'{f:.4f}' in t; ok&=g; print('phi',k,f'{f:.8f}',f'{f:.4f}','in the text:',g)
A=math.log(1.7**2/1.5)/math.log(1.5**2/1.7); print('A1/A2',f'{A:.4f}',f'{A:.4f}' in t,' residuals in the logs',[re.search(r'nine gaps (\S+)',open(C+f'sp_{k}.log').read()).group(1) for k in 'ab'],' eta',[D[k]['eta'] for k in 'ab'],' bits',[D[k]['bits'] for k in 'ab'],' ALL RIGHT' if ok else ' DIFFERENCE')
