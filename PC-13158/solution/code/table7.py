"""Error budget from data/record7 (record7.py).  Total error = sqrt(posterior^2 + (largest shift among the analysis variations)^2).
Rules (fixed for all fugacities): a variation enters if it converged and chi2/n<2; every excluded variation is listed.  Data-subset variations (B) are compared separately (pull = shift/sqrt(err_sub^2-err_ref^2))."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np
from atdata import DATA,XIALL
XI=XIALL
B=('diag only','row only','N,L<=20','sizes 0 mod 4','sizes 2 mod 4','no partners','no partner of x_p','no partner of x_t','no partner of x_plaq'); C=('AT imposed','c=1 imposed','only x_s free','only x_t free','only plaq free','only c free','partners AT','partner of x_p free','partners of x_t, x_plaq free'); P7='7: '
SKIP={'without c':('c',),'without plaq':('rp','xpl')}      # quantities that a variation does not determine from their own data
Q={'xs':lambda r:(.125+r['d']['s'][0],r['d']['s'][1]),'rt':lambda r:tuple(r['rt']),'rp':lambda r:tuple(r['rp']),'c':lambda r:(1+r['d']['c'][0],r['d']['c'][1]),'xp':lambda r:tuple(r['xp']),'xt':lambda r:tuple(r.get('x_t') or (4*r['xp'][0]+r['d']['t'][0],r['d']['t'][1])),'xpl':lambda r:tuple(r.get('x_pl') or (1/(4*r['xp'][0])+r['d']['pl'][0],r['d']['pl'][1])),'Tc':lambda r:(r['Tc'],r['dTc'])}
QP={**Q,'rm':lambda r:tuple(r.get('rm',(float('nan'),)*2)),'rpb':lambda r:tuple(r.get('r_pb',(float('nan'),)*2)),'rtb':lambda r:tuple(r.get('r_tb',(float('nan'),)*2)),'rplb':lambda r:tuple(r.get('r_plb',(float('nan'),)*2)),'mt':lambda r:tuple(r.get('m_t',(float('nan'),)*2)),'ht':lambda r:tuple(r.get('h_t',(float('nan'),)*2))}      # partner levels: value / AT value;  mean and half difference of x_t and its partner
SKIP['without plaq']+=('rplb',)
def load(xi): return json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))
def budget(o,pre=''):
    """pre='': reference fits (common deviation of a level and its partner);  pre=P7: the same with seven free deviations"""
    ref=o[pre+'ref']; A=[k for k in o if (k.startswith(P7) and k!=P7+'ref' if pre else not k.startswith(P7)) and k not in B+C+('ref','starts')]; ok=[k for k in A if o[k] and o[k]['conv'] and o[k]['chi']/o[k]['n']<2]; bad=[(k,None if not o[k] else (round(o[k]['chi']/o[k]['n'],1),o[k]['conv'])) for k in A if k not in ok]; R={}
    for q,f in (QP if pre else Q).items():
        v,e=f(ref); s=[(abs(f(o[k])[0]-v),k) for k in ok if q not in SKIP.get(k.replace(P7,''),())]; m=max(s) if s else (0.,''); R[q]=(v,e,m[0],m[1],float(np.hypot(e,m[0])))
    return R,ok,bad
def fmt(v,e,d): return f"{v:.{d}f}({e*10**d:.0f})"
if __name__=='__main__':
    print('| xi | T_c | x_p | x_sigma | x_t | x_t/(4x_p) | 4x_p x_pl | c | chi2/n (reference) | chi2 with all AT relations imposed |'); print('|---|---|---|---|---|---|---|---|---|---|'); T={}
    for xi in XI:
        o=load(xi); R,ok,bad=budget(o); T[xi]=(R,ok,bad,o); r=o['ref']; a=o['AT imposed']
        print(f"| {xi} | {fmt(R['Tc'][0],R['Tc'][4],6)} | {fmt(R['xp'][0],R['xp'][4],5)} | {fmt(R['xs'][0],R['xs'][4],5)} | {fmt(R['xt'][0],R['xt'][4],4)} | {fmt(R['rt'][0],R['rt'][4],4)} | {fmt(R['rp'][0],R['rp'][4],4)} | {fmt(R['c'][0],R['c'][4],4)} | {r['chi']:.0f}/{r['n']} | {a['chi']:.0f}{'' if a['conv'] else '*'} |")
    print('\nbudget: posterior error / largest shift (variation)')
    for xi in XI:
        R,ok,bad,o=T[xi]; print(f"xi={xi}: "+' ; '.join(f"{q} {R[q][1]:.1e}/{R[q][2]:.1e} ({R[q][3]})" for q in ('xs','rt','c','rp'))+f" | {len(ok)} variations used, excluded: {bad if bad else 'none'}")
    print('\nsubsets: value(err) and pull with respect to the reference')
    for xi in XI:
        o=T[xi][3]; s=f'xi={xi}: '
        for k in B:
            r=o.get(k)
            if not r: s+=f'{k}: failed; '; continue
            p=[]
            for q in ('xs','rt','c'):
                (v,e),(v0,e0)=Q[q](r),Q[q](o['ref']); p.append((v-v0)/max(np.sqrt(abs(e*e-e0*e0)),.3*e))
            s+=f"{k}: rt={fmt(*Q['rt'](r),4)} xs={fmt(*Q['xs'](r),5)} pulls {p[0]:+.1f} {p[1]:+.1f} {p[2]:+.1f} chi2 {r['chi']:.0f}/{r['n']}{'' if r['conv'] else '*'}; "
        print(s)
