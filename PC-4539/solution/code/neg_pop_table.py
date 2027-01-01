"""Population dependence on the s < 0 side (solution.md 5.6): s and k at prescribed psi for growing population M, mean of the two starts.
usage: neg_pop_table.py   (reads data/negative_s_pop_L*_M*.json)"""
import os,json,numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
SETS=((16,(75,300,1200,4800),(.02,.05)),(32,(150,600,2400),(.02,)))
print('| L | T | ψ | '+' | '.join('M = %s'%x for x in ('75 (150)','300 (600)','1200 (2400)','4800'))+' | change of −s, last step |'); print('|'+'---|'*8)
for L,Ms,Ts in SETS:
    P={M:json.load(open(os.path.join(D,'negative_s_pop_L%d_M%d.json'%(L,M)))) for M in Ms}
    for T in Ts:
        for p in (1e-4,1e-3,1e-2,1e-1,.5):
            c=[]; S=[]
            for M in Ms:
                v=[r for r in P[M] if r['T']==T and r['psi']==p and r['rc']==0]
                if v: S.append(np.mean([r['s'] for r in v])); c.append('%.4f, %.3g'%(S[-1],np.mean([(r['k']+r['k1'])/2 for r in v])))
            if c: print('| %d | %g | %g | '%(L,T,p)+' | '.join(c+['']*(4-len(c)))+' | %+.1f %% |'%(100*(S[-1]/S[-2]-1)))
