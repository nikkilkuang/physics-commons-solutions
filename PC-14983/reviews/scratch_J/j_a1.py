import time,sys
from j_model_a import *
D=json.load(open('solution/code/sp_a.json')); setprec(int(sys.argv[1]) if len(sys.argv)>1 else 260); t0=time.time()
p=[arb(v) for v in D['p']]; M=ModelA().field(p)
lam={v:(-M.S[v]['mm']/M.S[v]['mp']) for v in M.S}; print('exponents',{v:round(float(a),6) for v,a in lam.items()})
Lg=(lam['S1']*lam['S2']*lam['M']).log(); Lg1=-(lam['S1']*lam['S2']*lam["M'"]).log(); print('ln lambda(gamma)',float(Lg),' |ln lambda(gamma\')|',float(Lg1),' phi',float(Lg/Lg1)); print('stored',D['ln_lambda_gamma'],D['abs_ln_lambda_gamma1'],D['ln_lambda_gamma']/D['abs_ln_lambda_gamma1'])
eta=arb(D['eta']); l=M.l
U={};SS={}
for e in EDGE: U[e]=M.sepsec(e,'u'); SS[e]=M.sepsec(e,'s'); print(f"{e:5s} gap u-s = {float(U[e]-SS[e]):+.6e}   -ln|gap| = {mlog(U[e]-SS[e]):.4f}",flush=True)
print('prescribed: x1',float((-eta/arb(l[0])).exp()),' x2',float((-eta/arb(l[1])).exp()),' y1',float((-eta/(2*arb(l[1]))).exp()),' z1',float((-eta/(2*arb(l[0]))).exp()),' time',round(time.time()-t0,1),'steps',M.O.steps)
