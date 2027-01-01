"""Distance of the running couplings from the separatrix of the flow: by how much would w(20) have to be lower (at fixed g, gam, g12) for the trajectory to run away?   Fits with (A)-(D) imposed.
w = 1/x_p(20)-2 on the KT side (V=(0,2)), 16x_p(20)-2 on the Potts side (V=(4,0)).  Error: posterior errors of x_p(20), g, gam(20), correlations neglected.
For xi<=.05 also with the constants of the flow cut one order lower (at7.FLOW5; fit repeated, used in the flow beyond l=31 as well).   usage: margin7.py  -> ../data/record7/margin.json, margin.txt (standard output)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math
from at7 import flow,DATA,R2,from_result,FLOW,FLOW5
from record7 import fitx
from atdata import XIALL
def critical(kind,P,dw=0.,k5=FLOW):
    """True: the trajectory that starts at l=20 with w(20)-dw ends on the critical line (80 e-folds; criterion as in endpoint7.py: compared with w=sqrt2 g-g^2/2, the separatrix for gam=0)"""
    try: path=flow(kind,[P[0]-dw/16,*P[1:4],P[4]/400,P[5]/400,P[6]],[float(t) for t in range(1,81)],k5,.05)
    except (OverflowError,ValueError): return False
    if any(v[1]>(.4 if kind=='e' else .6) or 16*v[0]-2<-.4 for v in path): return False
    v=path[-1]; return 16*v[0]-2>R2*v[1]-v[1]**2/2
def margin(kind,P,k5=FLOW):
    """largest decrease of w(20) that leaves the trajectory on the critical side (negative: it has run away already and w(20) would have to be higher)"""
    a,b=(0.,3.) if critical(kind,P,0.,k5) else (-1.,0.)
    for _ in range(40):
        m=(a+b)/2
        if critical(kind,P,m,k5): a=m
        else: b=m
    return a
if __name__=='__main__':
    o=[]
    for x in XIALL:
        r=json.load(open(os.path.join(DATA,f'record7/xi_{x:g}.json')))['AT imposed']; P,k=r['P'],r['kind']; m=margin(k,P); d=[]
        for i in (0,1,2): Q=list(P); Q[i]+=r['err'][i]; d.append(margin(k,Q)-m)
        v=[]
        if x<=.05:
            q=fitx(x,dict(fix=('s','t','pl','c'),k5=FLOW5),from_result(r)); assert q['conv'],x; v.append(margin(k,[float(t) for t in q['P']],FLOW5))
        o.append(dict(xi=x,kind=k,w=16*P[0]-2,g=P[1],gam=P[2],margin=m,err=math.sqrt(sum(t*t for t in d)),parts=d,low=v)); print(f"xi={x:<5g} {'KT   ' if k=='m' else 'Potts'} w(20)={16*P[0]-2:+.4f} g(20)={P[1]:.4f} gam(20)={P[2]:+.3f}  margin of w(20) {m:+.4f}({1e4*o[-1]['err']:.0f})   from x_p, g, gam: {' '.join(f'{t:+.4f}' for t in d)}{'   flow one order lower: '+' '.join(f'{t:+.4f}' for t in v) if v else ''}",flush=True)
    json.dump(o,open(os.path.join(DATA,'record7/margin.json'),'w'))
