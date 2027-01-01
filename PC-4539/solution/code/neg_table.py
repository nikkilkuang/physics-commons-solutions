"""Compact markdown table for the s < 0 side (solution.md 5.6): k(s) at prescribed psi, mean of the two starts, and the largest slope dk/d(-s) for k < 0.15.
usage: neg_table.py [scalar|tensor]"""
import sys,os,json,numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); w=sys.argv[1] if len(sys.argv)>1 else 'scalar'; pre='negative_s_L%d.json' if w=='scalar' else 'negative_s_tensor_L%d.json'
F=[(L,json.load(open(os.path.join(D,pre%L)))) for L in (8,16,32) if os.path.exists(os.path.join(D,pre%L))]; PS=(0,1e-6,1e-5,1e-4,3e-4,1e-3,1e-2,.1,.5)
SUP=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def h(x):
    """three digits; powers of ten below 10^-4"""
    if x==0 or abs(x)>=1e-4: return '%.3g'%x
    m,q=('%.2e'%x).split('e'); m=m.rstrip('0').rstrip('.'); return ('' if m=='1' else m+'·')+'10'+str(int(q)).translate(SUP)
print('| T | ψ | '+' | '.join('s, L = %d | k, L = %d'%(L,L) for L,_ in F)+' |'); print('|'+'---|'*(2+2*len(F))); dif=[]; slope=[]
for T in sorted({r['T'] for _,R in F for r in R}):
    for p in PS:
        c=[]
        for L,R in F: v=[r for r in R if r['T']==T and r['psi']==p and r['rc']==0]; c.append('%.4f | %s'%((lambda x:0.0 if abs(x)<5e-5 else x)(np.mean([r['s'] for r in v])),h(np.mean([r['k'] for r in v]))) if v else ' | ')
        print('| %g | %s | '%(T,h(p))+' | '.join(c)+' |')
    for L,R in F:
        g=sorted({r['psi'] for r in R if r['T']==T}); s=[];k=[]
        for p in g: v={r['start']:r for r in R if r['T']==T and r['psi']==p}; s.append(np.mean([r['s'] for r in v.values()])); k.append(np.mean([r['k'] for r in v.values()])); dif.append((abs(v['q']['k']/v['a']['k']-1),T,L,p) if len(v)==2 else (0,T,L,p))
        s=np.array(s);k=np.array(k); m=(k[1:]<.15)&(s[1:]<s[:-1]-1e-4); sl=np.diff(k)/-np.diff(s)*1.0; slope.append((T,L,sl[m].max() if m.any() else np.nan))
print('\nLargest slope dk/d(−s) between neighbouring points with k < 0.15: '+'; '.join('T = %g: '%T+', '.join('%.2g (L = %d)'%(x,L) for t,L,x in slope if t==T) for T in sorted({q[0] for q in slope}))+'.')
d=sorted(dif)[::-1]; q=[x for x in d if x[3]>=1e-5]; print('The two starts give k within %.0f %% of each other for ψ ≥ 10⁻⁵ (median %.1f %%).'%(100*q[0][0],100*np.median([x[0] for x in q])))
