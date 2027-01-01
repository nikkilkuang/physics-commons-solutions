"""Fills the tables of solution.tmpl.md from data/record7/*.json -> ../solution.md (or solution/solution.md in the working tree) and writes the long tables to tables.md.  No number of the tables is typed by hand."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import json,math,subprocess,re,numpy as np
from table7 import load,budget,XI,B as SUB,C as CON,Q,P7
from atdata import DATA
OUT=os.path.join(HERE,'..','solution') if os.path.isdir(os.path.join(HERE,'..','solution')) else os.path.join(HERE,'..')
J=lambda n:json.load(open(os.path.join(DATA,f'record7/{n}.json')))
def pm(v,e,dmin=0):
    """value(error), the error with one digit (two if it starts with 1 or 2)"""
    if v!=v: return '–'
    if not (e>0): return f'{v:.6g}'
    k=math.floor(math.log10(e)); m=e/10**k; d=-k+(1 if m<2.95 else 0); d=max(d,dmin); return f'{v:.{d}f}({e*10**d:.0f})' if d>0 else f'{v:.0f}({e:.0f})'
def tab(head,rows): return '| '+' | '.join(head)+' |\n|'+'---|'*len(head)+'\n'+'\n'.join('| '+' | '.join(str(c) for c in r)+' |' for r in rows)
REC={x:load(x) for x in XI}; BUD={x:budget(REC[x]) for x in XI}; BUD7={x:budget(REC[x],P7) for x in XI}
def tot(x,q): r=BUD[x][0][q]; return r[0],r[4]
def tot7(x,q): r=BUD7[x][0][q]; return r[0],r[4]
npars=lambda r:r['nlin']+8+len(r['mix'])
star=lambda r:'' if r['conv'] else '*'
def main():
    return tab(('ξ','T_c','x_p','x_σ','x_t','x_t/4x_p','4x_p·x_plaq','c','χ² / data','χ² with (A)–(D) imposed'),[(x,pm(*tot(x,'Tc')),pm(*tot(x,'xp')) if not REC[x]['ref'].get('run') else '–',pm(*tot(x,'xs')),pm(*tot(x,'xt')) if not REC[x]['ref'].get('run') else '–',pm(*tot(x,'rt')),pm(*tot(x,'rp')),pm(*tot(x,'c')),f"{REC[x]['ref']['chi']:.0f}/{REC[x]['ref']['n']}",f"{REC[x]['AT imposed']['chi']:.0f}{star(REC[x]['AT imposed'])}") for x in XI])
VERS=('14+','17+','16','17','16+ S1','16+ S2','16+ S3')
def lowval(m,q,p=''):
    """low-parameter fit: value for l>=16 with the lowest omitted terms free; error: scatter and largest difference to the other converged versions (VERS) in quadrature;  (nan,nan) if it does not exist;  p='7 ': a deviation of its own for every partner level"""
    c=m.get(p+'16+')
    if not c or not c['conv'] or q not in c: return float('nan'),float('nan')
    a=c[q]; return a[0],math.hypot(a[1],max([abs(m[p+k][q][0]-a[0]) for k in VERS if m.get(p+k) and m[p+k]['conv']] or [0.]))
def tiers():
    L=J('check_light'); M=J('check_minfree'); rows=[]
    for x,l,m in zip(XI,L,M): z=l.get('atmin'); rows.append((x,*(['‡']*4 if z else [pm(*l['s']),pm(*l['s2']),pm(*l['rt']),pm(*l['c'])]),pm(*lowval(m,'xs')),pm(*lowval(m,'rt'))+(' †' if (m.get('16+') or {}).get('run') and m['16+']['conv'] else ''),pm(*lowval(m,'c')),pm(*tot(x,'xs')),pm(*tot(x,'rt'))+(' †' if REC[x]['ref'].get('run') else ''),pm(*tot(x,'c'))))
    return tab(('ξ','(1) x_σ','(1) x_σ′','(1) x_t/4x_p','(1) c','(2) x_σ','(2) x_t/4x_p','(2) c','(3) x_σ','(3) x_t/4x_p','(3) c'),rows)
def tiers7():
    """x_t/4x_p without the assumption that a level and its partner have the same dimension, and the ratio of the pair means, for the three levels of input"""
    V=levels_rt(); M={m['xi']:m for m in J('check_minfree')}; f2=lambda x:' †' if (M[x].get('7 16+') or {}).get('run') and M[x]['7 16+']['conv'] else ''; f3=lambda x:' †' if REC[x][P7+'ref'].get('run') else ''; L={l['xi']:l for l in J('check_light')}
    c=lambda n,x,k:pm(*V[n][k])+({5:f2,9:f2,7:f3,8:f3}.get(n,lambda x:'')(x) if V[n][k][0]==V[n][k][0] else ''); return tab(('ξ','(1) x_t/4x_p','(2) x_t/4x_p','(3) x_t/4x_p','(1) pair means','(2) pair means','(3) pair means'),[(x,*[('‡' if n in (4,10) and L[x]['own'].get('atmin') else c(n,x,k)) for n in (4,5,7,10,9,8)]) for k,x in enumerate(XI)])
def light(): return tab(('ξ','x_σ','x_σ′','x_p','x_t','x_plaq','x_t/4x_p','c','U','B','prior scale; l₀; factor for x_t, x_plaq, x_σ′','χ²/data','exponents','x_p in the exponents','parameters'),[(r['xi'],*[pm(*r[k]) for k in ('s','s2','p','t','pl','rt','c')],pm(*r['U']),pm(*r['B']),f"{r['amp']}; {r['l0']:.0f}; {r['ft']:.0f}",f"{r['chi']:.0f}/{r['n']}",r['nexp'],f"{r['xpe']:.4f}",r['npar']) for r in J('check_light')])
def minfree():
    rows=[]
    for r in J('check_minfree'):
        for lm in ('14','16','17','14+','16+','17+')+(('16+ S1','16+ S2','16+ S3') if r['xi']<=.1 else ())+tuple('7 '+k for k in ('16','16+')):
            m=r.get(lm)
            if not m: rows.append((r['xi'],lm)+('–',)*8+('fewer than 8 degrees of freedom, or failed',)); continue
            rows.append((r['xi'],lm,m['n'],m['npar'],f"{m['rms']:.1e}",pm(*m['xs']),pm(*m['rt']),pm(*m['rp']),pm(*m['c']),'–' if m.get('run') else pm(*m['xp']),('' if m['conv'] else 'not converged')+(' the flow runs away: ratios with x_p(20) = %.4f'%m['x20'] if m.get('run') else '')))
    return tab(('ξ','ℓ ≥','data','parameters','rms residual','x_σ','x_t/4x_p','4x_p·x_plaq','c','x_p',''),rows)
def rng(v,lo=.1,hi=1.8):
    e=[100*w for x,w in zip(XI,v) if lo<=x<=hi and w==w]; f=lambda z:f'{z:.1g}' if z<.095 else f'{z:.1f}'; return f'{f(min(e))} %' if f(min(e))==f(max(e)) else f'{f(min(e))}–{f(max(e))} %'
def levels_rt():
    """x_t/4x_p with error for all fugacities: 1,2,3 the three levels of input (common dimension or deviation of a level and its partner), 4,5,7 the same without this assumption, 10,9,8 ratio of the pair means at the three levels"""
    L=J('check_light'); M=J('check_minfree'); nn=(float('nan'),)*2; l1=lambda l:nn if l.get('atmin') else tuple(l['rt'])
    return {1:[l1(l) for l in L],2:[lowval(m,'rt') for m in M],3:[tot(x,'rt') for x in XI],4:[l1(l['own']) for l in L],5:[lowval(m,'rt','7 ') for m in M],7:[tot7(x,'rt') for x in XI],8:[tot7(x,'rm') if have7(x,'rm') else nn for x in XI],9:[lowval(m,'rm','7 ') if have7(x,'rm') else nn for x,m in zip(XI,M)],10:[nn if l['own'].get('atmin') or 'rm' not in l['own'] or not have7(x,'rm') else tuple(l['own']['rm']) for x,l in zip(XI,L)]}
def ranges():
    """errors of x_t/4x_p per level of input for .1<=xi<=1.8 (RNG) and 3.0<=xi<=3.4 (RNP), and largest deviation from 1 in units of the error for .1<=xi<=1.8"""
    V=levels_rt(); o={}
    for n,v in V.items():
        e=[a[1] for a in v]; ok=[(x,w) for x,w in zip(XI,e) if 3.<=x<=3.4 and w==w]; no=[x for x,w in zip(XI,e) if 3.<=x<=3.4 and w!=w]; g=[(abs(a[0]-1)/a[1],x) for x,a in zip(XI,v) if .1<=x<=1.8 and a[0]==a[0]]; assert g and (n>=8 or len(g)==sum(.1<=x<=1.8 for x in XI)),n
        o[f'RNG{n}']=rng(e); f=lambda z:f'{100*z:.0f} %' if z>.0295 else f'{100*z:.1f} %'
        o[f'RNP{n}']='no useful result' if not ok else (rng(e,3.,3.4) if not no else f"{' and '.join(f(w) for _,w in ok)} at ξ = {xirange([x for x,_ in ok])} (no useful result at ξ = {xirange(no)})"); d=max(g); o[f'DEV{n}']=f'{d[0]:.1f}'; o[f'DEVX{n}']=f'{d[1]:g}'
    return o
def kside():
    """numbers of the close-packed side: errors of x_t/4x_p for xi<=.05 and the test of the extrapolation of T_c and x_p to xi=.005, .001 (data/blind/pred_kt.json)"""
    L=J('check_light'); M=J('check_minfree'); X=[x for x in XI if x<=.05]; o={}
    for n,v in ((1,[l['rt'][1] for l in L]),(2,[lowval(m,'rt')[1] for m in M]),(3,[tot(x,'rt')[1] for x in XI]),(7,[tot7(x,'rt')[1] for x in XI])): o[f'RNK{n}']=rng(v,0.,.05)
    q=[lowval(m,'rt')[1] for m in M if m['xi']<=.05]; o['RNK2']=f'{100*min(q):.2g}–{100*max(q):.2g} %'
    p=json.load(open(os.path.join(DATA,'blind/pred_kt.json'))); rows=[]
    for x in [x for x in XI if str(x) in p['Tc']]: a,b=p['Tc'][str(x)],p['xp'][str(x)]; t,q=tot(x,'Tc'),tot(x,'xp'); rows.append((x,pm(a['mean'],a['half_range']),pm(*t),pm(b['mean'],b['half_range']),pm(*q),f"{REC[x]['ref']['x20']:.4f}"))
    o['KTPRED']=tab(('ξ','T_c predicted','T_c found','x_p predicted','x_p found','running x_p(20)'),rows); o['KTPREDTIME']=p['time'][11:16]; o['XMIN']=f'{XI[0]:g}'; o['NLINE']=sum(x<=3.4 for x in XI); return o
def biaslow(k='17'): return ', '.join(f"{100*(m[k]['rt'][0]-1):+.2f}" for m in J('check_minfree') if m['xi']<=.2 and m.get(k))
def biasplus(): return biaslow('17+')
def s2text():
    L=J('check_light'); d=[(l['xi'],(l['s2'][0]-1.125)/l['s2'][1],100*(l['s2'][0]/1.125-1)) for l in L]; w=max(d,key=lambda t:abs(t[1])); b=[t for t in d if .3<=t[0]<=3.0]
    return f"The largest deviation of the fits from it is {w[1]:+.1f} errors (ξ = {w[0]}, {w[2]:+.1f} %); for 0.3 ≤ ξ ≤ 3.0 all values agree within {max(abs(t[1]) for t in b):.1f} errors and {max(abs(t[2]) for t in b):.1f} %. For ξ ≤ 0.2, where the logarithms of the KT point are strongest and a fit with powers only is least adequate, the deviations are "+', '.join(f'{t[2]:+.1f} % ({t[1]:+.1f} errors)' for t in d if t[0]<=.2)+"."
def minshort():
    rows=[]
    for r in J('check_minimal'): f=lambda k:f"{r[k]['rms']:.1e}{'' if r[k]['conv'] else '*'}" if r[k] else 'failed'; rows.append((r['xi'],r['14']['npar'],f('14'),f('17'),r['14+']['npar'],f('14+'),f('17+'),f"{r['14']['n']} / {r['17']['n']}"))
    return tab(('ξ','parameters','computed only, ℓ ≥ 14','ℓ ≥ 17','parameters','+ lowest omitted, ℓ ≥ 14','ℓ ≥ 17','data ℓ ≥ 14 / 17'),rows)
def minimal():
    rows=[]
    for r,ex in ((r,ex) for r in J('check_minimal') for ex in ('','+') if r['14'+ex] and r['17'+ex]): a,b=r['14'+ex],r['17'+ex]; rows.append((str(r['xi'])+(' +' if ex else ''),a['npar'],f"{a['n']} / {b['n']}",f"{a['rms']:.1e}{'' if a['conv'] else '*'}",f"{b['rms']:.1e}{'' if b['conv'] else '*'}",f"{b['max']:.0e}",*[f"{b['lev'][k]:.0e}" for k in ('s','sp','p','t','pl','c')]))
    return tab(('ξ','parameters','data (ℓ≥14 / ℓ≥17)','rms (ℓ≥14)','rms (ℓ≥17)','max (ℓ≥17)','σ','splitting','p','t','plaq','c'),rows)
def raw():
    rows=[]
    for r in J('check_raw'):
        for g,nm in (('diag','diagonal'),('row','row')): q=r[g]; rows.append((r['xi'],nm,q['n'],f"{q['s']:.5f}",f"{q['p']:.5f}",f"{q['t']:.5f}",f"{q['pl']:.5f}",f"{q['rt']:.4f}",f"{q['rp']:.4f}",f"{q['c']:.4f}"))
    return tab(('ξ','geometry','N or L','x_σ','x_p','x_t','x_plaq','x_t/4x_p','4x_p·x_plaq','c (two largest sizes)'),rows)
def rawrange():
    a=[(r['diag']['rt'],r['row']['rt']) for r in J('check_raw')]; s=[(r['diag']['s'],r['row']['s']) for r in J('check_raw')]; c=[(r['diag']['c'],r['row']['c']) for r in J('check_raw')]
    f=lambda v,i,n:f"{min(z[i] for z in v):.{n}f}–{max(z[i] for z in v):.{n}f}"; return f"x_t/4x_p {f(a,0,3)} (diagonal), {f(a,1,3)} (row); x_σ {f(s,0,3)}, {f(s,1,3)}; c {f(c,0,2)}, {f(c,1,2)}"
WN=('S=0','S->-S','S->2S','S row<->diag','D=0','kappa=-1','no V,O x T^2','no (1,2)','no dim 6','no E3','no E5','no R'); WH=('γ² terms = 0','γ² terms × (−1)','γ² terms × 2','γ² terms: row ↔ diagonal','g² terms = 0','κ = −1','no spin-4 cross terms','no (1,2) operator','no dimension-6 operators','no γ²g terms','no γ⁴g term','no γ²g² terms')
def wrong(): return tab(('ξ','data','correct')+WH,[(r['xi'],r['ref'][1],f"{r['ref'][0]:.0f}",*[(f"{r[n][0]:.0f}" if r[n][0]==r[n][0] else '–')+('' if r[n][2] else '*') for n in WN]) for r in J('check_wrong')])
def wrongmin():
    E=('x_t=1.01*4x_p','x_s=.126','c=1.01'); return tab(('ξ','correct')+WH+('x_t = 1.01·4x_p','x_σ = .126','c = 1.01'),[(r['xi'],f"{r['ref']:.1e}",*[(f"{r[n]:.1e}" if r[n]==r[n] else '–') for n in WN+E]) for r in J('check_wrongmin')])
INJN={'s':('xs','x_σ ± .001'),'t+tb':('rt','x_t and x̃_t ± .01'),'t':('rt','only x_t ± .01'),'t7':('rt7','only x_t ± .01, seven free deviations'),'c':('c','c ± .01'),'pb':('rt','only x̃_p·(1 ± .003)'),'pl+plb':('rp','x_plaq and x̃_plaq ± .01'),'pl':('rp','only x_plaq ± .01'),'tm':('rt','x_t ± .01, x̃_t ∓ .01'),'tm7':('rt7','x_t ± .01, x̃_t ∓ .01, seven free deviations')}
def injdat(pw='0.3'):
    """injected violations e(l/20)^-pw: name -> {xi: [(sign, rise of chi2, shift of the result in units of its quoted error, converged, fraction returned)]}"""
    o={}
    for k,(q,_) in INJN.items():
        o[k]={}
        for r in J('check_inject'): x=r['xi']; e=(tot7(x,'rt') if q=='rt7' else tot(x,q))[1]; o[k][x]=[(sg,v['dchi'],abs(v['shift'])/e,v['conv'],v['shift']/v['inj']) for sg in (1,-1) for v in [r.get(f'{k} {sg:+d} {pw}')] if v]
    return o
def injclass(v,lim=9.):
    """seen: chi2 rises by lim or more for both signs;  blind: for at least one sign neither chi2 nor the result (less than three quoted errors) shows the violation;  shift: chi2 does not show it for at least one sign, but the result is shifted by more than three quoted errors"""
    if any(d<lim and r<3 for _,d,r,c,_ in v): return 'blind'
    return 'shift' if any(d<lim for _,d,r,c,_ in v) else 'seen'
def injtab(pw,ks,lim=9.):
    """shift of the result in quoted errors (rise of chi2), for both signs; bold: not visible"""
    I=injdat(pw); f=lambda t:'–' if t is None else (lambda z:f'**{z}**' if t[1]<lim and t[2]<3 else z)(f"{t[2]:.1f} ({t[1]:.1f})" if t[1]<99.5 else f"{t[2]:.1f} ({t[1]:.0f})")+('' if t[3] else '*')
    return tab(('ξ',)+tuple(INJN[k][1] for k in ks),[(x,*[' / '.join(f(next((t for t in I[k][x] if t[0]==sg),None)) for sg in (1,-1)) for k in ks]) for x in XI])
def inject(): return injtab('0.3',('s','t+tb','t','t7','tm','tm7','c','pb'))
def injectall():
    o=[]
    for pw,n in (('0.0','Constant violations'),('0.3','Violations ∝ (ℓ/20)^−0.3')): o+=[f'**{n}**',injtab(pw,tuple(INJN))]
    I=injdat('0.0'); return '\n\n'.join(o+['**Constant violations: fraction that is returned**',tab(('ξ',)+tuple(INJN[k][1] for k in INJN if k!='pb')+('only x̃_p·(1 ± .003): shift of x_t/4x_p divided by .003',),[(x,*[' / '.join(f'{t[4]:.2f}'+('' if t[3] else '*') for t in I[k][x]) for k in INJN if k!='pb'],' / '.join(f'{t[4]:+.2f}'+('' if t[3] else '*') for t in I['pb'][x])) for x in XI])])
def slopes(): return tab(('ξ','x_ε from slopes','level x_t','deviation/error','slope ratio p/σ','2^(8x_p−1)','deviation/error','χ²/data'),[(r['xi'],pm(*r['xe']),f"{r['xt']:.4f}",f"{(r['xe'][0]-r['xt'])/r['xe'][1]:+.1f}",pm(*r['ra']),f"{r['ra_th']:.4f}",f"{(r['ra'][0]-r['ra_th'])/r['ra'][1]:+.1f}",f"{r['chi']:.1f}/{r['n']}") for r in J('check_slopes')])
def names():
    """all variations of any fugacity, in the order of record7.py"""
    from record7 import VAR
    k=[n for n in list(VAR)+['second minimum'] if any(REC[x].get(n) for x in XI)]; return ['ref']+[n for n in k if n not in SUB+CON+('ref',) and not n.startswith(P7)]+list(SUB)+list(CON)
def var(q,u,name):
    """shift of quantity q in units u for every variation"""
    f=Q[q]; rows=[]
    for n in names():
        c=[]
        for x in XI:
            o=REC[x]; r=o.get(n)
            if not r: c.append('–'); continue
            v,e=f(r); c.append(f"{(v-f(o['ref'])[0])/u:+.0f}({e/u:.0f}){'' if r['conv'] else '*'}{'' if r['chi']/r['n']<2 else '!'}" if n!='ref' else f"0({e/u:.0f})")
        rows.append([{'ref':'reference'}.get(n,n)]+c)
    return f'**{name}**\n\n'+tab(('variation',)+tuple(f'ξ={x}' for x in XI),rows)
def chi2s():
    return '**χ² / number of data**\n\n'+tab(('variation',)+tuple(f'ξ={x}' for x in XI),[[{'ref':'reference'}.get(n,n)]+[(f"{REC[x][n]['chi']:.0f}/{REC[x][n]['n']}{star(REC[x][n])}" if REC[x].get(n) else '–') for x in XI] for n in names()])
def budgets():
    rows=[]
    for x in XI:
        R,ok,bad=BUD[x]; c=[x]
        for q,u in (('xs',1e-5),('rt',1e-4),('rp',1e-4),('c',1e-4),('xp',1e-5)): v=R[q]; c.append('–' if q=='xp' and REC[x]['ref'].get('run') else f"{v[1]/u:.1f} ⊕ {v[2]/u:.1f} ({v[3]})")
        c+=[len(ok),'; '.join(f"{k} (χ²/n {b[0]}{'' if b[1] else ', not converged'})" if b else f'{k} (failed)' for k,b in bad) or 'none']; rows.append(c)
    return tab(('ξ','x_σ [1e-5]','x_t/4x_p [1e-4]','4x_p·x_plaq [1e-4]','c [1e-4]','x_p [1e-5]','variations used','excluded'),rows)
def excluded(): return '; '.join(f"ξ = {x}: "+', '.join(f"“{k}”"+(f" (χ²/n = {b[0]})" if b and b[1] else " (no convergence)") for k,b in BUD[x][2]) for x in XI if BUD[x][2]) or 'none'
def subsets():
    rows=[]
    for x in XI:
        for n in SUB:
            r=REC[x].get(n)
            if not r: rows.append((x,n)+('failed',)*7); continue
            p=[]
            for q in ('xs','rt','c'): (v,e),(v0,e0)=Q[q](r),Q[q](REC[x]['ref']); p.append((v-v0)/max(math.sqrt(abs(e*e-e0*e0)),.3*e))
            rows.append((x,n,f"{r['chi']:.0f}/{r['n']}{star(r)}{' †' if r.get('run') else ''}",pm(*Q['xs'](r)),f'{p[0]:+.1f}',pm(*Q['rt'](r)),f'{p[1]:+.1f}',pm(*Q['c'](r)),f'{p[2]:+.1f}'))
    return tab(('ξ','subset','χ²/data','x_σ','pull','x_t/4x_p','pull','c','pull'),rows)
def couplings():
    import theory as th; rows=[]
    for x in XI:
        r=REC[x]['ref']; P,E=r['P'],r['err']; xx=th.xp_of(r['kind'],P[0]); ex=E[0] if r['kind']=='e' else 16*xx*xx*E[0]; rows.append((x,'(4,0)' if r['kind']=='e' else '(0,2)',pm(xx,ex),*[pm(P[i],E[i]) for i in range(1,7)],pm(*r['b']['go']),pm(*r['b']['c3']),*[pm(*r['b'][k]) for k in ('w33','w51a','w51b')],npars(r)))
    return tab(('ξ','V','x_p(20)','g(20)','γ(20)','u(20)','b_T','b_W','g₁₂(20)','g̃₀','c₃','w₃₃','w₅₁','w₅₁′','parameters of the reference fit'),rows)
def endpoint():
    t=open(os.path.join(DATA,'record7/endpoint.txt')).read().strip().split('\n'); rows=[]
    for l in t: n=l[:14].strip(); m=re.search(r'xi\*=([\d.]+) T\*=([\d.]+)',l); q=re.findall(r'([\d.]+): w=(\S+) g=(\S+) chi2=(\S+)',l); rows.append((n,m[1],m[2],*[f'{w}, {g}, {c}' for _,w,g,c in q]))
    return tab(('variation','ξ*','T*')+tuple(f'ξ = {x}: w(20), g(20), χ²/data' for x in ('3.0','3.2','3.4','3.5')),rows)
def endshort():
    t=endpoint().split('\n'); v=[float(l.split('|')[2]) for l in t[2:]]; return '\n'.join(t[:3])+f"\n\n{len(v)-1} variations of the fit (T13) give ξ* = {min(v):.3f} … {max(v):.3f}."
def r4table(): r=J('r4fit'); assert all(abs(r[q][0]-8.00998)<4e-4 for q in ('0','t','pl','h')); return f"{r['all'][0]:.5f}, weighted mean over four levels, single levels {min(r[q][0] for q in ('0','t','pl','h')):.5f}–{max(r[q][0] for q in ('0','t','pl','h')):.5f}"
def k5sym(): v=[q['k5'] for q in J('sym')['KT']]; return f"{min(v):.3f}–{max(v):.3f}"
def symtext():
    o=J('sym'); a=lambda k,i:[q['a'][i] for q in o[k]]; v=[q['k5'] for q in o['Potts'] if q['deg']==4]; va=[q['k5'] for q in o['Potts']]; assert all(abs(x+.5)<2e-6 for k in o for x in a(k,0)); r=lambda v,d:f"{min(v):.{d}f}" if f"{min(v):.{d}f}"==f"{max(v):.{d}f}" else f"{min(v):.{d}f} … {max(v):.{d}f}"
    return f"a₂ = −.500000 at both ends; a₃ = {r(a('KT',1),5)} (KT), {r(a('Potts',1),6)} (Potts), exact −.176777; k₅ = {k5sym()} from the KT point, from the Potts point {min(v):.2f}–{max(v):.2f} with the highest degree of the interpolation and {min(va):.2f}–{max(va):.2f} in all versions (not precise), exact 3/8".replace('-','−')
def k4num(): r=[abs(a) for q in J('ttbar')['k6'] for a in q['a1']]; return num(max(r))
e1=lambda v:f"{v:+.1e}".replace('e-0','·10^-').replace('e-','·10^-')
def sup(v):
    """+1.4e-08 -> +1.4·10⁻⁸"""
    a,b=f"{v:+.1e}".split('e'); return f"{a}·10{str(int(b)).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))}".replace('-','−')
def xxz():
    o={r['w']:r for r in J('xxz')['b']}; R=[]; Ns=(32,128,512,2048)
    for w in (.09,.22,.42,.6):
        r=o[w]; ix=[r['N'].index(n) for n in Ns]
        for j,n in ((2,'x_t − c/12'),(1,'x_p − c/12'),(0,'−c/12')): R.append((w if j==2 else '','; '.join(f"{r['g'][i]:.3f}" for i in ix) if j==2 else '',n,*[sup(r['d'][i][j]) for i in ix]))
    return tab(('w','g at these N','level',*[f'N = {n}' for n in Ns]),R)
def xxztext():
    X=J('xxz'); m=lambda j,n:max(abs(r['d'][r['N'].index(n)][j]) for r in X['b']); W=[r['w'] for r in X['b']]
    return (f"(Bethe ansatz against exact diagonalisation for N = 10: all differences below {num(X['ed'])}.) At N = 2048 the theory is wrong by at most {sup(m(2,2048))[1:]} for x_t − c/12, {sup(m(1,2048))[1:]} for x_p − c/12 and {sup(m(0,2048))[1:]} for the ground state in these examples ({len(W)} values of w from {min(W):g} to {max(W):g}), although x_p and the couplings still run there. (Closer to w = 0 the difference grows slowly: 2.7·10⁻⁸ at w = .03, `reviews/review_M3f.md`; the smallest w of the dimer fits is .06.) "
     f"The difference is largest for x_t at small N. It is described by a term c g²/N² with c ≈ −8 to −20. Such a term is allowed for the chain, whose Hamiltonian is not isotropic (operators of spin 2, e.g. a descendant of V), and forbidden on the square lattice by the fourfold rotation symmetry. The reviewer of this section tested this explanation with the isotropic six-vertex model, which has the same Bethe roots, g_a and u_a but no operators of spin 2 (`reviews/review_M3d.md`): there the coefficient is about −.5 instead of −10 to −19 (w = .42–.75, N = 128), and below .2 in absolute value when the pole of Q^T and Q^W at w = 1 (Section 4.3) is restored.\n\n"
     f"*Range of the test.* g is at most .17 for N ≥ 32, while in the dimer fits at ξ ≤ .05 g is {min(gmin16(x) for x in XI if x<=.05):.2f}–{max(gmin16(x) for x in XI if x<=.05):.2f} at ℓ = 16. There the orders beyond the ones used are less negligible; they are covered by variations (Section 5.3). The second spin-4 current is hardly tested, because its amplitude is small in the chain.")
def xxzpole():
    c=[r for r in J('xxz')['c'] if r['w'] in (.24,.26,.28,.3,.315,.35,.36,.37,.38)]; f=lambda l,j,d:[f"{r[l][j][0]:+.{d}f}".replace('-','−') for r in c]
    return tab(('w',*[f"{r['w']:g}" for r in c]),[('x_t, r₆ = 0',*f('0',2,1)),('x_t, r₆ = −17.10',*f('exact',2,1)),('x_p, r₆ = 0',*f('0',1,2)),('x_p, r₆ = −17.10',*f('exact',1,2)),('ground state, r₆ = 0',*f('0',0,2)),('ground state, r₆ = −17.10',*f('exact',0,2))])
def xxzpoletext():
    X=J('xxz'); m=lambda j:max(abs(r['exact'][j][0]) for r in X['c']); d=lambda j,q:(min(r['h'][j][q] for r in X['d']),max(r['h'][j][q] for r in X['d'])); f=lambda t:f"{t[0]:+.2f} … {t[1]:+.2f}".replace('-','−'); assert all(r['0'][j][0]*r2['0'][j][0]<0 for j in range(3) for r in X['c'] if r['w']==.315 for r2 in X['c'] if r2['w']==.35)
    return f"Without r₆ the coefficients of all three levels have a pole at w = 1/3 and change sign there; with the exact value the pole is gone. (This checks the calculation; it is no independent evidence for r₆, which was determined from this pole.) What is left is small: at most {m(2):.1f} for x_t, {m(1):.2f} for x_p and {m(0):.2f} for the ground state. For {min(r['w'] for r in X['d']):g} ≤ w ≤ {max(r['w'] for r in X['d']):g} and N up to 2048 (fit without the last term) h = {f(d(2,0))} for x_t, {f(d(1,0))} for x_p and {f(d(0,0))} for the ground state. So the g⁶ terms that the theory leaves out are well inside the prior widths of Section 5.1 (2 and 10).\n\n"+xxzk()
def r1text():
    n='pole at w=1 of g^2 b'; sh=lambda X,k='rt':max(abs(REC[x][n][k][0]-REC[x]['ref'][k][0]) for x in X); lo=[x for x in XI if x<=.05]; hi=[x for x in XI if x>.05 and x<=1.8]; top=[x for x in XI if x>1.8]; return f"It changes x_t/4x_p by at most {num2(sh(lo))} for ξ ≤ .05, {num2(sh(hi))} for .1 ≤ ξ ≤ 1.8 and {num2(sh(top))} for larger ξ, always less than {max(1,math.ceil(100*max(abs(REC[x][n]['rt'][0]-REC[x]['ref']['rt'][0])/tot(x,'rt')[1] for x in XI))):.0f} % of the quoted error."
def nextnum():
    n=('pole at w=1 of g^2 b','flow: one order more'); d={x:max(abs(REC[x][k]['rt'][0]-REC[x]['ref']['rt'][0]) for k in n) for x in XI}; w=max(XI,key=lambda x:d[x]); assert w==.001 and all(d[x]<1e-5 for x in XI if x>=.02),d; return dict(NEXTMAX=sup(d[w])[1:],NEXTFRAC=f"{100*d[w]/tot(w,'rt')[1]:.0f} %")
def xxzk():
    import at7
    E=J('xxz')['e']; n=len(E[0]['k5']); f=lambda k,q:[{'k5':at7.K5,'k6':at7.K6}[k]+r[k][q][0] for r in E]; r=lambda v:f"{min(v,key=abs):.2f} to {max(v,key=abs):.2f}".replace('-','−'); d=lambda k:math.ceil(100*max(abs(r[k][q][0]) for r in E for q in range(n))-1e-9)/100; assert n==3 and d('k6')<.1
    return (f"*k₅ and k₆ from the chain.* The levels of the chain also test these two constants without the evenness argument of Section 4.2. One of them is fitted to x_p at w = {', '.join(f"{q['w']:g}" for q in E)} together with terms that the theory leaves out (for k₆ with k₇ = 3/16 + 4k₆). The result depends on the choice of these terms. With h g⁶ and c g²/N² (N ≥ 256) k₅ = {r(f('k5',0))} and k₆ = {r(f('k6',0))}; with h₈g⁸ in addition (N ≥ 128) k₅ = {r(f('k5',1))} and k₆ = {r(f('k6',1))}; with a further term g⁴/N² (N ≥ 64) k₅ = {r(f('k5',2))} and k₆ = {r(f('k6',2))}. "
     f"So the chain confirms the exact values .375 and −.177 to about {d('k5'):.2f} and {d('k6'):.2f}, not better; k₆ = 0 is excluded. (With the exact values x_p − c/12 of the chain at N = 2048 is reproduced to {sup(max(abs(q['d'][-1][1]) for q in J('xxz')['b']))[1:]} without a free term, table above. An earlier version of this paragraph gave only the third set and explained the shift of k₆ by the neglected term k₈g⁸. That was wrong: its effect has the opposite sign and is at least four times smaller, `reviews/review_M3e.md`.)")
def beyond():
    """xi between the end of the tables of F, H (w=1.3) and w=1.8"""
    import pole32,record7,io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): q=pole32.main()
    X=[x for x in XI if record7.inT(x)]; n=record7.GT; d=chiat(); B={q['xi']:q for q in J('narrow') if q['name']=='g34' and q['pr']=='reference'}; r={x:REC[x][n] for x in X}; w=lambda x:16*REC[x]['ref']['P'][0]-2; an=' and '.join; assert all(r[x]['conv'] and B[x]['imp']['conv'] and abs(B[x]['free']['chi']-r[x]['chi'])<.1 for x in X); sh=lambda k:max(abs(r[x][k][0]-REC[x]['ref'][k][0])/tot(x,k)[1] for x in X)
    return (f"For 1.3 < w < 1.8 the programs use the last value, for w > 1.8 (ξ = .6) these terms are left to the free amplitudes. Two fugacities lie between: ξ = {an(f'{x:g}' for x in X)} with w(20) = {an(f'{w(x):.2f}' for x in X)}. There the value used is not a computed coefficient. H of x_t has a pole at w = 3/2, where g⁴ ∝ ℓ⁻⁶ (four operators V produce operators of dimension 8). Extrapolated from the tables, its residue is {q['x_t'][0]:.1f}–{q['x_t'][1]:.1f}, that of x_plaq {q['x_plaq'][0]:.1f}–{q['x_plaq'][1]:.1f}, those of x_p and of the ground state are below .01 (`pole32.py`). Near the pole g⁴ and ℓ⁻⁶ are almost the same function and only their sum is finite, so the tables cannot simply be continued. "
     f"A variation of Section 5.3 therefore leaves the difference free. It changes x_t/4x_p by {an(num2(abs(r[x]['rt'][0]-REC[x]['ref']['rt'][0])) for x in X)} and 4x_p·x_plaq by {an(num2(abs(r[x]['rp'][0]-REC[x]['ref']['rp'][0])) for x in X)}, at most {100*max(sh('rt'),sh('rp')):.0f} % of the quoted error. χ² falls by {an(f"{REC[x]['ref']['chi']-r[x]['chi']:.0f}" for x in X)}, and imposing (A)–(D) raises it by {an(f"{B[x]['imp']['chi']-B[x]['free']['chi']:.1f}" for x in X)} instead of {an(f'{d[x,"ref"]:.1f}' for x in X)}. (Earlier versions did not mention this gap; it was pointed out in `reviews/review_M3e.md`. The low-parameter fits at these two fugacities use the last value, too. There a free g⁴ coefficient of x_t moved x_t/4x_p by 6.1 and 2.4·10⁻⁵ towards 1, 1.2 and 1.0 quoted errors of level 2, in a test with version 10, `reviews/review_M3f.md`.)")
def pole12(): return {r['xi']:r for r in J('pole12')}
def p12rise(q): return q['imp']['chi']-q['free']['chi']
def p12table(X=(.05,.1,.15,.2,.3,.4,.6)):
    O=pole12(); u=lambda q,k:f"{1e5*(q['free'][k][0]-1):+.2f}({1e5*q['free'][k][1]:.2f})".replace('-','−'); d=lambda r:(f"{r['delta'][0]:+.2f}({r['delta'][1]:.2f})" if r.get('delta') else '–').replace('-','−'); rows=[]
    for x in X:
        o,n=O[x]['old'],O[x]['new']; rows.append((x,*[f"{r['reference']['free']['chi']:.1f} / {r['reference']['imp']['chi']:.1f}" for r in (o,n)],*[f"{p12rise(r['narrow']):.1f}" for r in (o,n)],*[u(r['reference'],k) for k in ('rt','rp') for r in (o,n)],*[d(r) for r in (o,n)]))
    return tab(('ξ','χ² free / imposed, version 10','now','rise with the narrowest priors, version 10','now','x_t/4x_p − 1 [10⁻⁵], version 10','now','4x_p·x_plaq − 1 [10⁻⁵], version 10','now','δ, version 10','δ now'),rows)
def p12res():
    """residues of S12 against the operators that are fed (at7.py)"""
    import at7
    R=at7._R12; x0=at7._x0; d=max(abs(R[j,0][0]+at7._rho(j,x0[0])) for j in at7.ALL); a,b=R['pl',0][1],at7._r4('pl',x0[1]); assert d<2e-5 and abs(a/b-1)<.015 and all(abs(R[j,0][1])<1e-5 for j in ('0','s')); return d,abs(a/b-1),{j:R[j,0][1] for j in ('p','t','pl')},R['p',1][2],R['s',1][2]
def p12texts():
    d,q,r4,r5,r5s=p12res(); O=pole12(); X=[x for x in XI if .1<x<=.4]; an=lambda v:', '.join(v); f=lambda v,k=2:f"{v:+.{k}f}".replace('-','−'); m=lambda x:O[x]['missing']; t=lambda X_:an(f'{x:g}' for x in X_)
    return dict(P12RES=f"(For x_p, x_t, x_plaq in the row geometry r₄ = {an(f(v,4) for v in r4.values())}: two couplings, fitted to x_p and x_t, reproduce the third to {100*q:.0f} %. For x_p r₅ = {f(r5,4)}, for σ {f(r5s,4)}.)",
     P12MISS=f"In the coefficient of x_t (row geometry; the table without its pole terms is .56–.38) the first part was {an(f(m(x)['one']['t']) for x in X)} at ξ = {t(X)}, the second, before the ℓ⁻⁴ term is subtracted, {an(f(m(x)['two']['t']) for x in X)}.",
     P12NEW=', '.join(f"{O[x]['new']['reference']['free']['chi']:.0f}" for x in (.2,.3,.4)),P12CHK=f"equal to {num(d)}; to {100*q:.0f} % with the interpolated table (equal with the closed formula, `reviews/review_M3g.md`)",P12NEW6=f"{O[.6]['new']['reference']['free']['chi']:.0f}",P12EXACT=p12exact())
def p12exact():
    """fits of reviewer M3g with the closed formulas of S12 (reviews/scratch_M3g/int1.log, int6.log: 1e5*(x_t/4x_p-1), 1e5*(4x_p x_plaq-1)) against the reference fits"""
    V={.15:(-.88,.57),.2:(-.06,.29),.3:(-.02,.25),.4:(-.08,-.03),.6:(-.60,.91)}; d=max(abs(1e5*(REC[x]['ref'][k][0]-1)-v) for x,r in V.items() for k,v in zip(('rt','rp'),r)); assert d<.1,d
    return f"With the closed formulas instead of the table, in the reviewer's own program, x_t/4x_p and 4x_p·x_plaq differ from the reference fits by at most {num2(d*1e-5)} at ξ = .15–.6."
def p12delta():
    O=pole12(); D={x:O[x]['new']['delta'] for x in (.15,.2,.3,.4) if O[x]['new'].get('delta')}; b=[x for x in D if abs(D[x][0])>2*D[x][1]]; assert b in ([],[.4]) and all(O[x]['old'].get('delta') and O[x]['old']['delta'][0]<-2*O[x]['old']['delta'][1] for x in (.15,.2,.3,.4))
    return f"(At ξ = .4 it is {D[.4][0]:.1f}({D[.4][1]:.1f}). This point lies next to the pole at x_p = .268, where the exponent of g₁₂² is close to 4 and other terms with the same exponent, γ²g² and γg₁₂g, have a pole as well and are not computed.) " if b else ''
def g12hi():
    r=[(x,REC[x]['ref']['P'][6],REC[x]['ref']['err'][6]) for x in XI if x>=.8]; w=max(r,key=lambda t:abs(t[1]/t[2])); return f"For ξ ≥ .8, where the term is left to free amplitudes, g₁₂ is {abs(w[1]/w[2]):.1f} errors or less from zero."
def p12ghost():
    """prediction of the largest sizes from the smaller ones (Section 5.5, T17) before and after the correction"""
    A=json.load(open(os.path.join(DATA,'record7/ghost_v10.json'))); G={r['xi']:r for r in J('check_ghost')}; X=(.15,.2,.3,.4); assert all(G[x]['rms']<A[f'{x:g}']['rms'] for x in X)
    return f"The prediction of the largest sizes from the smaller ones (Section 5.5) improves, too: the root mean square of (data − prediction)/error falls from {', '.join(f'{A[format(x,"g")]["rms"]:.2f}' for x in X)} to {', '.join(f'{G[x]["rms"]:.2f}' for x in X)} at ξ = {', '.join(f'{x:g}' for x in X)}. "
def p12low():
    """level 2 (no priors): scatter of the residuals with the corrected term relative to version 10"""
    A=json.load(open(os.path.join(DATA,'record7/minfree_v10.json'))); M={m['xi']:m for m in J('check_minfree')}; K1,K2=('14','16','17'),('14+','16+','17+'); r=lambda x,K0:[100*(M[x][k]['rms']/A[f'{x:g}'][k]['rms']-1) for k in K0 if M[x].get(k) and A[f'{x:g}'].get(k)]; assert all(len(r(x,K1+K2))==6 for x in (.15,.2,.3,.4,.6)) and max(r(.15,K1+K2)+r(.2,K1+K2))<0 and max(r(.6,K1))<0<min(r(.6,K2))
    rg=lambda v:f"{min(map(abs,v)):.0f}–{max(map(abs,v)):.0f} %"; pc=lambda v:f"{v:+.0f}".replace('-','−'); m=r(.3,K1+K2)+r(.4,K1+K2)
    return (f"The low-parameter fits (level 2), which have no priors, profit less. The scatter of their residuals in the six versions with four free deviations falls by {rg(r(.15,K1+K2))} at ξ = .15 and by {rg(r(.2,K1+K2))} at ξ = .2, and {f'falls by up to {-min(m):.0f} %' if max(m)<.5 else f'changes by {pc(min(m))} to {pc(max(m))} %'} at ξ = .3 and .4. At ξ = .6 the result is mixed: it falls by {rg(r(.6,K1))} in the three versions with the calculated terms alone, but rises by {rg(r(.6,K2))} in the three with additional free terms, and x_t/4x_p of level 2 changes from {pm(*lowval(A['0.6'],'rt'))} to {pm(*lowval(M[.6],'rt'))}. "
     f"The term is used there because it is calculated, not because all fits prefer it (values of version 10: `data/record7/minfree_v10.json`). ")
def p12mixed():
    """what did not improve with the corrected term (review M3h)"""
    O=pole12(); A=json.load(open(os.path.join(DATA,'record7/minfree_v10.json'))); M={m['xi']:m for m in J('check_minfree')}; q=lambda k:O[.15][k]['narrow']['free']['rt']; f=lambda v:f"{1e5*(v[0]-1):+.1f}({1e5*v[1]:.1f})·10⁻⁵".replace('-','−'); z=lambda v:abs(v[0]-1)/v[1]; L=[x for x in XI if x<.05]; de=[O[x]['old']['reference']['free']['ev']-O[x]['new']['reference']['free']['ev'] for x in L]; s=lambda S,k:z(S['16+'][k]); assert z(q('new'))>1.5 and min(de)>0 and L==[.001,.005,.02]
    return (f"Not everything improved. At ξ = .15 the rise with the narrowest priors stays {p12rise(O[.15]['new']['narrow']):.1f}, and x_t/4x_p − 1 with these priors is {f(q('new'))}, {z(q('new')):.1f} posterior errors, instead of {f(q('old'))}. At ξ = .6 two level-2 values are farther from 1 than before, in units of the scatter error: x_t/4x_p by {s(M[.6],'rt'):.1f} instead of {s(A['0.6'],'rt'):.1f}, 4x_p·x_plaq by {s(M[.6],'rp'):.1f} instead of {s(A['0.6'],'rp'):.1f} (the scatter alone is no error estimate at this level, Section 5.2). At ξ = .001, .005 and .02, which are not in the table, the term makes little difference: ln E is lower by {', '.join(f'{v:.1f}' for v in de)}, and at ξ = .02 the free fit with the higher evidence has χ² = {O[.02]['new']['reference']['free']['chi']:.1f} instead of {O[.02]['old']['reference']['free']['chi']:.1f}. ")
def p12dmax():
    O=pole12(); v=sorted(((abs(O[x]['new']['delta'][0])/O[x]['new']['delta'][1],x) for x in O if O[x]['new'].get('delta')),reverse=True)[:2]; assert v[0][0]<2; return f"The largest values are now {v[0][0]:.1f} errors (ξ = {v[0][1]:g}) and {v[1][0]:.1f} errors (ξ = {v[1][1]:g}). "
def narrowall():
    """narrowest priors at all fugacities (review M3h)"""
    d=chiat(); n='s.1 kG1'; w=sorted(XI,key=lambda x:-d[x,n])[:3]; r=pole12()[.15]['new']['narrow']['free']['rt']; E={q['xi']:q['ev'] for q in J('check_evidence')}; k=[tuple(t[:3]) for t in E[XI[0]]].index((.1,1.,1.)); return dict(sum=sum(d[x,n] for x in XI),top=w,val=[d[x,n] for x in w],rt=r,z=abs(r[0]-1)/r[1],pref=all(E[x][k][3]>E[x][0][3] for x in XI))
def errortext():
    """the error in the g12^2 term found in version 11 (pole12.py)"""
    O=pole12(); R=lambda x,k,p='reference':O[x][k][p]; rp=R(.2,'old')['free']['rp']; assert all(R(x,k,p)[f]['conv'] for x in (.05,.1,.15,.2,.3,.4) for k in ('old','new') for p in ('reference','narrow') for f in ('free','imp')); assert max(p12rise(R(x,'new')) for x in (.2,.3))<2.5 and max(p12rise(R(x,'new','narrow')) for x in (.2,.3))<4 and abs(R(.2,'new')['free']['rp'][0]-1)<1.5*R(.2,'new')['free']['rp'][1]
    return (f"*An error of the theory that these fits revealed.* In version 10 the rise of χ² was {p12rise(R(.2,'old')):.1f} and {p12rise(R(.3,'old')):.1f} at ξ = .2 and .3 ({p12rise(R(.2,'old','narrow')):.0f} and {p12rise(R(.3,'old','narrow')):.0f} with the narrowest priors), and 4x_p·x_plaq at ξ = .2 deviated from 1 by {(rp[0]-1)/rp[1]:.1f} posterior errors. We had read this as omitted terms of unusual size. The reason was a calculated term that was used wrongly: the second order in the coupling g₁₂ of the (1,2) operator. Its coefficient has poles where g₁₂² is resonant with other operators. The pole terms had been subtracted with constant residues, whereas the flow equations return one of them with the residue at the actual x_p and the other two had been left to free amplitudes of a fixed power of ℓ, which is right at the poles only (Section 4.3). The remainder follows from the calculated coefficients and contains no free parameter. Its effect (`pole12.py`, `data/record7/pole12.txt`; four constraints for the rise):\n\n{p12table()}\n\n"
     f"The last two columns are a test: δ is a shift of the coefficient of x_t, opposite in the two geometries, fitted to the data with (A)–(D) imposed and the narrowest priors; it should be zero if nothing is missing in this term. {p12dmax()}{p12delta()}{p12ghost()}{p12low()}{p12mixed()}The error was noticed because one additional term of x_t with a free exponent removed the misfit at ξ = .15–.4; it preferred exponents of 2.5–3.5 and opposite signs in the two geometries, the properties of g₁₂². For ξ ≤ .6 the term is now calculated; at ξ = .6 the calculated coefficient had been left out, and only the part returned by the flow was present (found by the reviewer of the correction, who also found that the first form of the new term was wrong next to a pole, at ξ = .4; `reviews/review_M3g.md`, Section 4.3). {g12hi()} The correction was made after the deviations had been seen (Section 9, item 12), but it is fixed by the calculated coefficients; no number in it was adjusted. Its form was changed once, after the first version had failed the test with δ at ξ = .4 (+1.5(.5)); the change follows from the reviewer's derivation (`history.md`, item 29 (f)).")
def sixtext():
    H={(q['xi'],q['fix']):q for q in J('kside')['six']}; X=sorted({x for x,_ in H}); assert all(q['conv'] for q in H.values()); d=lambda x:abs(H[x,'free']['rt'][0]-REC[x]['ref']['rt'][0]); lo=[x for x in X if x<=.1]; hi=[x for x in X if x>.1]; c=chiat(); r=lambda x:(c[x,'ref'],H[x,'AT']['chi']-H[x,'free']['chi']); w=max([x for x in X if r(x)[1]>=0],key=lambda x:abs(r(x)[1]-r(x)[0])); e={f:[H[x,f]['ev']-REC[x]['AT imposed' if f=='AT' else 'ref']['ev'] for x in X] for f in ('free','AT')}; z=lambda v:f"{min(v):+.1f} … {max(v):+.1f}".replace('-','−')
    return f"With width 2 x_t/4x_p changes by at most {num2(max(d(x) for x in lo))} for ξ ≤ .1 and {num2(max(d(x) for x in hi))} for {hi[0]:g} ≤ ξ ≤ {hi[-1]:g}. The rise of χ² with (A)–(D) imposed changes most at ξ = {w:g}, from {r(w)[0]:.1f} to {r(w)[1]:.1f}{g6two()}. ln E with width 2, relative to width 10, is {z(e['free'])} with free deviations and {z(e['AT'])} with (A)–(D) imposed{'; the data hardly distinguish the two widths' if max(map(abs,e['free']+e['AT']))<2.5 else ''} (`kside7.py`)."
def cuta(): C={p['xi']:1e4*(p['rt'][0]-1) for p in J('kside')['cut'] if p['cut']=='a' and p['fix']=='free'}; v=[f"{C[x]:.1f}".replace('-','−') for x in (.001,.005,.02)]; return f"{v[0]}, {v[1]} and {v[2]}"      # x_t/4x_p-1 with k5, r4 only
def gmin16(x):
    import at7; P=REC[x]['ref']['P']; return at7.flow('m',[*P[:4],P[4]/400,P[5]/400,P[6]],[math.log(16/20)])[0][1]   # coupling g at the smallest size of the reference fits
def ktpost(X):
    """the points next to the close-packed end: influence of the constants of the flow of V (kside7.py), of the orders g^7..g^10 and of the two-level analysis"""
    import at7
    K=J('kside'); d=chiat(); q={x:REC[x]['ref']['rt'] for x in X}; GN='orders g^7-g^10'; FN='flow: one order less'; FM='flow: one order more'; C={(p['xi'],p['fix'],p['cut']):p for p in K['cut']}; Y=sorted({x for x,_,_ in C}); assert all(p['conv'] for p in C.values()); u=lambda v,k=1:f"{1e5*v:+.{k}f}".replace('-','−'); dv=lambda r:f"{u(r['rt'][0]-1)}({1e5*r['rt'][1]:.1f})"; rise=lambda x,c:C[x,'AT',c]['chi']-C[x,'free',c]['chi']
    t=tab(('ξ','k₅, r₄ only: x_t/4x_p − 1 [10⁻⁵]','rise of χ²','with r₆','rise of χ²','all constants','rise of χ²'),[(f'{x:g}',*[c for k in 'abc' for c in (dv(C[x,'free',k]),f"{rise(x,k):.1f}".replace('-','−'))]) for x in Y]); g16=gmin16(X[0])
    o=K['r6opt']; n=max(abs(C[x,'free','a']['rt'][0]-1)/C[x,'free','a']['rt'][1] for x in X); E={(r['xi'],r['ef']):r for r in J('check_efscan')}; assert all(r['convAT'] for r in E.values()); sh=lambda x,k:abs(REC[x][k]['rt'][0]-q[x][0])
    return (f"*The constants of the flow at the close-packed end.* At ξ = {' and '.join(f'{x:g}' for x in X)} x_t/4x_p − 1 = {' and '.join(dv(REC[x]['ref']) for x in X)}, in units of 10⁻⁵ with the posterior error in parentheses, and imposing (A)–(D) raises χ² by {' and '.join(f'{d[x,"ref"]:.1f}' for x in X)}. This agreement depends on the higher constants of Section 4.2: g is as large as {g16:.2f} there (ξ = {X[0]:g}, ℓ = 16), and the T T̄ coupling, which acts on the levels in proportion to (x_j−1/12)² − 1/144, is felt 20 times more by x_t than by x_p. The fits with the flow cut at lower orders (ξ ≤ {Y[-1]:g}; rise of χ² for the four constraints):\n\n{t}\n\n"+(
     f"Without r₆ the relation x_t = 4x_p would seem to be violated by up to {n:.1f} posterior errors at these two points. In version 9, which lacked r₆ as well but had k₅ = 0 and r₄ = 8, the deviations were similar (3.0 and 3.4 posterior errors); the quoted error covered them only through the variation of k₅, which was then treated as unknown (Section 9, item 11). At ξ = .02 the rise is slightly negative because the free fit has two minima (Section 1). The dimer data alone would lead to a similar value: if r₆ is a free constant common to the {len(Y)} fugacities, the evidence is highest for r₆ = {o['free'][0]:.1f} ± {o['free'][1]:.1f} with free deviations and for {o['AT'][0]:.1f} ± {o['AT'][1]:.1f} with (A)–(D) imposed. The exact value, −17.10, lies {abs(o['free'][0]+17.1)/o['free'][1]:.1f} and {abs(o['AT'][0]+17.1)/o['AT'][1]:.1f} of these errors above it. This is no precise test, because a fitted r₆ also absorbs the orders that are omitted (`kside7.py`, `data/record7/kside_r6.txt`).\n\n").replace('-','−')+
     f"What remains uncertain here: k₆, k₇ and r₈ together move x_t/4x_p by {' and '.join(num2(sh(x,FN)) for x in X)}, the next order of the flow (k₈, k₉, r₁₀) by {' and '.join(num2(sh(x,FM)) for x in X)}, free amplitudes of natural size for g⁷–g¹⁰ by {' and '.join(num2(sh(x,GN)) for x in X)} (the posterior error becomes {' and '.join(num2(REC[x][GN]['rt'][1]) for x in X)}), and an error of the shift S of the two-level analysis ten times larger than assumed by {' and '.join(num2(abs(E[x,10.]['rt'][0]-q[x][0])) if 'rt' in E[x,10.] else '?' for x in X)} (`efscan7.py`).")
def ktend():
    """Section 1: the points next to the close-packed end"""
    X=[x for x in XI if x<.02]; r=[tot(x,'rt') for x in X]; m=[lowval(q,'rt') for q in J('check_minfree') if q['xi'] in X]; K=kside(); K0=('14','16','17','14+','16+','17+')
    n7={q['xi']:sum(bool(q.get('7 '+k) and q['7 '+k]['conv'] and q['7 '+k].get('run')) for k in K0) for q in J('check_minfree') if q['xi']<.1}; n4={q['xi']:sum(bool(q.get(k) and q[k]['conv'] and q[k].get('run')) for k in K0) for q in J('check_minfree') if q['xi']<.1}; assert not any(n4.values()); w=[x for x in n7 if n7[x]]; lowrun='' if not w else f" (At level 2 with seven free deviations {n7[w[0]]} of the six versions of the fit runs away at ξ = {w[0]:g}.)"; assert len(w)<=1 and (not w or n7[w[0]]==1)
    return f"The points ξ = {' and '.join(f'{x:g}' for x in X)} (x_p = {' and '.join(pm(*tot(x,'xp')) for x in X)}; 1/2 at the end point) were added at the end of this work. There the energy level crosses the level of the marginal operator within the range of sizes, and it has to be separated from it by a two-level analysis (Section 4.3), an additional input. Result of level 3: x_t/4x_p = {' and '.join(pm(*a) for a in r)}; level 2: {' and '.join(pm(*a) for a in m)}. For all ξ ≤ .05 the errors are {K['RNK3']} at level 3, {K['RNK2']} at level 2 and {K['RNK1']} at level 1; correction exponents alone give no useful test here, because the logarithms of the KT point are not described by them. The level-3 result needs the flow of the marginal coupling beyond the orders found by perturbation theory. The further constants follow from Lukyanov's exact results for the XXZ chain by an argument given in Section 4.2, and the theory with them reproduces exact levels of that chain without a free parameter (Section 4.6). Without one of them x_t/4x_p would seem to be {' and '.join(f'{(1-[p for p in J("kside")["cut"] if p["xi"]==x and p["fix"]=="free" and p["cut"]=="a"][0]["rt"][0])*1e4:.1f}' for x in X)}·10⁻⁴ too low, 3–4 posterior errors, as in the earlier versions of this text (Sections 5.3 and 9).{lowrun} {kt0short()}"
def kt():
    """texts of Section 7.1"""
    e=J('ends'); X=[x for x in XI if x<.7]; a='; '.join(f"{v[0]:.5f} [{k}; χ² = {v[2]:.1f} for {len(X)-len(k.split(','))} degrees of freedom]" for k,v in e['Tc0'].items()); g=[v[0] for k,v in e['Tc0'].items() if v[2]<2*(len(X)-len(k.split(',')))]; w={(n,h):(c,r,x) for n,h,c,r,x in e['w2']}; F=('x,x^1.5,x^2,x^2.5,x^3','1,x,x^1.5,x^2','1,x,x^1.5,x^2,x^2.5'); xs=[w[f,h][2] for f in F[1:] for h in (.3,.6)]; W=lambda x:(1/tot(x,'xp')[0]-2)**2; tr=lambda t:t.replace('x^','ξ^').replace('[x','[ξ').replace(',x',',ξ')
    ok=f"{'the acceptable ones give '+' and '.join(f'{v:.5f}' for v in g) if g else 'none of them has an acceptable χ², so no error can be given; the range is '+f'{min(v[0] for v in e["Tc0"].values()):.5f}–{max(v[0] for v in e["Tc0"].values()):.5f}'}"
    return dict(KTTC=tr(a),KTTCOK=ok,KTTC0=f"{np.mean(g):.4f}" if g else f"{np.mean([v[0] for v in e['Tc0'].values()]):.4f}",KTRATIO=f"{min(e['ratio']):.2f} (ξ = {X[int(np.argmin(e['ratio']))]:g}) to {max(e['ratio']):.2f} (ξ = {X[int(np.argmax(e['ratio']))]:g})",KTFAC=f"{W(X[-1])/W(X[0]):.0f}",KTDT=f"{g[0]-tot(X[0],'Tc')[0]:.4f}" if g else '–',
      KTW2=f"a series ξ(a₀ + a₁ξ^½ + … ) with five terms, i.e. x_p(0) = 1/2, reproduces the {len(X)} values for ξ ≤ .6 to {100*w[F[0],.6][1]:.2f} % ({100*w[F[0],.3][1]:.2f} % for ξ ≤ .3); with a constant in addition to three or four terms the fits for ξ ≤ .3 and ξ ≤ .6 give x_p(0) between {min(xs):.3f} and {max(xs):.3f}")
def ktpredtext():
    p=json.load(open(os.path.join(DATA,'blind/pred_kt.json'))); o=[]
    for q,k in (('Tc','T_c'),('xp','x_p')):
        for x in [x for x in XI if str(x) in p[q]]: a=p[q][str(x)]; v=tot(x,q); o.append((k,x,(v[0]-a['mean'])/math.hypot(a['half_range'],v[1])))
    return f"The differences found − predicted, in units of the two errors combined, are {', '.join(f'{d:+.1f} ({k}, ξ = {x:g})' for k,x,d in o)}. "+("The extrapolation is confirmed." if max(abs(d) for *_,d in o)<2 else "Not all of them are compatible with zero: "+', '.join(f'{k} at ξ = {x:g}' for k,x,d in o if abs(d)>=2)+'.')
def kt0text():
    """direct calculation at xi=0 (kt0.py)"""
    K=J('kt0'); R=K['rows']; e=K['ext'][-1]; X0=J('twolevel0')['cross']; ws=[k for k in sorted(K['strips'],key=int) if int(k)>=14]; X=[r for r in R if r['N']>=9]; f=lambda k,n=5:', '.join(f'{r[k]:.{n}f}' for r in X); r=R[-1]; sp=max(q['split'] for q in R); assert sp<1e-7; lo,hi=min(e['p1'],e['p2']),max(e['p1'],e['p2'])
    return (f"*Direct calculation at ξ = 0.* (Note added in the preparation of this submission: the value of T_KT found in this paragraph is not part of the claim; it disagrees with published values and was not examined for this submission.) The same matrices work for close packing (N ≤ {max(q['N'] for q in R)+1}; `kt0.py`). There the winding number is conserved; for odd N its smallest values are ±½, and x̃_p and x̃_plaq are exactly degenerate (to {num(sp)} in the numbers). At the KT point these two levels and x_p (even N) form one SU(2) triplet. The marginal coupling shifts all three by the same amount, so the temperature at which x_p(N) = x̃_p(N) has no logarithmic corrections. This is the first criterion of the level spectroscopy of Nomura and Okamoto as described by Otsuka (arXiv:0908.0120), who notes that the half-charge excitations it needs are absent in the dimer model on ordinary periodic strips; the cylinders with odd N contain them. No fit and no computed coefficient is needed. The crossing (even-N levels interpolated to odd N) is at T = {f('T')} for N = {', '.join(str(q['N']) for q in X)}; the last two values give {e['p2']:.5f} with a correction ∝ 1/N² and {e['p1']:.5f} with one ∝ 1/N. "
     f"So T_KT = {pm((lo+hi)/2,max((hi-lo)/2,5e-5),4)}, in agreement with the extrapolation from ξ ≥ {XI[0]:g}, T_c(0) = {kt()['KTTC0']}. The precision of the reference fits rests on x̃_p = x_p (Section 5.6). Here the temperature where this holds is found to be the end of the critical line also if T_c(ξ) is taken from fits without any partner level (T_c = {pm(REC[XI[0]]['no partners']['Tc'],REC[XI[0]]['no partners']['dTc'])} at ξ = {XI[0]:g}, against {pm(REC[XI[0]]['ref']['Tc'],REC[XI[0]]['ref']['dTc'])} in the reference fit; posterior errors). "
     f"(The exponents themselves are far from their limits because of the logarithms: at the crossing for N = {r['N']} x_p = {r['xp']:.3f}, x_plaq = {r['xpl']:.3f}, x_σ = {r['xs']:.3f}.) Otsuka used the second criterion, (3x_p + x_plaq)/4 = ½, on strips with L ≤ 20 and found K = 1/T = 1.523, i.e. T = .6566 (no error given). It removes only the first order of the marginal coupling: at the crossing temperature the combination is still {(3*r['xp']+r['xpl'])/4:.3f} for N = {r['N']}. On our strips of even width along a lattice axis, the geometry of that paper, the same criterion gives T = {', '.join(f'{K["strips"][k]:.4f}' for k in ws)} for L = {', '.join(ws)}; extrapolations with 1/L² from successive pairs give {K['stripext'][-4][2]:.4f}, {K['stripext'][-3][2]:.4f}, {K['stripext'][-2][2]:.4f}, {K['stripext'][-1][2]:.4f}, still rising. So the lower value of that paper is explained by the slow convergence of this criterion. "
     f"A third estimate uses even sizes only: the two lowest levels of the sector of the energy operator have different winding numbers at ξ = 0 and belong to one multiplet at the KT point; they cross at T = {', '.join(f'{X0[k]:.5f}' for k in ('d 16','d 18','d 20'))} (N = 16, 18, 20) and {', '.join(f'{X0[k]:.5f}' for k in ('r 16','r 18','r 20'))} (L = 16, 18, 20), which approaches the same temperature.")
def kt0fit():
    F=J('kt0')['fits']; return F,F['reference'],[F[k] for k in ('l>=14','s=1','kG=4')]
def kt0err(k,i=0):
    """value and error of a quantity of the fit at xi=0: posterior and largest shift among the variations (free deviations) and the other minima of the reference fit"""
    F,a,V=kt0fit(); assert all(v['conv'] for v in V); return a[k][0],math.hypot(a[k][1],max(abs(v[k][0]-a[k][0]) for v in V+a['minima']))
def kt0short():
    """one sentence for Section 1 and the README"""
    R=J('kt0'); e=R['ext'][-1]; return f"The close-packed point itself (ξ = 0) was computed as well: the KT temperature from a level crossing without any fit, T = {(e['p1']+e['p2'])/2:.4f}, is the end of the line extrapolated from ξ > 0 ({kt()['KTTC0']}; note added in the preparation of this submission: this value of T_KT is not part of the claim; it disagrees with published values and was not examined for this submission), and the theory of the corrections describes the levels there with x_σ = {pm(*kt0err('xs'))}, 4x_p·x_plaq = {pm(*kt0err('rp'))}, c = {pm(*kt0err('c'))} (Section 7.1; (B) is not tested at this point)."
def kt0fittext():
    F,a,V=kt0fit(); b=F['relations imposed']; z=J('kt0')['sizes']; bad=[k for k in F if not F[k]['conv'] and k!='no partners']; assert not bad,bad; g=a['P'][1]; m=a['minima']; l14=F['l>=14']['P'][2]; mg=', '.join(f"{q['P'][2]:+.2f} (ln E {q['ev']-a['ev']:+.1f})" for q in m)
    return (f"*The reference theory at ξ = 0.* The fit of Section 5.1 was repeated at ξ = 0 with x_σ, x_p, x_plaq, c and the partner levels (N ≤ {max(z['even'])}, L ≤ {max(z['row'])}, odd N ≤ {max(z['odd'])}; without x_t, which is degenerate with the marginal operators at this point, so that (B) is not tested). Result: T_c = {pm(*kt0err('Tc'))}, x_σ = {pm(*kt0err('xs'))}, 4x_p·x_plaq = {pm(*kt0err('rp'))}, c = {pm(*kt0err('c'))}, χ² = {a['chi']:.1f} for {a['n']} data; {b['chi']:.1f} with (A), (C), (D) imposed (ln E higher by {b['ev']-a['ev']:.0f}). The errors contain the posterior width and the largest shift among the variations ℓ ≥ 14, s = 1, k_G = 4 and the other minima. "
     +(f"The fit was started from {a['starts']} values of γ(20); besides the minimum with the highest evidence (γ(20) = {a['P'][2]:+.2f}) there {'is one' if len(m)==1 else 'are '+str(len(m))} with ln E lower by less than 10, at γ(20) = {mg}. So γ is not determined at this point (for ℓ ≥ 14 it is {l14:+.2f}), but T_c and the deviations are compatible in all of them. " if m else f"γ(20) = {a['P'][2]:+.2f} (for ℓ ≥ 14 {l14:+.2f}). ")
     +f"Without the partner levels T_c is not determined here (± {F['no partners']['Tc'][1]:.3f}), because x_t is not used. The couplings were not told that this is a KT point: w(20) = {a['w']:.4f}({16e4*a['err'][0]:.0f}), while the separatrix w = √2g − g²/2 is at {a['sep']:.4f} for the fitted g(20) = {g:.4f}; x_p after 80 e-folds of length is {pm(*a['xp'])} (on the separatrix it would be .497, still not 1/2, because w decreases only as 1/ln ℓ).")
def l0text():
    from at7 import L0
    v={x:L0(x) for x in XI}; lo=[v[x] for x in XI if x<=1.4]; hi=[x for x in XI if x>1.4]; return f"{min(lo):.1f}–{max(lo):.1f} for ξ ≤ 1.4 and {', '.join(f'{v[x]:.1f}' for x in hi)} at ξ = {', '.join(f'{x:g}' for x in hi)}"
def compnum():
    """published end point mu_1=.36 on our line"""
    X=[x for x in XI if x>=1.4]; m=[tot(x,'Tc')[0]*math.log(x) for x in X]; q=np.interp(.36,m,[math.log(x) for x in X]); x=math.exp(q); b=[y for y in XI if y>x]; return dict(XI36=f'{x:.2f}',XBEYOND=xirange(b))
ONE=(('only x_s free','xs'),('only x_t free','rt'),('only plaq free','rp'),('only c free','c'))
def single():
    """one deviation free, the other three relations imposed (posterior error of the reference fit; the spread over the variations was not computed for these fits)"""
    return tab(('ξ','x_σ','x_t/4x_p','4x_p·x_plaq','c','ln E: all imposed − all free'),[(x,*[pm(*Q[q](REC[x][n]))+star(REC[x][n])+(' †' if REC[x][n].get('run') else '') for n,q in ONE],f"{REC[x]['AT imposed']['ev']-REC[x]['ref']['ev']:+.0f}") for x in XI])
def singletext():
    d=[((Q[q](REC[x][n])[0]-(.125 if q=='xs' else 1.))/Q[q](REC[x][n])[1],x,q) for x in XI for n,q in ONE]; w=max(d,key=lambda t:abs(t[0])); N=dict(xs='x_σ',rt='x_t/4x_p',rp='4x_p·x_plaq',c='c'); dl=[REC[x]['AT imposed']['ev']-REC[x]['ref']['ev'] for x in XI]
    b=[t for t in d if abs(t[0])>2.5]; dv=lambda t:abs(Q[t[2]](REC[t[1]][dict((q,n) for n,q in ONE)[t[2]]])[0]-(.125 if t[2]=='xs' else 1.)); sh=lambda t:math.sqrt(max(tot(t[1],t[2])[1]**2-Q[t[2]](REC[t[1]]['ref'])[1]**2,0.))
    com='' if not b else f" {len(b)} of them exceed 2.5 errors: "+'; '.join(f'{N[t[2]]}, ξ = {t[1]:g}: {t[0]:+.1f}, i.e. {num2(dv(t))} (largest shift in Section 5.3: {num2(sh(t))})' for t in b)+f". They are the deviations that raise χ² in Section 1. The errors in this table are posterior errors and do not contain the variations of Section 5.3; the largest shifts there are {min(sh(t)/dv(t) for t in b):.1f} to {max(sh(t)/dv(t) for t in b):.1f} times these deviations, so no violation can be claimed from them."
    return f"The largest of the {len(d)} deviations is {w[0]:+.1f} posterior errors ({N[w[2]]}, ξ = {w[1]:g}); {sum(abs(t[0])>1 for t in d)} exceed one.{com} The evidence for all four relations together is higher than for free deviations (prior ±.3 each) by {min(dl):.0f} to {max(dl):.0f} units of ln E at every fugacity; the number depends on that prior width (a prior ten times narrower would lower it by up to 9.2)."
def b24(): return J('check_blind24')
KN={'s':'x_σ','p':'x_p','t':'x_t','pl':'x_plaq','c':'c','sp':'splitting of σ','pb':'x̃_p','tb':'x̃_t','plb':'x̃_plaq'}
def blind24tab():
    rows=[]
    for f,nm in (('pred3','version 5, 16:46 UTC'),('pred6a','version 6, 18:24 UTC')):
        o=b24()[f]['rows']
        for x in XI:
            t={q[3]:q for q in o if q[0]==x}
            if t: rows.append((x,nm,*[(f"{t[k][4]:+.1f} [{t[k][5]*1e7:+.0f}; {t[k][7]*1e7:+.0f}]" if t[k][6]<1e-4 else 'no prediction') for k in ('s','p','t','pl','c','sp')]))
    return tab(('ξ','prediction','x_σ','x_p','x_t','x_plaq','c','splitting'),sorted(rows,key=lambda t:(t[0],t[1])))
def blind24text():
    B=b24(); g=lambda f:[q for q in B[f]['rows'] if q[6]<1e-4]; rm=lambda v:math.sqrt(sum(t*t for t in v)/len(v)); a,b=g('pred3'),g('pred6a'); md=lambda v:sorted(abs(t) for t in v)[len(v)//2]; c=lambda v:{q[0]:q[4] for q in v if q[3]=='c'}; ca,cb=c(a),c(b); wa=[x for x in sorted(ca) if abs(ca[x])>2]; ob=max((q for q in b),key=lambda q:abs(q[4])); na=max((q for q in a if q[3]!='c'),key=lambda q:abs(q[4]))
    return (f"*Predictions made before the data existed.* The spectra L = 24 (17 fugacities) were computed at the end, after two sets of predictions had been stored (`data/blind/`, comparison `blind7.py`, all numbers in T18). The first set was made with the previous version of the theory (l₀ = 4 at all ξ, no ℓ⁻⁸ terms, γ⁴ and γ²g coefficients of σ unknown): {len(a)} numbers, root mean square of (data − prediction)/(predicted error) {rm([q[4] for q in a]):.2f}. "
     f"The levels are predicted correctly (without c the root mean square is {rm([q[4] for q in a if q[3]!='c']):.2f}, the largest {na[4]:+.1f}), **but c failed near the Potts end**: {', '.join(f'{ca[x]:+.1f}' for x in wa)} predicted errors at ξ = {', '.join(f'{x:g}' for x in wa)}. The differences are small ({min(abs(q[5]) for q in a if q[3]=='c' and q[0] in wa)*1e6:.0f}–{max(abs(q[5]) for q in a if q[3]=='c' and q[0] in wa)*1e6:.0f}·10⁻⁶ in c), but the prior widths of the ℓ^{{−n}} terms were too narrow there. After the failure had been seen at ξ = 3.4 and 3.2 the length scale l₀ of these widths was tied to b_T (Section 5.1), and new predictions for the other 15 fugacities were stored before their spectra were computed (for ξ = 3.0 the spectrum existed but had not been looked at). "
     f"This second set has {len(b)} numbers with root mean square {rm([q[4] for q in b]):.2f}; the largest is {ob[4]:+.1f} ({KN[ob[3]]}, ξ = {ob[0]:g}); c: {', '.join(f'{cb[x]:+.1f}' for x in sorted(cb) if x>=1.8)} at ξ = {', '.join(f'{x:g}' for x in sorted(cb) if x>=1.8)}. The median error of the predictions is {num(md([q[5] for q in b]))}, that of a polynomial in 1/L through six sizes {num(md([q[7] for q in b]))}. All predictions for c lie above the data for ξ ≥ {min((x for x in cb if all(cb[y]<0 for y in cb if y>=x)),default=9):g}: a small systematic effect of the omitted orders remains, inside the predicted errors. {blindc()}")
def blindc():
    """c at L=24: are the differences of the second set smaller, or only the predicted errors larger?"""
    B=b24(); d={f:{q[0]:q for q in B[f]['rows'] if q[3]=='c' and q[6]<1e-4} for f in ('pred3','pred6a')}; X=[x for x in XI if x>=1.8 and x in d['pred3'] and x in d['pred6a']]; r=[d['pred6a'][x][6]/d['pred3'][x][6] for x in X]; rm=lambda f,X:1e6*math.sqrt(sum(d[f][x][5]**2 for x in X)/len(X)); hi=[a for x,a in zip(X,r) if x>=2.2]
    return f"**For c the second set is better only because its predicted errors are larger** ({min(hi):.1f}–{max(hi):.1f} times for ξ ≥ 2.2), not because the values are closer to the data: the root mean square of data − prediction for c at the {len(X)} common fugacities ξ ≥ 1.8 is {rm('pred3',X):.1f}·10⁻⁶ in the first and {rm('pred6a',X):.1f}·10⁻⁶ in the second set."
def alet():
    A={.2:.6125,.4:.5710,.6:.5360,.8:.5055,1.0:.4795,1.4:.4355,1.8:.4015,2.6:.3515}; return tab(('ξ','this work','Alet et al. (±0.0002)','difference [1e-4]'),[(x,pm(*tot(x,'Tc')),f'{v:.4f}',f"{(tot(x,'Tc')[0]-v)*1e4:+.1f}") for x,v in A.items()])
def evidence():
    E=J('check_evidence'); rows=[]; T=[(a[0],a[1],a[2],sum(r['ev'][i][3] for r in E),sum(not r['ev'][i][5] for r in E)) for i,a in enumerate(E[0]['ev'])]; r0=T[0][3]
    return tab(('s','factor of l₀','k_G','Σ ln E − reference','fits not converged'),[(a,f'{b:g}',f'{c:.0f}',f'{v-r0:+.0f}',n) for a,b,c,v,n in T])
def evtext():
    E=J('check_evidence'); T=[(a[:3],sum(r['ev'][i][3] for r in E)) for i,a in enumerate(E[0]['ev'])]; b=max(T,key=lambda t:t[1]); return f"The total evidence of the {len(E)} fugacities was computed for {len(T)} choices of (s, factor of l₀, k_G) (T15). It is highest for ({b[0][0]}, {b[0][1]:g}, {b[0][2]:.0f}), {b[1]-T[0][1]:.0f} units of ln E above the reference"
def compare():
    t=subprocess.run([sys.executable,os.path.join(HERE,'compare7.py')],capture_output=True,text=True).stdout.strip().split('\n'); rows=[[c.strip() for c in l.strip('|').split('|')] for l in t if l.startswith('|')][1:]
    return tab(('μ₁','ξ','T_c here','T_c CTMRG (Δμ / Δu)','x_p here','x_p = 2−y_h CTMRG: N,Δμ; P,Δμ; N,Δu; P,Δu','(2−4x_p)/(2−x_p) here','y_t/y_h CTMRG (same order)'),[(*r[:5],'; '.join(r[5].split()),r[6],'; '.join(r[7].split())) for r in rows])
def litnum():
    """differences to arXiv:2401.14830 for mu1>=0 from the table of compare()"""
    r=[[c.strip() for c in l.strip('|').split('|')] for l in compare().split('\n')[2:]]; r=[q for q in r if float(q[0])>=0]; d=[(float(q[0]),float(q[3].split('/')[0])-float(q[2]),float(q[3].split('/')[1])-float(q[2])) for q in r]; x=[abs(float(v)-float(q[4])) for q in r for v in q[5].split(';') if v.strip()!='–']
    yh=[float(v) for q in r for v in q[7].split(';') if v.strip()!='–']; y=[float(q[6]) for q in r]; assert all(float(v)<float(q[6]) for q in r for v in q[7].split(';') if v.strip()!='–')
    al=[float(v)-float(c[2]) for c in ([t.strip() for t in l.strip('|').split('|')] for l in compare().split('\n')[2:]) for v in c[3].split('/')]; assert min(al)>0
    return dict(LITDTMAX=f"{max(al):.3f}",LITN=str(len(compare().split('\n')[2:])),LITDT=f"{min(min(a[1:]) for a in d):.3f}–{max(max(a[1:]) for a in d):.3f}",LITDT0=f"{d[0][1]:.4f} at μ₁ = {d[0][0]:g} to {d[-1][1]:.4f} at μ₁ = {d[-1][0]:g}",LITDX=f"{max(x):.3f}".lstrip('0'),LITY=f"{min(yh):.2f}–{max(yh):.2f} against {min(y):.2f}–{max(y):.2f}".replace('0.','.'))
def e3tab():
    rows=[]; K=[]
    for r in J('check_e3scan'):
        if r['runs']: K=[(a[0],a[1],a[2]) for a in r['runs']]; rows.append((r['xi'],f"{r['natural']:.3f}",*[f"{a[3]:.1e}, {a[4]:+.2f}{'' if a[5] else '*'}" for a in r['runs']]))
    return tab(('ξ','natural size of the γ⁶ amplitude')+tuple(f"ℓ ≥ {l:.0f}: {'γ²g' if n=='E3' else 'γ⁴g'} × {f:g}" for l,n,f in K),rows)
def e3text():
    """is the computed gam^2 g term (E3) needed by the low-parameter fits, l>=16?"""
    v=[(r['xi'],{(a[1],a[2]):a[3] for a in r['runs'] if a[0]==16.}) for r in J('check_e3scan') if r['runs']]; f=lambda k,q:xirange([x for x,d in v if d[k]>q*d['E3',1.]]); l=xirange([x for x,d in v if min(d['E3',0.],d['E3',.5],d['E3',1.5])<.8*d['E3',1.]]); g=[max(d['E5',0.],d['E5',2.])/d['E3',1.] for _,d in v]
    h=lambda k:(f"at ξ = {f(k,1.2)}" if f(k,1.2) else 'nowhere')
    return f"Multiplying the γ²g terms by a factor (T10b, ℓ ≥ 16): the residual is larger by more than 20 % than with the computed value {h(('E3',0.))} for the factor 0, {h(('E3',.5))} for .5 and {h(('E3',1.5))} for 1.5. {'It is smaller by more than 20 % with one of these factors at ξ = '+l+', where the residual is dominated by omitted terms of other kinds. ' if l else ''}So these fits do not confirm the value of E3 (the reference fits reject E3 = 0, Section 6.1). The γ⁴g term of x_t is not tested by them either: with the factor 0 or 2 the residual changes by at most a factor {max(g):.2f}, because the free γ⁶ amplitudes can replace it."
def cross():
    f=lambda a:f"{a[1]:.0f}{'' if a[3] else '*'}" if a[1]==a[1] else '–'; return tab(('ξ','data','reference (deviations free)','deviations = 0','values of “+”, ℓ ≥ 16','values of “+”, ℓ ≥ 17','values of “computed only”, ℓ ≥ 17'),[(r['xi'],r['ref'][2],f"{r['ref'][0]:.1f}",f"{r['AT'][0]:.1f}{'' if r['AT'][2] else '*'}",*[f(a) for a in r['runs']]) for r in J('check_cross')])
NMT={'g3':'g³','g4':'g⁴','g5':'g⁵','g6':'g⁶','G2':'γ⁴','G3':'γ⁶','Gg':'γ²g','GGg':'γ⁴g','Ggg':'γ²g²','12g':'g₁₂²g','G12g':'γg₁₂g','123':'g₁₂³','bG12':'b_Tγg₁₂','b12':'b_Tg₁₂²','bg3':'b_Tg³','bGg':'b_Tγ²g','bG4':'b_Tγ⁴','4':'ℓ⁻⁴','6':'ℓ⁻⁶','8':'ℓ⁻⁸','10':'ℓ⁻¹⁰','g31':'γ³g','G4':'γ⁸','G5':'γ¹⁰','GGgg':'γ⁴g²','G3g':'γ⁶g','G4g':'γ⁸g','ir':'ℓ^(−2−x_p)','ir4':'ℓ^(−4−x_p)','mgg':'γg²','12gg':'g₁₂g²','12i':'ℓ^(−x_p−1/x_p)'}; NML={'s':'x_σ','p':'x_p','t':'x_t','pl':'x_plaq','c':'c/12'}
def amp(n):
    if n[:2]=='E_': return f'{NMT[n[2:]]} (splitting)'
    q=n[2:].split('_'); return (f"{NMT[q[2]]} of {NML[q[1]]} ({dict(diag='diagonal',row='row',odd='partner')[q[0]]})" if q[0] in ('diag','row','odd') else f'{NMT[q[1]]} of {NML[q[0]]}')
def natural(): return tab(('ξ','largest values of (amplitude − mean) / prior width, without sign','amplitudes above 2 widths (of all)','largest contributions at the largest sizes'),[(r['xi'],'; '.join(f'{amp(b)}: {a:.1f}' for a,b in r['pull'][:3]),f"{r['above2']} of {r['npull']}",'; '.join(f"{NMT[m]} of {NML[k]} ({'N' if g=='diag' else 'L'} = {n}): {a:.0e}" for a,g,n,k,m in r['contr'][:3])) for r in J('check_natural')])
def nattext():
    N=J('check_natural'); f=lambda lo,hi,k:max(r[k][0][0] for r in N if lo<=r['xi']<=hi); return f"In the reference fits (T16) no amplitude exceeds {f(0,.2,'pull'):.1f} prior widths for ξ ≤ .2, {f(.3,2.2,'pull'):.1f} for .3 ≤ ξ ≤ 2.2 and {f(2.6,9,'pull'):.1f} for ξ ≥ 2.6; the largest single contribution at the largest sizes is {num(f(0,.05,'contr'))} for ξ ≤ .05, {num(f(.1,1.4,'contr'))} for .1 ≤ ξ ≤ 1.4 and {num(f(1.8,9,'contr'))} for ξ ≥ 1.8."
def num(v): k=math.floor(math.log10(v)); return f"{v/10**k:.0f}·10"+str(k).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
def num2(v): k=math.floor(math.log10(v)); return f"{v/10**k:.1f}·10"+str(k).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
def zeros(s): return re.sub(r'(?<![\w.])\.(\d)',r'0.\1',s)      # .3 -> 0.3 everywhere in the text
def xirange(v):
    """list of fugacities -> text, consecutive ones joined"""
    ix=[XI.index(x) for x in v]; o=[]; i=0
    while i<len(ix):
        j=i
        while j+1<len(ix) and ix[j+1]==ix[j]+1: j+=1
        o.append(f"{v[i]:g}" if i==j else (f"{v[i]:g}, {v[j]:g}" if j==i+1 else f"{v[i]:g}–{v[j]:g}")); i=j+1
    return ', '.join(o)
def wrongmintext():
    W=J('check_wrongmin'); N=dict(zip(WN,WH)); N.update({'x_t=1.01*4x_p':'x_t = 1.01·4x_p','x_s=.126':'x_σ = .126','c=1.01':'c = 1.01'}); o=[]; l=[]
    for k,n in N.items():
        if k=='no E3': continue
        v=[(r['xi'],r[k]/r['ref']) for r in W]; g=[x for x,q in v if q>2]; o.append(f"{n}: "+(f"ξ = {xirange(g)} (up to ×{max(q for _,q in v):.0f})" if g else 'nowhere')); b=[x for x,q in v if q<.8]
        if b: l.append(f"{n} at ξ = {xirange(b)} (down to ×{min(q for _,q in v):.1f})")
    return 'The residual grows by more than a factor 2 at the following fugacities. '+'; '.join(o)+'. '+('It *decreases* by more than 20 % in these cases: '+'; '.join(l)+'; there the residual is dominated by other omitted terms and the fit does not test the ingredient.' if l else 'It never decreases by more than 20 %.')
def crosstext():
    C=J('check_cross'); a=[r['AT'][0]-r['ref'][0] for r in C]; h=lambda k:xirange([r['xi'] for r in C if r['runs'][k][1]==r['runs'][k][1] and r['runs'][k][1]-r['ref'][0]>30])
    d=chiat(); neg=[(r['xi'],r['AT'][0]-r['ref'][0]) for r in C if r['AT'][0]-r['ref'][0]<-.05]; assert all(d[x,'ref']>=0 for x in XI) and all(abs(v-(r['AT'][0]-r['ref'][0]))<.06 for r in C for v in [d[r['xi'],'ref']] if r['xi'] not in [x for x,_ in neg])
    two=f" At ξ = {' and '.join(f'{x:g}' for x,_ in neg)} the table seems to show a decrease, because the free fit has two minima and the one with the higher evidence does not have the lower χ²; for the rises the lower χ² is used (Section 1)." if neg else ''
    return f"With zero deviations χ² rises by at most {max(d[x,'ref'] for x in XI):.1f}{chiattext().replace(' fugacities. The largest',' fugacities.'+two+' The largest')}. The central values of the low-parameter fits raise it by more than 30 at ξ = {h(1) or '–'} (“+”, ℓ ≥ 17), at ξ = {h(0) or '–'} (“+”, ℓ ≥ 16) and at ξ = {h(2) or '–'} (“computed only”, ℓ ≥ 17). So if the omitted terms have natural size, the AT values are preferred to these central values."
def chiat():
    r={}
    for x,n,a,ca,b,cb,*_ in J('check_chiat'): r[x,n]=b-a; assert ca and cb,(x,n)
    return r
def chiattext():
    d=chiat(); w=sorted(XI,key=lambda x:-d[x,'ref'])[:3]; de=[REC[x]['ref']['ev']-REC[x][n]['ev'] for x in w[:2] for n in ('s1','l0 x 1.25')]; h=lambda n:' and '.join(f'{d[x,n]:.0f}' for x in w[:2])
    return f" (four constraints), in all by {sum(d[x,'ref'] for x in XI):.0f} for the {4*len(XI)} constraints at {len(XI)} fugacities. The largest rises are {', '.join(f'{d[x,"ref"]:.1f} (ξ = {x:g})' for x in w)}. They depend on the assumed size of the ℓ^{{−n}} terms: at ξ = {w[0]:g} and {w[1]:g} the rise is {h('s1')} for s = 1, {h('l0 x 1.25')} for l₀ × 1.25, {h('sd1e-6')} for a data error of 10⁻⁶, {h('kG4')} for k_G = 4 and {h('s.1')} for s = .1 (`chiat7.py`; sums over all fugacities {', '.join(f'{sum(d[x,n] for x in XI):.0f}' for n in ('s1','l0 x 1.25','sd1e-6','kG4','s.1'))}). The evidence does not favour the wider ℓ^{{−n}} priors (ln E is lower by {min(de):.0f}–{max(de):.0f} at these two fugacities), because only few levels need them, above all x_plaq and x̃_plaq (Section 5.5)"
def flowshare():
    """how much does the assumed flow still change x_p between the largest size, l=31.1, and infinity? [percent]"""
    import at7
    o={}
    for x in XI:
        r=REC[x]['ref']; P=r['P']; v=at7.flow(r['kind'],[*P[:4],P[4]/400,P[5]/400,P[6]],[math.log(22*2**.5/20)])[0]; a=at7.th.xp_of(r['kind'],v[0]); o[x]=100*abs(r['xp'][0]/a-1) if not r.get('run') else None
    return o
def flowtext():
    o=flowshare(); lo=[x for x in XI if x<=.1]; hi=[x for x in XI if 3.<=x<=3.4]; mid=[x for x in XI if .1<x<3.]; return f"Between ℓ = 31 and ∞ the flow still changes x_p by {', '.join(f'{o[x]:.0f}' if o[x]>=9.5 else f'{o[x]:.1f}' for x in lo)} % at ξ = {', '.join(f'{x:g}' for x in lo)}, by at most {max(o[x] for x in mid):.1f} % for {mid[0]:g} ≤ ξ ≤ {mid[-1]:g} and by {', '.join(f'{o[x]:.1f}' for x in hi)} % at ξ = {', '.join(f'{x:g}' for x in hi)}"
def flowshort():
    o=flowshare(); return f"{max(o[x] for x in XI if x<=.1):.0f} % at ξ = {XI[0]:g}, {o[.1]:.0f} % at ξ = .1, at most {max(o[x] for x in XI if .1<x<=3.4):.1f} % for .15 ≤ ξ ≤ 3.4"
def gamw():
    """influence of the prior width of gamma at xi<=.2 (kside7.py)"""
    G=J('kside')['gam']; assert all(q['conv'] for q in G); r={(q['xi'],round(q['width'],1)):q for q in G if q['fix']=='free'}; d=max(abs(r[x,w][k][0]-r[x,.1][k][0]) for x,w in r for k in ('rt','rp')); g=max(abs(r[x,w]['gam'][0]-r[x,.1]['gam'][0])/r[x,.1]['gam'][1] for x,w in r); return f"with .3 or 1 instead of .1 x_t/4x_p and 4x_p·x_plaq change by at most {num2(d)}, γ by {g:.1f} posterior errors, `kside7.py`"
def scale():
    """size of the misfits with (A)-(D) imposed, all fugacities (kside7.py)"""
    P=[p for p in J('kside')['parts'] if p['fix']=='AT']; assert len(P)==len(XI) and all(p['conv'] for p in P); r=max(P,key=lambda p:abs(p['res'][0][0])); w=max(P,key=lambda p:abs(p['pull'][0][0])); return f"The terms in question are small: with the relations imposed each of the {sum(p['ndata'] for p in P)} numbers at the {len(P)} fugacities is still reproduced to {abs(r['res'][0][0])*3:.0f}·10⁻⁷ or better (largest misfit at ξ = {r['xi']:g}), and no omitted amplitude exceeds {abs(w['pull'][0][0]):.1f} prior widths (ξ = {w['xi']:g})."
def postlist():
    """deviations from (A)-(D) in the reference fits in units of the posterior error alone: [(number of errors, name, xi, deviation, error)], largest first"""
    return sorted(((v/e,n,x,v,e) for x in XI for n,v,e in (('x_σ',*REC[x]['ref']['d']['s']),('x_t/4x_p',REC[x]['ref']['rt'][0]-1,REC[x]['ref']['rt'][1]),('4x_p·x_plaq',REC[x]['ref']['rp'][0]-1,REC[x]['ref']['rp'][1]),('c',*REC[x]['ref']['d']['c']))),key=lambda t:-abs(t[0]))
def g6two():
    """fugacities where the fit with the former width ended in the minimum with the higher chi2 (two minima): the difference is not a rise"""
    H={(q['xi'],q['fix']):q for q in J('kside')['six']}; X=[x for x in sorted({x for x,_ in H}) if H[x,'AT']['chi']<H[x,'free']['chi']]; return f" (not counted: ξ = {' and '.join(f'{x:g}' for x in X)}, where the free fit has two minima)" if X else ''
def g6rise():
    """rise of chi2 with the former prior width 2 of the g^6 amplitude of x_t (KT side): [(xi, rise, rise of the reference)] where the two differ by more than .5"""
    H={(q['xi'],q['fix']):q for q in J('kside')['six']}; d=chiat(); return [(x,H[x,'AT']['chi']-H[x,'free']['chi'],d[x,'ref']) for x in sorted({x for x,_ in H}) if H[x,'AT']['chi']>=H[x,'free']['chi'] and abs(H[x,'AT']['chi']-H[x,'free']['chi']-d[x,'ref'])>.7]
def postdev():
    L=postlist(); a=L[0]; G=[g for g in g6rise() if abs(g[1]-g[2])>1]; n=sum(abs(q[0])>1 for q in L); assert abs(a[0])<2.2,a
    return (f"In units of the posterior error alone, without the allowance for the variations, {n} of the {len(L)} values deviate{'s' if n==1 else ''} by more than one error (for independent Gaussian errors {len(L)*.3173:.0f} would be expected); the largest deviation is {abs(a[0]):.1f} errors ({a[1]} at ξ = {a[2]:g}). "
     f"One prior width was changed in version 10: 10 instead of 2 for the g⁶ amplitude of x_t at ξ ≤ .6 (Section 4.5). "+(f"With the former width the rise is {' and '.join(f'{g[1]:.1f} instead of {g[2]:.1f} at ξ = {g[0]:g}' for g in G)}; the other fugacities change by less than 1." if G else "With the former width the rise changes by less than 1 at every fugacity"+g6two()+"."))
def narrowtext(nl):
    N=narrowall(); d=chiat(); an=lambda v:', '.join(v[:-1])+' and '+v[-1]; assert N['sum']<80 and max(N['val'])<9.49 and N['pref'] and N['z']<2.5
    return f"The narrowest choice, which the evidence prefers at every one of the {len(XI)} fugacities, gives larger numbers: the sum over all fugacities is {N['sum']:.0f} for the {4*len(XI)} constraints, the largest rises are {an([f'{v:.1f}' for v in N['val']])} at ξ = {an([f'{x:g}' for x in N['top']])} (at ξ ≤ .3: {' and '.join(f'{d[x,"s.1 kG1"]:.1f}' for x in nl)} at ξ = {' and '.join(f'{x:g}' for x in nl)}), and x_t/4x_p at ξ = .15 is {N['z']:.1f} posterior errors below 1. None of this is significant (the 5 % limit for four constraints is 9.5). "
def chiatshort():
    d=chiat(); w=sorted(XI,key=lambda x:-d[x,'ref'])[:2]; rest=max(d[x,'ref'] for x in XI if x not in w)
    from scipy.stats import chi2 as ch; lo=[x for x in XI if x<=.3]; sm=lambda n,X:sum(d[x,n] for x in X); EV={r['xi']:r['ev'] for r in J('check_evidence')}; F={o[0]:o[2] for o in J('check_chiat') if o[1]=='ref'}; two=[x for x in XI if REC[x]['ref']['chi']-F[x]>.3]
    def ev(a): k=[tuple(t[:3]) for t in EV[lo[0]]].index(a); return pm0(sum(EV[x][k][3]-EV[x][0][3] for x in lo))
    pm0=lambda v:f"{'+' if v>0 else '−'}{abs(v):.0f}"; dv=lambda x:num(max(abs(REC[x]['ref'][k][0]-1) for k in ('rt','rp'))); nar='s.1 kG1'; u=sorted(x for x in lo if d[x,nar]>18.5)
    nl=sorted(lo,key=lambda x:-d[x,nar])[:2]; assert sm('ref',XI)<4*len(XI) and sm('ref',lo)<4*len(lo) and max(ch.sf(d[x,'ref'],4)<.05 for x in XI)==False and ch.sf(sm(nar,lo),4*len(lo))>.05
    return (f"Imposing the four relations raises χ² by at most {d[w[0],'ref']:.1f} (ξ = {w[0]:g}) at one fugacity (four constraints), together by {sm('ref',XI):.0f} for {4*len(XI)} constraints ({sm('lmin14',XI):.0f} with ℓ ≥ 14, {sm('lmin17',XI):.0f} with ℓ ≥ 17); {sm('ref',lo):.0f} of it belong to the {4*len(lo)} constraints at ξ ≤ .3. So no fugacity shows a significant violation, and the assumed errors of the omitted terms are on average larger than needed. {postdev()}"
     +(f" (At ξ = {' and '.join(f'{x:g}' for x in two)} the free fit has two minima with nearly the same evidence. The table gives the one with the higher evidence; for the rise the lower χ² was used, {' and '.join(f'{F[x]:.1f}' for x in two)}.)" if two else '')+"\n\n"
     f"*Narrower and wider priors.* That no violation is significant does not depend on the assumed size of the terms that are not computed; the numbers do. At ξ ≤ .3 the sum for the {4*len(lo)} constraints is {sm('s1',lo):.0f} (s = 1), {sm('l0 x 1.25',lo):.0f} (l₀ × 1.25), {sm('kG4',lo):.0f} (k_G = 4) or {sm('orders g^7-g^10',lo):.0f} (free amplitudes for g⁷–g¹⁰) with wider priors and {sm('s.1',lo):.0f} (s = .1) or {sm(nar,lo):.0f} (s = .1, k_G = 1) with narrower ones. The evidence of the data prefers the narrow ones: relative to the reference ln E is {ev((1.,1.,2.))}, {ev((.3,1.25,2.))} and {ev((.3,1.,4.))} for the first three choices, {ev((.1,1.,2.))} and {ev((.1,1.,1.))} for the last two. {narrowtext(nl)}"
     f"With every one of these priors the evidence is higher with the relations than with free deviations, at every fugacity (by {min(o[7] for o in J('check_chiat')):.0f} or more in ln E; the size of this number depends on the prior range of the deviations, Section 6.2). {scale()}\n\n{errortext()}")
def maxdev():
    L=J('check_light'); M=J('check_minfree'); q3=(('x_σ','xs',.125),('x_t/4x_p','rt',1.),('4x_p·x_plaq','rp',1.),('c','c',1.)); q1=(('x_σ','s',.125),('x_t/4x_p','rt',1.),('4x_p·x_plaq','rp',1.),('c','c',1.)); o=[]
    E,F='the same for level and partner','free for every partner'
    V=[('1',E,[(x,n,*l[k],t) for x,l in zip(XI,L) if not l.get('atmin') for n,k,t in q1]),('2',E,[(x,n,*lowval(m,k),t) for x,m in zip(XI,M) for n,k,t in q3]),('3',E,[(x,n,*tot(x,k),t) for x in XI for n,k,t in q3]),
       ('1',F,[(x,n,*l['own'][k],t) for x,l in zip(XI,L) if not l['own'].get('atmin') for n,k,t in q1]),('2',F,[(x,n,*lowval(m,k,'7 '),t) for x,m in zip(XI,M) for n,k,t in q3]),('3',F,[(x,n,*tot7(x,k),t) for x in XI for n,k,t in P7Q if have7(x,k)])]
    for n,y,v in V: d=[((a-t)/e,x,q) for x,q,a,e,t in v if a==a]; w=max(d,key=lambda t:abs(t[0])); o.append((n,y,len(d),sum(abs(t[0])>1 for t in d),sum(abs(t[0])>2 for t in d),f"{w[0]:+.1f} ({w[2]}, ξ = {w[1]:g})"))
    return tab(('level','dimension or deviation','values','more than one error','more than two','largest'),o)
def maxdev3():
    """largest deviation from (A)-(D) at level 3 in quoted errors: of all relations, and of (B)"""
    v=[(abs(tot(x,k)[0]-t)/tot(x,k)[1],n,x) for x in XI for n,k,t in (('x_σ','xs',.125),('x_t/4x_p','rt',1.),('4x_p·x_plaq','rp',1.),('c','c',1.))]; return max(v),max(q for q in v if q[1]=='x_t/4x_p')
def seven2text(lo=1.8):
    """level 2 without the assumption about the partners, towards the Potts end"""
    M={m['xi']:m for m in J('check_minfree')}; X=[x for x in XI if x>=lo and lowval(M[x],'rt','7 ')[0]==lowval(M[x],'rt','7 ')[0]]; v=[lowval(M[x],'rt','7 ') for x in X]; r=[lowval(M[x],'rm','7 ') for x in X]; d=[(a-1)/e for a,e in v]; dr=[abs(a-1)/e for a,e in r]; w=max(d,key=abs)
    if max(map(abs,d))<1.5: return ''
    sg='above' if min(d)>0 else 'below' if max(d)<0 else ''; assert sg,d; f=lambda q:', '.join(pm(*a) for a in q)
    return (f"\n\n*Level 2 without the assumption.* Here x_t/4x_p is {sg} 1 at all ξ ≥ {lo:g}: {f(v)} at ξ = {', '.join(f'{x:g}' for x in X)}, that is by {min(map(abs,d)):.1f} to {max(map(abs,d)):.1f} quoted errors. The ratio of the pair means does not show this ({f(r)}; at most {max(dr):.1f} errors), so it is a shift between the two members of a pair, not of the pair. "
     f"We read it as the effect of the orders that are neglected at this level: they act on the splitting of the pairs, and without the assumption nothing else fixes it. At level 3, where these orders have free amplitudes, the values are {f([tot7(x,'rt') for x in X])}. The reading is not proved by the data.")
def dominant():
    N={'no gam^4g':'E5 not used','no gam^2g^2':'R_j not used','linear gam^2g':'linear γ²g term','HS=1.5':'h = 1.5','HS=3.5':'h = 3.5','high=3':'highest orders in γ ×3','no gam^4':'computed E4 set to zero','lmin14':'ℓ ≥ 14','lmin17':'ℓ ≥ 17','sd1e-6':'data error 10⁻⁶','sd1e-7':'data error 10⁻⁷','kG1':'k_G = 1','kG4':'k_G = 4','s1':'s = 1','s.1':'s = .1','l0 x .8':'l₀ × .8','l0 x 1.25':'l₀ × 1.25','no l^-8':'no terms ℓ⁻⁸, ℓ⁻¹⁰','no sigma':'γ-coefficients of σ not used','HS=1.5 ':'h = 1.5','without plaq':'x_plaq not fitted','without c':'c not used','partners: independent amplitudes':'unrelated amplitudes of the partner levels','dual x 3':'Ṽ term ×3','no g^3,g^4':'computed F, H set to zero'}; o=[]
    for q,n in (('rt','x_t/4x_p'),('xs','x_σ'),('c','c')):
        g={}
        for x in XI:
            if x>=2.6: g.setdefault(N.get(BUD[x][0][q][3],BUD[x][0][q][3]),[]).append(str(x))
        o.append(f"{n}: "+', '.join(f"“{k}” (ξ = {', '.join(v)})" for k,v in g.items()))
    sh=lambda q:[x for x in XI if BUD[x][0][q][2]>BUD[x][0][q][1]]; a,b,c=sh('rt'),sh('xs'),sh('c'); at=lambda v:f'at ξ = {xirange(v)}' if v else 'nowhere'; hi=[x for x in XI if x>=2.6]; m=max(BUD[x][0][q][2]/BUD[x][0][q][1] for x in hi for q in ('rt','xs','c'))
    return f"The largest shift exceeds the posterior error for x_t/4x_p {at(a)}, for x_σ {at(b)}, for c {at(c)}; elsewhere the posterior error is the larger part. Towards the Potts end (ξ ≥ 2.6) the largest shifts are at most {m:.1f} posterior errors and come from the following variations. "+'; '.join(o)+'.'
def pulls(lim=2.5):
    NM={'N,L<=20':'N, L ≤ 20'}; o=[]; tot_=nc=0
    for n in SUB:
        for x in XI:
            r=REC[x].get(n); tot_+=1
            if not r or not r['conv']: nc+=1
            if not r: continue
            for q,nm in (('xs','x_σ'),('rt','x_t/4x_p'),('c','c')):
                (v,e),(v0,e0)=Q[q](r),Q[q](REC[x]['ref']); u=(v-v0)/max(math.sqrt(abs(e*e-e0*e0)),.3*e)
                if abs(u)>lim: o.append((abs(u),f"{NM.get(n,n)}, ξ = {x}: {nm} = {pm(v,e)}, pull {u:+.1f}{'' if r['conv'] else ' (not converged)'}"))
    return (f"All of these {tot_} fits converged." if not nc else f"Of these {tot_} fits {nc} did not converge.")+f" Pulls above {lim} (of {3*tot_}): "+('; '.join(t for _,t in sorted(o,reverse=True)) or 'none')+'.'
def minima():
    M=J('check_minima'); n=ok=same=0; oth=[]; near=[]
    for r in M:
        for a in r['runs']:
            n+=1
            if a[2] is None or not a[4]: continue
            ok+=1; t=(r['xi'],a[3]-r['ref'][1],a[2],a[5],a[7],a[8],a[2]-r['ref'][0])
            if abs(t[1])<3 and abs(a[5]-r['ref'][2])<.05: same+=1
            elif t[1]>-30: near.append(t)
            else: oth.append(t)
    s=f"*Other minima.* The reference fit was started from 8 further points per fugacity (γ(20) = ±.2, ±.6, ±1.2; g(20) = .01, .1). Of {n} runs {ok} converged, {same} of them to the reference minimum. "
    for x in sorted({t[0] for t in near}):
        t=max((t for t in near if t[0]==x),key=lambda t:t[1]); r=REC[x]['ref']; k=len([1 for u in near if u[0]==x])
        s+=f"At ξ = {x} "+("one run ends in another minimum whose ln E is less than 30 below that of the reference; it" if k==1 else f"{dict(enumerate('no one two three four five six seven eight'.split())).get(k,k)} runs end in other minima whose ln E is less than 30 below that of the reference; the best")+f" has γ(20) = {t[3]:+.2f} (reference {r['P'][2]:+.2f}), χ² = {t[2]:.0f} (reference {r['chi']:.0f}), ln E {t[1]:+.1f}, x_t/4x_p = {pm(t[4],t[5],4)}. "
    for r in M:      # a second minimum so close to the reference that it was counted as the same
        v=[a for a in r['runs'] if a[2] is not None and a[4] and abs(a[3]-r['ref'][1])<3 and abs(a[5]-r['ref'][2])<.05 and abs(a[5]-r['ref'][2])>.005]
        if v: a=max(v,key=lambda a:a[3]); s+=f"(At ξ = {r['xi']:g} {'two' if len(v)==2 else len(v)} of the runs that are counted as ending in the reference minimum end in a second one close to it, with γ(20) = {a[5]:+.3f} instead of {r['ref'][2]:+.3f}, χ² = {a[2]:.1f} instead of {r['ref'][0]:.1f} and ln E {a[3]-r['ref'][1]:+.1f}, see Section 1.) "
    lo=[x for x in XI if x<=.1]; g=[REC[x]['ref']['P'][2] for x in lo]
    if any(t[0]<=.1 for t in near): assert max(g)<0; mono=all(a<=b for a,b in zip(g,g[1:])); s+=f"The reference fits at ξ = {', '.join(f'{x:g}' for x in lo)} have γ(20) = {', '.join(f'{v:.3f}' for v in g)}{', a smooth function of ξ, so that evidence and continuity select the same minimum' if mono else ''}. "
    if oth: b=max(oth,key=lambda t:t[1]); s+=f"The other {len(oth)} runs end in minima with |γ(20)| between {min(abs(t[3]) for t in oth):.2f} and {max(abs(t[3]) for t in oth):.2f}, where large omitted terms cancel each other; their ln E is lower by at least {-b[1]:.0f} (ξ = {b[0]}), although their χ² can be lower (by up to {max(-t[6] for t in oth):.0f}). They are rejected by the assumption that the omitted terms have natural size, not by χ²."
    return s
def bignums():
    r=[REC[x]['ref'] for x in XI]; return dict(NPMIN=min(npars(q) for q in r),NPMAX=max(npars(q) for q in r),NDMIN=min(q['n'] for q in r),NDMAX=max(q['n'] for q in r),**{f'{a}{b}':f_(m[k]['npar'] for m in J(c) if m.get(k)) for a,c,k in (('NL','check_minfree','16+'),('NC','check_minimal','14')) for b,f_ in (('MIN',min),('MAX',max))})
def texts():
    L=J('check_light'); M=J('check_minfree'); d=dict(**p12texts(),CUTA=cuta(),GAMW=gamw(),FLOWTEXT=flowtext(),**litnum(),KTPOST=ktpost([x for x in XI if x<.02]),G16=f'{gmin16(XI[0]):.2f}',BEYOND=beyond(),R1TEXT=r1text(),**nextnum(),R4TABLE=r4table(),K5SYM=k5sym(),K4NUM=k4num(),SYMTEXT=symtext(),SIXTEXT=sixtext(),XXZ=xxz(),XXZTEXT=xxztext(),XXZPOLE=xxzpole(),XXZPOLETEXT=xxzpoletext(),MAIN=main(),TIERS=tiers(),RAWRANGE=rawrange(),SLOPES=slopes(),WRONG=wrong(),MINIMAL=minshort(),WRONGMIN=wrongmin(),MAXDEV=maxdev(),DOMINANT=dominant(),PULLS=pulls(),MINIMA=minima(),E3TEXT=e3text(),CROSS=cross(),CROSSTEXT=crosstext(),WRONGMINTEXT=wrongmintext(),NATURAL=nattext(),S2TEXT=s2text(),EVTEXT=evtext(),**ranges(),**kside(),INJECT=inject(),ALET=alet(),COMPARE=compare(),EXCLUDED=excluded(),**kt(),KTPREDTEXT=ktpredtext(),KT0TEXT=kt0text(),KT0FIT=kt0fittext(),KT0SHORT=kt0short(),KTEND=ktend(),TWOTEXT=twotext(),TWO0TEXT=two0text(),EFSCAN=efscan(),TWOTAB=twotab(),L0TEXT=l0text(),**compnum(),TIERS7=tiers7(),CONSTTEXT=consttext(),PARTNERERR=partnererr(),PARTNERTEXT=partnertext(),ENDPOINT=endshort(),COUPLINGS=couplings(),SUBSETS=subsets(),BUDGET=budgets(),**bignums(),NXI=len(XI),NVAR=nvar(),BLIND=blind(),CHIAT=chiatshort(),INJECTTEXT=injecttext(),SLOPETEXT=slopetext(),WRONGTEXT=wrongtext(),COUPLINGTEXT=couplingtext2(),GHOSTTEXT=ghosttext(),LMINTEXT=lmintext(),POTTSEND=pottsend(),POTTSTEXT=pottstext(),ENDTEXT=endtext(),LEVEL2TEXT=level2text(),LEVEL1TEXT=level1text(),LIGHTITER=lightiter(),LIGHTLOW=lightlow(),LEVEL2LIST=level2list(),CONTROL=control(),CONTROLTEXT=controltext(),MARGIN=margin(),MARGINTEXT=margintext(),CONTROLCHI=controlchi(),CONTROLMINIMA=controlminima(),CONTROL14=control14(),CONTROL2=control2(),CONTROL2SHORT=control2(True),CONTROLEND=controlend(),CONTROLCUT=controlcut(),L1XT=l1xt(),SINGLE=single(),SINGLETEXT=singletext(),BLIND24TEXT=blind24text(),NODD=nodd(),PAIRS=pairs(),PAIRTEXT=pairtext(),NOFIT=nofit(),NOFITTEXT=nofittext(),NOFITSHORT=nofitshort(),DUALTEXT=dualtext(),SEVEN=seven(),SEVENTEXT=seventext(),PARTNERSHORT=partnershort(),BLIND21TEXT=blind21text(),HIST21=hist21(),TWIST=twist(),TWISTTEXT=twisttext(),TWN=len(twdata()),TWMAX=max(n for o in twdata().values() for n in o),**endtexts(),**(json.load(open(os.path.join(HERE,'texts.json'))) if os.path.exists(os.path.join(HERE,'texts.json')) else {})); return d
# ---------------------------------------------------------------- texts of the version of 31 Dec, evening
def ghosttab():
    G=J('check_ghost'); f=lambda r,g,k:next((f"{v/e:+.1f} [{v*1e7:+.0f}"+(f"; {b*1e7:+.0f}]" if b==b else ']') for h,n,q,v,e,b in r['rows'] if h==g and q==k and n in (21,22)),'–')
    return tab(('ξ','χ²/data (N, L ≤ 20)')+tuple(f"{'N' if g=='diag' else 'L'}=22: {n}" for g in ('diag','row') for k,n in (('s','x_σ'),('p','x_p'),('t','x_t'),('pl','x_plaq'),('c','c'))+((('sp','splitting'),) if g=='row' else ()))+tuple(f'N=21: {n}' for n in ('x̃_p','x̃_t','x̃_plaq')),[(r['xi'],f"{r['chi'][0]:.1f}/{r['chi'][1]}{'' if r['conv'] else '*'}",*[f(r,g,k) for g in ('diag','row') for k in ('s','p','t','pl','c')+(('sp',) if g=='row' else ())],*[f(r,'odd',k) for k in ('pb','tb','plb')]) for r in G])
def ghosttext():
    G=J('check_ghost'); a=[(v/e,r['xi'],g,n,k,v,b) for r in G for g,n,k,v,e,b in r['rows']]; w=max(a,key=lambda t:abs(t[0])); rm=lambda v:math.sqrt(sum(x*x for x in v)/len(v)); N=KN; po=[t for t in a if t[6]==t[6]]
    return f"The reference fits (ℓ ≥ 16) were repeated without the largest sizes and used to predict them: N = 22, L = 22, 24 and the partner levels with N = 21 from N, L ≤ 20 (`checks7.py ghost`, T17). The {len(a)} differences, divided by the predicted error, have a root mean square of {rm([t[0] for t in a]):.2f}; {sum(abs(t[0])>1 for t in a)} exceed 1 and {sum(abs(t[0])>2 for t in a)} exceed 2; the largest is {w[0]:+.1f} ({N[w[4]]}, {'L' if w[2]=='row' else 'N'} = {w[3]}, ξ = {w[1]}). This tests the size dependence of the theory and the prior widths, not the relations (A)–(D), and it is not a strong test: a polynomial in 1/size through the last six sizes, without any theory, has a median error of {num(sorted(abs(t[6]) for t in po)[len(po)//2])} for the levels with even N, the fits {num(sorted(abs(t[5]) for t in po)[len(po)//2])}. The predicted errors are larger than the differences because the prior widths allow more than what is needed. "
def runs():
    """end point file: (name, xi*, e-folds to the runaway at xi=3.4 and 3.5)"""
    t=open(os.path.join(DATA,'record7/endpoint.txt')).read().strip().split('\n'); return [(l[:14].strip(),float(re.search(r'xi\*=([\d.]+)',l)[1]),*re.search(r'runaway at 3.4: (\w+), at 3.5: (\w+)',l).groups()) for l in t]
def pottsend():
    X=[x for x in XI if x>=2.2]; r=[tot(x,'rt') for x in X]; e=endtexts(); R=runs()[0]; assert R[1]<3.5 and R[2]=='None'
    q=[r for r in J('check_minfree') if 2.2<=r['xi']<3.5]; K0=('14','16','17','14+','16+','17+'); run=lambda p:[(r['xi'],k) for r in q for k in K0 if r.get(p+k) and r[p+k]['conv'] and r[p+k].get('run')]; a4,a7=run(''),run('7 '); wh=lambda a:f"{len(a)} at ξ = {', '.join(f'{x:g}' for x in sorted({x for x,_ in a}))}"
    low=f"(At level 2 {'no fit with the four free deviations runs away at ξ ≤ 3.4' if not a4 else 'of the six versions with the four free deviations '+wh(a4)+' run away'}; of the six versions with seven free deviations {'none does' if not a7 else wh(a7)+' do'}{', so that without the assumption about the partners level 2 does not decide whether this point is critical' if a7 else ''}.)"
    return f"Towards the end point the errors grow: x_t/4x_p = {', '.join(pm(*a) for a in r)} at ξ = {', '.join(f'{x:g}' for x in X)}. With (A)–(D) imposed the end point is at ξ* = {e['XISTAR']}, T* = {e['TSTAR']} (Section 7.2). Then ξ = 3.4 is the last of the {len(XI)} fugacities on the critical line, and ξ = 3.5 lies slightly beyond the end point: the marginal coupling runs away, but only after about {R[3]} e-folds of length, so that for ℓ ≤ 31 the system cannot be distinguished from a critical one. {low}\n- **Beyond the end point.** {controlshort()} {control2(True)}"
def pottstext():
    X=[x for x in XI if x>=3.]; V=[REC[x].get('no gam^4g') for x in X]; A=[REC[x]['AT imposed'] for x in X]; f=lambda v:', '.join(v); E=[r for r in J('check_e5scan') if r['runs']]; de=max(abs(r['runs'][0][4]-r['runs'][1][4]) for r in E); C=[l.split() for l in open(os.path.join(DATA,'tests/e5coarse.txt')) if l.startswith('xi=')]; dx=[float(c[c.index('difference')+1].strip(';')) for c in C]; dc=[float(c[c.index('chi2')+1])-float(c[c.index('of')+1].strip(';')) for c in C]
    return f"With the partner levels the free fits converge at all fugacities up to 3.5. The γ⁴g term of x_t, which was important in the versions without odd N, now has little influence: if the computed coefficient E5 is replaced by a free amplitude of natural size (“no gam^4g” in T7), x_t/4x_p at ξ = {f(f'{x:g}' for x in X)} is {f(pm(*v['rt'],4) for v in V)} (posterior errors), against {f(pm(*REC[x]['ref']['rt'],4) for x in X)} with E5. The value of a coarser quadrature, which is wrong by 1.1 in both geometries (`history.md`, item 14 (d)), raises χ² by {min(dc):.0f}–{max(dc):.0f} for ξ ≥ 2.2 and changes x_t/4x_p by at most {max(map(abs,dx)):.4f}; smaller changes are not resolved: when E5 − E3²/√2 is multiplied by 0 or 1 with the same prior width for the remainder, ln E of the free fits differs by at most {de:.1f} (T10c). Imposing (A)–(D) raises χ² by {f(f'{a["chi"]-REC[x]["ref"]["chi"]:.1f}' for x,a in zip(X,A))} (four constraints)."
def e5tab():
    rows=[]
    for r in J('check_e5scan'):
        for a in r['runs']: rows.append((r['xi'],f'{a[0]:g}',pm(a[1],a[2],4),f'{a[3]:.1f}',f"{a[4]:.1f}{'' if a[5] else '*'}",f'{a[6]:.1f}',f"{a[7]:.1f}{'' if a[8] else '*'}"))
    return tab(('ξ','factor','x_t/4x_p','χ², deviations free','ln E','χ², (A)–(D) imposed','ln E'),rows)
def level2text():
    M={m['xi']:m for m in J('check_minfree')}; K=[x for x in XI if x<=.15 and M[x].get('16') and M[x].get('16+')]; P=[x for x in XI if x>=1.8 and M[x].get('16+') and M[x]['16+']['conv']]; cm=max(P,key=lambda x:M[x]['16+']['c'][0]); bad=[x for x in XI if lowval(M[x],'rt')[0]!=lowval(M[x],'rt')[0]]
    dv=lambda k,q,x:M[x][k][q][0]-1; lst=lambda k,q:', '.join(f"{1e4*dv(k,q,x):+.1f}({1e4*M[x][k][q][1]:.1f})" for x in K); big=max(abs(dv('16',q,x))/M[x]['16'][q][1] for q in ('c','rp') for x in K)
    return (f"Two features need a comment. (i) *Close-packed side.* At ξ = {', '.join(f'{x:g}' for x in K)} the version “computed only” (ℓ ≥ 16) gives c − 1 = {lst('16','c')} and 4x_p·x_plaq − 1 = {lst('16','rp')}, in units of 10⁻⁴ with the scatter error in parentheses, i.e. up to {big:.0f} scatter errors from zero; the version “+” gives {lst('16+','c')} and {lst('16+','rp')}. The orders of g that are omitted are not small there (g(20) = {REC[K[0]]['ref']['P'][1]:.2f} at ξ = {K[0]:g}), and the scatter does not show their effect; the quoted error does, because it contains the differences between the versions. x_t/4x_p − 1 is {lst('16','rt')} and {lst('16+','rt')}. "
     f"(ii) *Potts side.* c is above 1 by many scatter errors for ξ ≥ 1.8 (up to {M[cm]['16+']['c'][0]:.4f}({1e4*M[cm]['16+']['c'][1]:.0f}) at ξ = {cm:g}, ℓ ≥ 16), and falls with ℓ at ξ = 1.8, 2.2, 2.6 ("+'; '.join(', '.join(f"{M[x][k]['c'][0]:.4f}" for k in ('14+','16+','17+')) for x in (1.8,2.2,2.6))+f" for ℓ ≥ 14, 16, 17), while “computed only” (ℓ ≥ 16) gives {', '.join(f"{M[x]['16']['c'][0]:.4f}" for x in (1.8,2.2,2.6) if M[x].get('16'))}. Here too the scatter error alone would be misleading. The error of x_σ at this level grows from {lowval(M[1.8],'xs')[1]:.4f} (ξ = 1.8) to {max(lowval(M[x],'xs')[1] for x in P):.4f}, because the γ⁶ and γ⁴g amplitudes of σ are free."+(f" At ξ = {xirange(bad)} the central version did not converge and there is no level-2 result." if bad else ''))
def endtext():
    v=runs(); r=v[0][1]; w=sorted(v[1:],key=lambda a:-abs(a[1]-r)); f=[int(a[3]) for a in v if a[3]!='None']; return f"The largest changes come from “{w[0][0]}” ({w[0][1]-r:+.3f}) and “{w[1][0]}” ({w[1][1]-r:+.3f}); the statistical and prior errors are of the same size or smaller. This is not the error that is quoted: ξ* = {pm(r,max(abs(w[0][1]-r),ENDMIN))}, where {ENDMIN:.3f} is a minimum error *set by hand*, because the omitted orders of the flow equations are not varied (except through h). At ξ = 3.4 the trajectory ends on the critical line in {'all' if all(a[2]=='None' for a in v) else 'NOT all'} variations. At ξ = 3.5 it runs away{'' if len(f)==len(v) else ' in '+str(len(f))+' of '+str(len(v))+' variations'}, after {min(f)}–{max(f)} e-folds of length. All of this is a statement about the location of the end point if the line is an Ashkin–Teller line, not a test of that assumption."
def lmintext():
    G={r['xi']:r for r in J('check_ghost')}; X=[x for x in XI if x>=1.8]; f=lambda rows,m:next((v/e for g,n,k,v,e,*_ in rows if g=='row' and n==m and k=='c'),float('nan')); Y=[x for x in XI if x>=2.6]; l14=[REC[x]['lmin14'] for x in Y]; d=[abs(REC[x]['lmin14']['rt'][0]-REC[x]['ref']['rt'][0])/REC[x]['ref']['rt'][1] for x in XI if REC[x].get('lmin14')]
    return (f"The choice was made in an earlier version, in which l₀ = 4 at all fugacities: there the fits with ℓ ≥ 14 (which contain the two further sizes N = 10, ℓ = 14.1, and L = 14) had χ² up to 73 near the Potts end, failed to predict c at L = 22 and drifted away from (B) (`history.md`, item 13). With the present widths both choices work: for ℓ ≥ 14 χ² is {', '.join(f'{r["chi"]:.0f}' for r in l14)} for {l14[0]['n']}{'' if len({r['n'] for r in l14})==1 else '–'+str(max(r['n'] for r in l14))} data at ξ = {', '.join(f'{x:g}' for x in Y)}, and x_t/4x_p differs from the values for ℓ ≥ 16 by at most {max(d):.1f} posterior errors at all fugacities. If all sizes above 20 are left out (Section 5.5), c at L = 24 is predicted with (data − prediction)/error = {', '.join(f'{f(G[x]["l14"]["rows"],24):+.1f}' for x in X)} (ℓ ≥ 14) and {', '.join(f'{f(G[x]["rows"],24):+.1f}' for x in X)} (ℓ ≥ 16) at ξ = {', '.join(f'{x:g}' for x in X)}. ℓ ≥ 16 was kept for the reference; ℓ ≥ 14 and ℓ ≥ 17 are variations in the error budget.")
at=lambda v:f'at ξ = {xirange(v)}' if v else 'nowhere'
def blind(lim=9.,head=True):
    """table for Section 1 and README: where is a decaying violation invisible (neither chi2 nor the returned deviation), and where does only the returned value show it"""
    I=injdat(); a=lambda k,w:(lambda X:xirange(X) if X else 'nowhere')([x for x in XI if injclass(I[k][x],lim)==w]); m=max(t[2] for x in XI if injclass(I['pb'][x],lim)!='seen' for t in I['pb'][x])
    R=(('x_t ± .01, partner x̃_t ± .01','t+tb',None),('x_t ± .01, partner unchanged','t','t7'),('x_t ± .01, partner x̃_t ∓ .01 (mean of the pair unchanged)','tm','tm7'),('x_plaq ± .01, partner ± .01','pl+plb',None),('x_plaq ± .01, partner unchanged','pl',None),('x_σ ± .001','s',None),('c ± .01','c',None),('partner x̃_p·(1 ± .003), x_p unchanged','pb',None))
    def gaps(k): return [x for x in XI if len(I[k][x])<2]
    miss='; '.join(f"{n} at ξ = {xirange(gaps(k))}" for n,k in (('opposite signs in x_t and x̃_t','tm'),('x_plaq alone','pl')) if gaps(k)); assert not any(gaps(k) for _,k,_ in R if k not in ('tm','pl')) and not any(gaps(k) for _,_,k in R if k)
    return ("Some small violations that decay slowly with the size would not be seen. Each violation of the table, multiplied by (ℓ/20)^−0.3, was added to the data and the fits were repeated (Section 6.3). “Unnoticed” means: for at least one of the two signs χ² rises by less than "+f"{lim:.0f} and the fit returns a deviation below three quoted errors.\n\n"+
     tab(('violation at ℓ = 20','unnoticed at ξ =','unnoticed by the fits with seven free deviations at ξ =','not seen in χ², but the fit returns a deviation above three quoted errors, at ξ ='),[(n,a(k,'blind'),a(k7,'blind') if k7 else '–',a(k,'shift')) for n,k,k7 in R])+
     f"\n\nIn the real data no deviation exceeds three quoted errors, which speaks against the cases of the last column; but they show that the quoted errors do not cover slowly decaying terms that are not part of the theory. In the last line the result that is compared is x_t/4x_p; where χ² does not show the violation it is shifted by up to {m:.1f} quoted errors. For at least one sign the fit gave no finite result in these cases, which are not listed as unnoticed: {miss}.")
def consttext(lim=9.):
    """Section 6.2: violations that do not depend on the size"""
    I=injdat('0.0'); fr=[t[4] for k in ('s','c','t+tb','pl+plb','t7') for x in XI for t in I[k][x] if t[3]]; sn=lambda k:[x for x in XI if injclass(I[k][x],lim)=='seen']; no=lambda k:[x for x in XI if x not in sn(k)]; q=no('t'); fq=[t[4] for x in q for t in I['t'][x]]; p=no('pb'); hi=[x for x in XI if x>=2.2]; sh=lambda x:max(abs(t[4]) for t in I['pb'][x])*.003; e7={x:tot7(x,'rt') for x in XI}
    return (f"A violation that is the same at all sizes, and the same for a level and its partner, is one of the fit parameters; so is a constant shift of x_σ or c. It is returned completely (fractions {min(fr):.2f}–{max(fr):.2f} for x_σ ± .001, c ± .01, x_t ± .01, x_plaq ± .01; T11). This only shows that the prior on δ is not restrictive. "
     f"*If only the level with even N violates the relation*, the reference fit has no parameter for it. For x_t ± .01 χ² rises by more than {lim:.0f} at ξ = {xirange(sn('t'))}. {'At ξ = '+xirange(q)+f' it does not (for at least one sign), and only a part of the violation appears in the result (fractions {min(fq):.2f}–{max(fq):.2f}; the rest is absorbed by the marginal coupling g). ' if q else ''}The fits with seven free deviations return it completely, with the larger errors of Section 5.6. "
     f"*If x̃_p = x_p does not hold*, x_t/4x_p of the reference is shifted: x̃_p = 1.003·x_p (the same at all sizes) changes it by {', '.join(f'{next(t[4] for t in I["pb"][x] if t[0]==1)*.003:+.4f}' for x in hi)} at ξ = {', '.join(f'{x:g}' for x in hi)}, i.e. by {', '.join(f'{next(t[2] for t in I["pb"][x] if t[0]==1):.1f}' for x in hi)} quoted errors, while χ² rises by {', '.join(f'{next(t[1] for t in I["pb"][x] if t[0]==1):.1f}' for x in hi)} only. {'It would be noticed in χ² (rise above '+f'{lim:.0f}'+') at ξ = '+xirange(sn('pb'))+'. ' if sn('pb') else ''}The fits with seven free deviations measure x̃_p/x_p and find no difference (Section 5.6), with errors of {', '.join(f'{100*tot7(x,"rpb")[1]:.2f}' for x in hi)} % at these fugacities.")
def injecttext(lim=9.):
    I=injdat(); t="Such a violation vanishes for ℓ → ∞, so an unchanged result would be the correct extrapolation. A large rise of χ² means that the violation would be noticed; a large shift with a small rise of χ² means that it would be mistaken for a constant one; small numbers for both (bold) mean that it would not be noticed at all. "
    for k in ('s','t+tb','t','t7','tm','tm7','c','pb','pl+plb','pl'):
        C={w:[x for x in XI if injclass(I[k][x],lim)==w] for w in ('seen','shift','blind')}; t+=f"*{INJN[k][1]}:* noticed in χ² {at(C['seen'])}"+(f"; mistaken for a constant deviation {at(C['shift'])}" if C['shift'] else '')+(f"; not noticed {at(C['blind'])}. " if C['blind'] else '; missed nowhere. ')
    return t+"**Where χ² does not rise, this analysis cannot distinguish a slowly decaying term of that size from a constant violation or from omitted corrections**; the quoted errors assume that no such term exists outside the theory."
def slopetext():
    S=J('check_slopes'); w=lambda r:16*tot(r['xi'],'xp')[0]-2 if r['xi']>.6 else 1/tot(r['xi'],'xp')[0]-2; g=[r for r in S if r['chi']/r['n']<1 and r['xi']>=.15 and w(r)>.1]; e=[r for r in S if r['xi']>1 and r not in g]; b=[r['xi'] for r in S if r not in g and r not in e]; dv=lambda r:(r['xe'][0]-r['xt'])/r['xe'][1]; d=max(abs(dv(r)) for r in g); q=max(abs(r['ra'][0]-r['ra_th'])/r['ra'][1] for r in g)
    return f"First-order perturbation theory predicts the slope ratio 2^{{8x_p−1}}. At ξ = {xirange([r['xi'] for r in g])} the exponent agrees with the energy level within {d:.1f} errors (errors {min(r['xe'][1] for r in g):.3f}–{max(r['xe'][1] for r in g):.3f}) and the slope ratio with the prediction within {q:.1f} errors; this is an independent determination of the thermal exponent. At ξ = {xirange(b)} the fit function, which contains only powers, is not adequate (logarithms of the KT point) and χ² is bad."+(f" At ξ = {xirange([r['xi'] for r in e])} the exponent from the slopes is {', '.join(pm(*r['xe']) for r in e)}, i.e. {', '.join(f'{dv(r):+.1f}' for r in e)} errors away from the level (the level value itself is uncertain at 3.5). There the exponent 16x_p − 2 of the marginal operator is below .1; its effect is nearly logarithmic and is not contained in the fit function." if e else '')
def wrongtext():
    W=J('check_wrong'); o=[]
    for k,n in zip(WN,WH):
        a=[r['xi'] for r in W if r[k][2] and r[k][0]>2*r['ref'][0] and r[k][0]>r['ref'][0]+9]; c=[r['xi'] for r in W if not r[k][2]]; o.append(f"{n}: "+(f"ξ = {xirange(a)}" if a else 'nowhere')+(f" (not converged at ξ = {xirange(c)})" if c else ''))
    q=[]
    for r in W:
        for k,n in zip(WN,WH):
            if r[k][2] and not (r[k][0]>2*r['ref'][0] and r[k][0]>r['ref'][0]+9): q.append((abs(r[k][1])/tot(r['xi'],'rt')[1],r['xi'],n,r[k][1],r[k][0],r['ref'][0]))
    f=lambda lo,hi:max(t for t in q if lo<=t[1]<=hi); u,v=f(0,1.8),f(2.,9.); big=sorted({t[1] for t in q if t[0]>1})
    return f"A wrong ingredient is rejected (χ² at least doubled and higher by more than 9) at the following fugacities. {'; '.join(o)}. Where it is not rejected, the free amplitudes of the reference fit can replace the ingredient. The largest change of x_t/4x_p by a wrong ingredient that is not rejected is {u[3]:+.4f} for ξ ≤ 1.8 (“{u[2]}”, ξ = {u[1]:g}, χ² {u[4]:.1f} against {u[5]:.1f}; {u[0]:.1f} quoted errors) and {v[3]:+.4f} for ξ ≥ 2.2 (“{v[2]}”, ξ = {v[1]:g}, χ² {v[4]:.1f} against {v[5]:.1f}; {v[0]:.1f} quoted errors). {'Changes of more than one quoted error occur at ξ = '+xirange(big)+': there the result depends on the computed terms.' if big else 'No such change exceeds one quoted error.'}"+wronglower(W)
def wronglower(W):
    """converged wrong theories with a chi2 lower than the reference by more than 3"""
    L=[(r['xi'],n,k,r[k][0],r['ref'][0],1+r[k][1]) for r in W for k,n in zip(WN,WH) if r[k][2] and r[k][0]<r['ref'][0]-3]; o=''
    for x,n,k,c,c0,rt in L:
        nb=[(r['xi'],r[k][0],r['ref'][0]) for r in W if r['xi']!=x and r[k][2]]; nb=sorted(nb,key=lambda t:abs(math.log(t[0]/x)))[:2]
        o+=f" At ξ = {x:g} the wrong theory “{n}” has even the lower χ² ({c:.1f} against {c0:.1f}; it gives x_t/4x_p = {rt:.3f}): the data at this fugacity do not confirm these terms, and the value of level 3 relies on them there. {'At the neighbouring fugacities they are needed' if min(v-w for _,v,w in nb)>9 else 'At the neighbouring fugacities the data do not test them either'} (χ² without and with them: {'; '.join(f'{v:.0f} and {w:.0f} at ξ = {y:g}' for y,v,w in nb)})."
    return o or ' No wrong ingredient gives a χ² lower than the reference fit by more than 3.'
def couplingtext():
    P={x:REC[x]['ref']['P'] for x in XI}; s=[x for x in XI if P[x][2]>0]; a=XI[XI.index(s[0])-1]; return f"γ(20) rises monotonically from {P[XI[0]][2]:.2f} (ξ = {XI[0]:g}) through zero between ξ = {a:g} and {s[0]:g} to {P[XI[-1]][2]:.2f} (ξ = {XI[-1]:g})" if all(P[y][2]>P[x][2] for x,y in zip(XI,XI[1:])) else 'γ(20) is NOT monotonic'
def couplingtext2():
    P={x:REC[x]['ref']['P'] for x in XI}; k=[x for x in XI if x<=.6]; p=[x for x in XI if x>=.8]; return couplingtext()+f"; g(20) falls from {P[XI[0]][1]:.2f} to {P[.6][1]:.3f} on the KT side and, for the dual operator, rises from {P[.8][1]:.3f} to {P[XI[-1]][1]:.3f} on the Potts side; b_T is {max(P[x][4] for x in XI if x<=1.8):.0f} to {min(P[x][4] for x in XI if x<=1.8):.0f} for ξ ≤ 1.8 and {P[XI[-1]][4]:.0f} at ξ = {XI[-1]:g}; g₁₂ is {min(P[x][6] for x in k):.3f} to {max(P[x][6] for x in k):.3f} for ξ ≤ .6 and tends to zero on the Potts side."
def l1dev(): L=J('check_light'); return [(l['xi'],(l['t'][0]-tot(l['xi'],'xt')[0])/l['t'][1]) for l in L]
def level1text():
    L=J('check_light'); d=l1dev(); w=min(d,key=lambda t:t[1]); v=max(d,key=lambda t:t[1]); b=[(l['xi'],l['B'][0],REC[l['xi']]['ref']['P'][4],l['B'][1]) for l in L if l['B'][1]<4]; return f"The coupling B is returned with an error below 4 at ξ = {xirange([t[0] for t in b])}; there it is {max(t[1] for t in b):.0f} to {min(t[1] for t in b):.0f}, against b_T = {max(t[2] for t in b):.0f} to {min(t[2] for t in b):.0f} in the reference fits (T5), although nothing in the level-1 fits enforces this. x_t itself lies between {w[1]:+.1f} (ξ = {w[0]}) and {v[1]:+.1f} (ξ = {v[0]}) level-1 errors from the reference fits; for ξ ≤ .4 it is lower at {sum(q<0 for x,q in d if x<=.4)} of {sum(x<=.4 for x,_ in d)} fugacities ({', '.join(f'{q:+.1f}' for x,q in d if x<=.4)}): powers alone do not describe the logarithms of the KT point well."
def lightiter():
    L=J('check_light'); lo=[r for r in L if r.get('atmin')]; w=[(r['xi'],abs(r['xpe']-r['p'][0])) for r in L if not r.get('atmin')]; bad=[x for x,d in w if d>1e-3]; t=f"The iteration converged at all other fugacities." if (lo and not bad) else "The iteration converged at all fugacities." if not bad else f"At ξ = {xirange(bad)} it does not settle, because the set of distinct exponents changes with x_p; there the x_p used in the exponents differs from the returned one by up to {max(d for _,d in w):.4f}."
    if lo: t=f"At ξ = {xirange([r['xi'] for r in lo])} the fit returns x_p = {', '.join(pm(*r['p']) for r in lo)}, and an x_p below 1/8 is not on the AT line: 16x_p − 2 would be negative and the slowest correction would drop out of the list (this happened in the previous version and made the errors far too small; third review). There x_p = {lo[0]['xpe']:.4f} is used in the exponents. **With it the level-1 fit gives no useful result at these fugacities** (x_t/4x_p = {', '.join(pm(*r['rt']) for r in lo)}, c = {', '.join(pm(*r['c']) for r in lo)}; by the rule stated below these errors do not contain the widths of other priors with nearly the same evidence: for the previous version, without odd N, the reviewer found that such priors give .45 and .47 for the error of x_t/4x_p at ξ = 3.4 and 3.5, `reviews/review_M2_3b.md`), and the table of Section 1 contains no values (‡). "+t
    return t
def lightlow():
    L=J('check_light'); b=[r for r in L if r['xi']<=.6]; n=sum(r['rt'][0]<1 for r in b); e=[r['xi'] for r in L if any(r.get('edge',[0]))]; return f"On the close-packed side x_t/4x_p is below 1 at {'all '+str(n) if n==len(b) else str(n)+' of the '+str(len(b))} fugacities ξ ≤ .6 ({', '.join(f'{(r["rt"][0]-1)/r["rt"][1]:+.1f}' for r in b)} errors): fits with powers only have a common bias there, the logarithms of the KT point."
def cscatter():
    """level 2, c for xi>=1.8: range of c-1 and of (c-1)/(scatter error)"""
    v=[m['16+']['c'] for m in J('check_minfree') if m['xi']>=1.8]; r=[(a[0]-1)/a[1] for a in v]; assert min(r)>0; return f"{min(a[0]-1 for a in v):.4f}–{max(a[0]-1 for a in v):.3f}".replace('0.','.'),f"{min(r):.0f}–{max(r):.0f}"
def level2list(lim=3.):
    """all deviations of the central low-parameter version from the AT values above lim scatter errors"""
    M=J('check_minfree'); o=[]
    for n,k,t in (('x_σ','xs',.125),('x_t/4x_p','rt',1.),('4x_p·x_plaq','rp',1.),('c','c',1.)):
        d=[(m['xi'],(m['16+'][k][0]-t)/m['16+'][k][1]) for m in M if m.get('16+') and m['16+']['conv']]; d=[(x,v) for x,v in d if abs(v)>lim]
        if d: o.append(f"{n}: {', '.join(f'{v:+.1f} (ξ = {x:g})' for x,v in d)}")
    return "(iii) No deviation of the central version exceeds "+f"{lim:.0f} scatter errors." if not o else f"(iii) *All deviations of the central version above {lim:.0f} scatter errors*, in units of the scatter error: {'; '.join(o)}. They are covered by the quoted error only through the spread between the versions; the scatter alone is not an error estimate for these fits."
def ctl(): return {r['xi']:r for r in J('check_control')}
def control():
    """xi=3.2-4.0, reference priors and three times wider prior of the V~ term"""
    f=lambda a:'–' if a is None else str(a); rows=[]
    for x,r in ctl().items():
        for k,kA,n in (('free','AT','reference'),('free3','AT3','Ṽ prior × 3')):
            if k=='free3' and x not in (3.5,4.0): continue
            a,b=r[k],r[kA]; rows.append((f"{x:g}",n,pm(*a['xs']),pm(*a['rt']),pm(*a['rp']),pm(*a['c']),f"{a['chi']:.1f}/{a['n']}{star(a)}",f"{b['chi']:.1f}{star(b)}",f"{b['w'][0]:+.4f}({1e4*b['w'][1]:.0f})",f"{b['g'][0]:.4f}({1e4*b['g'][1]:.0f})",f(b['efolds'])))
    return tab(('ξ','priors','x_σ','x_t/4x_p','4x_p·x_plaq','c','χ²/data','χ² with (A)–(D) imposed','w(20), imposed','g(20), imposed','runaway after … e-folds'),rows)
def controltext():
    C=ctl(); r=C[4.0]; a,b,c,d=r['free'],r['AT'],r['free3'],r['AT3']; u=C[3.5]['free']; dv=max((abs(t),n) for t,n in a['pulls'] if n[:3]=='dv_')[0] if any(n[:3]=='dv_' for t,n in a['pulls']) else float('nan')
    return (f"At ξ = 4.0, which lies beyond the end point if the AT description holds (N ≤ 20, L ≤ 18; not one of the {len(XI)} points), the reference fit is poor: χ² = {a['chi']:.0f} for {a['n']} data ({b['chi']:.0f} with (A)–(D) imposed), against {u['chi']:.0f} for {u['n']} at ξ = 3.5. {a['dual']:.0f} of it comes from the uncomputed dressing of the Ṽ term in x_plaq (up to {dv:.1f} prior widths), {a['data']:.0f} from the data. The deviations are nevertheless compatible with zero (x_σ = {pm(*a['xs'])}, x_t/4x_p = {pm(*a['rt'])}, c = {pm(*a['c'])}). With three times wider priors for this term χ² is {c['chi']:.0f}, {d['chi']:.0f} with (A)–(D) imposed, and x_t/4x_p = {pm(*c['rt'])}: the relations pass"+(" (χ² can be larger with free deviations than with (A)–(D) imposed: the prior widths depend on the result through b_T, and the fit is repeated until it reproduces itself, which is not the same as the smallest χ²)" if a['chi']>b['chi'] else ""))
def controlchi(): return f"The high χ² with the unchanged prior is no sign of the transition: it belongs to a term whose size dependence is fitted at ξ ≤ 3.5, too, and χ² grows gradually towards the end point ({', '.join(f'{REC[x]["ref"]["chi"]:.0f}' for x in (3.,3.2,3.4,3.5))} at ξ = 3.0, 3.2, 3.4, 3.5)."
def controlshort():
    """Section 1"""
    C=ctl(); r=C[4.0]; a,c,d=r['free'],r['free3'],r['AT3']; u=C[3.5]['free']
    return (f"As a control ξ = 4.0 was analysed in the same way (N ≤ 20, L ≤ 18; not one of the {len(XI)} points). If the AT description holds, this point lies beyond the end point, and the flow runs away after only {controlend()} e-folds. The reference fit is poor there (χ² = {a['chi']:.0f} for {a['n']} data, against {u['chi']:.0f} for {u['n']} at ξ = 3.5), but most of the misfit ({a['dual']:.0f}) belongs to one uncomputed term of x_plaq. With three times wider priors for this term χ² is {c['chi']:.0f}, {d['chi']:.0f} with (A)–(D) imposed, and x_t/4x_p = {pm(*c['rt'])}: **(A)–(D) pass the test beyond the end point as well**. "
     f"Near the Potts end, passing the test is therefore no evidence that a point is critical, and the test cannot tell the critical line from a weakly first-order transition with a large correlation length. This information comes only from the running couplings relative to the separatrix, i.e. from assuming the AT description (Section 6.5).")
def control14():
    """fits with l>=14 at xi=4.0"""
    C=ctl(); r=C[4.0]; g=lambda k:r.get(k); a,b,c,d=g('free14'),g('AT14'),g('free314'),g('AT314'); u=C[3.5]; v=lambda q:f"χ² = {q['chi']:.0f} for {q['n']} data"+('' if q['conv'] else ', not converged: the fit does not reproduce itself')
    return (f"*Sizes ℓ ≥ 14.* On the critical line the fits with ℓ ≥ 14 and ℓ ≥ 16 agree. At ξ = 4.0 the reference fit with ℓ ≥ 14 fails ({v(a)}; x_t/4x_p = {pm(*a['rt'])}; with (A)–(D) imposed χ² = {b['chi']:.0f}{'' if b['conv'] else ', not converged'}), while at ξ = 3.5 χ² is {u['free14']['chi']:.0f} for {u['free14']['n']} data. With the wider prior of the Ṽ term it is {v(c)}, x_t/4x_p = {pm(*c['rt'])}, and χ² = {d['chi']:.0f}{'' if d['conv'] else ' (not converged)'} with (A)–(D) imposed. ")
def controlminima():
    """different minima of the free reference fit at the control fugacities"""
    C=ctl(); r=C[4.0]; m=r['minima']
    if not m: return f"The free fit at ξ = 4.0 was started from {r['starts']} points; none of them led to a fit that reproduces itself within 30 repetitions."
    b=m[0]; o=f"The free fit at ξ = 4.0 was started from {r['starts']} points. {b['hits']} of them end in the minimum of the table"
    for c in m[1:]: o+=f"; {c['hits']} in a minimum with χ² = {c['chi']:.1f} and ln E lower by {b['ev']-c['ev']:.1f}, where x_t/4x_p = {pm(*c['rt'])}, 4x_p·x_plaq = {pm(*c['rp'])}, x_σ = {pm(*c['xs'])}, c = {pm(*c['c'])}"
    if r['failed']: o+=f"; {r['failed']} did not converge"
    k=[x for x in C if x!=4.0 and len(C[x]['minima'])>1]; u=[x for x in C if x!=4.0 and len(C[x]['minima'])==1]
    o+='. '+(f"At ξ = {', '.join(f'{x:g}' for x in u)} all starting points ({C[u[0]]['starts']}) lead to one minimum." if u else '')+(f" At ξ = {', '.join(f'{x:g}' for x in k)} there is more than one minimum as well (`check_control.txt`)." if k else ''); return o
def controlcut():
    C={r['xi']:r for r in J('check_control')}; r=C[3.4]; c=r['cut']; return f"ξ = 3.4 cut to N ≤ 20, L ≤ 18 gives x_t/4x_p = {pm(*c['rt'])}, x_σ = {pm(*c['xs'])}, against {pm(*r['free']['rt'])}, {pm(*r['free']['xs'])} with all sizes"
def control2(short=False):
    """Section 6.5: the test without a fit beyond the end point"""
    C={c['xi']:c for c in J('control2')}; N=(9,13,17); f=lambda x:' / '.join(f"{next(r['rm'] for r in C[x]['rows'] if r['N']==n):.4f}" for n in N); far=[x for x in C if x>5]; near=[x for x in C if x<5]; L=lambda x:C[x]['rows'][-1]
    dec=lambda x:all(a['rm']>b['rm'] for a,b in zip(C[x]['rows'],C[x]['rows'][1:])); up=lambda x:C[x]['rows'][-1]['rm']>C[x]['rows'][-2]['rm']>C[x]['rows'][-3]['rm']; assert far and all(dec(x) for x in near) and all(up(x) for x in far) and all(L(x)['lev']['p']<.125 for x in far); xf=' and '.join(f'{x:g}' for x in far); g=lambda x:f"{C[x]['rm']['two']:.3f}"
    if short: return f"The test without a fit does not see the end point either: at ξ = 4 the ratio R behaves as on the critical line; it moves away from 1 with increasing size only at ξ = {xf}. What excludes ξ = 4, {xf} from the Ashkin–Teller line without a fit is x_p itself: at the crossing temperature it is {', '.join(f'{L(x)["lev"]["p"]:.3f}' for x in [4.]+far)}, below 1/8 (at ξ = 3.4 it is {L(3.4)['lev']['p']:.3f})."
    return (f"*The test without a fit beyond the end point.* R of Section 3 at T_× for N = 9 / 13 / 17 and for the largest N (`control2.py`):\n\n"+tab(('ξ','R(N), N = 9 / 13 / 17','largest N','R','limit, power N⁻²','x_p = x̃_p'),[(f'{x:g}',f(x),L(x)['N'],f"{L(x)['rm']:.4f}",g(x) if x in near else '–',f"{L(x)['lev']['p']:.4f}") for x in C])+
     f"\n\nThis test does not see the end point: at ξ = 4.0 R decreases with N as on the critical line, and its simple limits increase smoothly with ξ ({', '.join(g(x) for x in near)} at ξ = {', '.join(f'{x:g}' for x in near)}). Only at ξ = {xf} R increases with N for the larger sizes, away from 1, as it must where the transition is strongly first order. R itself differs from 1 by only {' and '.join(f'{100*(L(x)["rm"]-1):.0f} %' for x in far)} there.\n\n"
     f"What excludes these three points from the AT line without a fit is x_p itself. On the line it is not smaller than 1/8, and its finite-size corrections are small there (at ξ = 3.4 x_p(T_×) = {L(3.4)['lev']['p']:.4f} for N = {L(3.4)['N']}, {pm(*tot(3.4,'xp'))} extrapolated). At ξ = 4.0 x_p(T_×) is {C[4.0]['rows'][0]['lev']['p']:.4f} for N = {C[4.0]['rows'][0]['N']} and {L(4.0)['lev']['p']:.4f} for N = {L(4.0)['N']}, at ξ = {xf} {' and '.join(f'{L(x)["lev"]["p"]:.3f}' for x in far)}. So ξ = 4.0 does not lie on the critical line of the AT description, although (A)–(D) pass there; in the fits this appears as w(20) < 0.")
MX=(.001,.005,.02,.05,.1,.6,1.8,2.2,2.6,3.,3.2,3.4,3.5)
def margin(): M={m['xi']:m for m in J('margin')}; return tab(('ξ',)+tuple(f'{x:g}' for x in MX),[('w(20)',*[f"{M[x]['w']:.3f}" for x in MX]),('distance',*[pm(M[x]['margin'],M[x]['err']) for x in MX])])
def marginfar(lim=.25): M={m['xi']:m for m in J('margin')}; f=[x for x in XI if M[x]['margin']>lim]; assert f==[x for x in XI if f[0]<=x<=f[-1]]; return f,[x for x in XI if x<f[0]],[x for x in XI if x>f[-1]],M
def margintext():
    f,lo,hi,M=marginfar(); return (f"For {f[0]:g} ≤ ξ ≤ {f[-1]:g} the distance is at least {math.floor(100*min(M[x]['margin'] for x in f))/100:.2f}, and the ambiguity does not matter. It goes to zero at the Potts end (ξ* = {endtexts()['XISTAR']}) and also at close packing, where the line starts at the KT point; there it is proportional to ξ (distance/ξ = {', '.join(f'{M[x]["margin"]/x:.1f}' for x in lo+f[:1])} at ξ = {', '.join(f'{x:g}' for x in lo+f[:1])}). With the constants of the flow cut one order lower (k₆ = k₇ = r₈ = 0) and the fit repeated the distances for ξ ≤ {f[0]:g} change by at most {max(abs(v-M[x]['margin']) for x in lo+f[:1] for v in M[x]['low']):.4f}. "
     f"So for ξ ≤ {lo[-1]:g} as well as for ξ ≥ {hi[0]:g} it follows only from the AT flow that a point lies on the critical side. At small ξ this is supported by the KT temperature that was found directly at ξ = 0 (Section 7.1); at the Potts end there is no such support.")
def controlend(): r={r['xi']:r for r in J('check_control')}[4.0]; return str(r['AT']['efolds'])
def l1xt(): d=dict(l1dev()); return f"{d[.2]:+.1f} and {d[.4]:+.1f} errors"
def nvar():
    """number of variations in the two parts of the line (KT side: expansion in g)"""
    n=lambda x:len([k for k in REC[x] if k not in SUB+CON+('ref','starts','second minimum') and not k.startswith(P7)]); lo=[n(x) for x in XI if x<.7]; hi=[n(x) for x in XI if x>.7]; r=lambda v:f'{min(v)}' if min(v)==max(v) else f'{min(v)}–{max(v)}'; return f'{r(hi)} variations at ξ ≥ .8 and {r(lo)} at ξ ≤ .6'
ENDMIN=.01      # minimum error of xi*, not derived
def endnum():
    t=open(os.path.join(DATA,'record7/endpoint.txt')).read().strip().split('\n'); v=[tuple(map(float,re.search(r'xi\*=([\d.]+) T\*=([\d.]+)',l).groups())) for l in t]; r=v[0]; ex=max(abs(a[0]-r[0]) for a in v); et=max(abs(a[1]-r[1]) for a in v); return r[0],max(ex,ENDMIN),r[1],max(et,.0005)
def endtexts():
    x,ex,t,et=endnum(); return dict(XISTAR=pm(x,ex),TSTAR=pm(t,et),MUSTAR=f'{t*math.log(x):.2f}',XI35=f'{(3.5-x)/ex:.1f}')
# ---------------------------------------------------------------- level crossing at the close-packed end
def twolev(): return json.load(open(os.path.join(DATA,'twolevel.json')))
def twrow(k,q):
    x,g,n=k.split(); g_=dict(d='diagonal',r='row')[g]; d=q.get('delta',q['gap']*q['cos']); return (x,g_,n,f"{q['gap']:.5f}",f"{d:+.5f}",f"{q['M']:+.5f}",f"{q['cos']:+.3f}",pm(1e5*q['S'],1e5*q['err']) if q['err']>5e-8 else f"{1e5*q['S']:.2f}",*((f"{q['dd']:+.3f}",f"{q['ddmodel']:+.3f}") if 'dd' in q else ('–','–')))
TWH=('ξ','geometry','N or L','E₂ − E₁','δ = E_m − E_t','M','cos ψ','S = E_t − E₁ [10⁻⁵]','ratio of derivatives, measured','from ψ')
def twotab(): L=twolev()['levels']; return tab(TWH,[twrow(k,q) for k,q in L.items() if k.split()[0]=='0.001' and int(k.split()[2])>=12])
def twoall(): return tab(TWH,[twrow(k,q) for k,q in twolev()['levels'].items()])
def twotext():
    T=twolev(); L=T['levels']; c=T['check']; p=T['p']; m=[len(q['modes']) for q in L.values() if q.get('modes')]; w=lambda g,n:(p['A'+g]+p['B'+g]*math.log(n*(2**.5 if g=='d' else 1)/20)); sg=[int(k.split()[2]) for k,q in L.items() if k.startswith('0.001 d') and q['delta']<0]; sr=[int(k.split()[2]) for k,q in L.items() if k.startswith('0.001 r') and q['delta']<0]; big=lambda x:max(q['S'] for k,q in L.items() if k.split()[0]==x and int(k.split()[2])*(2**.5 if ' d ' in k else 1)>=16); d=[REC[x]['mixing amplitudes free']['rt'][0]-REC[x]['ref']['rt'][0] for x in (.02,.05,.1)]
    return (f"The model has {T['npar']} parameters and is fitted to the {T['n']} measured distances E₂ − E₁ for ℓ ≥ 11 at ξ = .001, .005, .02, .05 (between {min(q['gap'] for k,q in L.items() if k.split()[0]!='0.1'):.4f} and {max(q['gap'] for k,q in L.items() if k.split()[0]!='0.1'):.2f}): root mean square deviation {100*T['rms']:.1f} %, largest {100*T['max']:.1f} %. At ξ = .001 (table) δ is negative for N ≤ {max(sg)} (diagonal) and L ≤ {max(sr)} (row): there the lowest level is mainly the marginal-operator level. M is much larger in the diagonal geometry (at ξ = .001 {L['0.001 d 16']['M']:.4f} against {L['0.001 r 22']['M']:.4f} at ℓ ≈ 22); in the row geometry it changes sign near L = 22. *Check with data that are not fitted:* by the Hellmann–Feynman theorem (dE₁/dT − dE₂/dT)/(dx_p/dT) = a cos ψ − c sin ψ, cos ψ = δ/(E₂−E₁), with slowly varying a and c. With ψ from the distances, {len(c['coef'])} parameters for a and c describe {c['n']} values between {c['lo']:.2f} and {c['hi']:.2f} with a root mean square difference of {c['rms']:.3f} (largest {c['max']:.2f}). "
     f"The ratio follows the angle ψ through the crossing. S = E_t − E₁ is added to the measured lowest level; for ℓ ≥ 16 it is at most {num2(big('0.001'))} at ξ = .001, {num2(big('0.005'))} at .005, {num2(big('0.02'))} at .02 and {num2(big('0.05'))} at .05. Its error consists of the posterior error of the model and the differences to {len(T['var'])} variations of it. It enters the fits as a covariance between the sizes: {min(m)}–{max(m)} functions of the size (singular vectors), each with a free amplitude of width one. At ξ = .1 M is extrapolated and 30 % of S are added to the error. All sizes: T23. The earlier versions of this work used the second-order form S = M²/Δ with a common free amplitude for both geometries; at ξ = .02, .05 and .1 this changes x_t/4x_p by only {', '.join(f'{1e5*v:+.1f}' for v in d)}·10⁻⁵ (variation “mixing amplitudes free”), at ξ ≤ .005 it is wrong.")
def two0text():
    """the splitting at xi=0 gives M and S without a fit (twolevel0.py)"""
    O=J('twolevel0')['levels']; d=max(abs(o['S0']-o['S'])/o['err'] for o in O); t=tab(('ξ','geometry','N or L','distance at ξ = 0, T_KT [10⁻⁵]','M from it [10⁻⁵]','M of the two-level model','S from it [10⁻⁵]','S of the two-level model'),[(f"{o['xi']:g}",'diagonal' if o['g']=='d' else 'row',o['n'],f"{1e5*o['gap0']:.0f}",f"{1e5*o['M0']:.0f}",f"{1e5*o['M']:.0f}",f"{1e5*o['S0']:.1f}",pm(1e5*o['S'],1e5*o['err'])) for o in O])
    return (f"*Check without a fit* (`twolevel0.py`; the idea is that of the reviewer of this section, `reviews/review_M3b1.md`). At ξ = 0 the winding number is conserved and the two lowest levels of this sector do not mix. Their distance at T_KT is the splitting of the multiplet by the lattice. The basis (E_t, E_m) of the AT line and the basis at ξ = 0 differ by a permutation of the three SU(2) axes, i.e. by a rotation of the two-dimensional space by 120°. To leading order in ξ the lattice therefore contributes −½ of this distance to δ and √3/2 of it to 2M; there is no free parameter. With this M the measured distances E₂ − E₁ at ξ = .001 and .005 give δ and S directly:\n\n"+t+
     f"\n\nAll {len(O)} values of S for 16 ≤ ℓ ≤ 28 (N, L ≤ 20, where spectra at ξ = 0 exist) agree with the two-level model within {d:.1f} of its errors. The only assumption about x_t in this analysis is that δ vanishes at the KT point up to lattice terms, i.e. that x_t = 2 there; the reviewer left an offset free, found .0006(6) to .0015(8) depending on the form of the fit, and S changed by less than 10⁻⁴.")
# ---------------------------------------------------------------- partner levels (odd N)
P7Q=(('x_σ','xs',.125),('x_t/4x_p','rt',1.),('4x_p·x_plaq','rp',1.),('c','c',1.),('x̃_p/x_p','rpb',1.),('x̃_t/4x_p','rtb',1.),('4x_p·x̃_plaq','rplb',1.))
AVG=(.3,1.0)
NOFIT=(.6,2.6)      # range of xi in which the pair-mean ratio approaches its limit like N^-2
def nofit():
    """Section 3: ratio of the pair means at the temperature where x_p equals its partner; no fit"""
    f=lambda v:f'{v:.5f}' if v==v else '–'; rows=[]
    for c in J('check_crossing'):
        if c['xi']<=.1: continue
        r={q['N']:q for q in c['rows']}; rows.append((f"{c['xi']:g}",' / '.join(f(r[n]['rm']) for n in (9,15,21)),f(c['rm']['two']),f"{f(c['rm']['three'])} ({c['rm']['p']:.1f})" if c['rm']['three']==c['rm']['three'] else '–',' / '.join(f'{v:.4f}' for n0,v,e in c['slow'][:3]) if c['xi']>=NOFIT[0] else '–',f"{r[21]['re']:.4f} / {r[21]['ro']:.4f}",f"{1e4*(r[21]['rmTc']-1):+.1f} / {1e4*(c['th']['R']['21']-1):+.1f}"))
    return tab(('ξ','R(N) at T_×, N = 9 / 15 / 21','limit, power N⁻²','limit, free power (power)','limit, N⁻² and N^(−2x_p), N ≥ 11 / 13 / 15','x_t/4x_p of the level / of its partner, N = 21','R(21) − 1 at T_c [10⁻⁴]: measured / calculated'),rows)
def nofitall():
    rows=[]
    for c in J('check_crossing'):
        for q in c['rows']: rows.append((f"{c['xi']:g}",q['N'],f"{q['T']:.7f}",f"{1e6*(q['T']-c['Tc']):+.1f}",*[f"{q['lev'][k]:.6f}" for k in ('p','t','tb','pl','plb')],f"{q['rm']:.6f}",f"{q['rpl']:.6f}"))
    return tab(('ξ','N','T_×','T_× − T_c [10⁻⁶]','x_p = x̃_p','x_t','x̃_t','x_plaq','x̃_plaq','(x_t+x̃_t)/4(x_p+x̃_p)','(x_p+x̃_p)(x_plaq+x̃_plaq)'),rows)
def nofitrange():
    C=[c for c in J('check_crossing') if NOFIT[0]<=c['xi']<=NOFIT[1]]; a=[c['rm']['two'] for c in C]; b=[c['rm']['three'] for c in C]; assert all(v==v for v in a+b); return C,(min(a),max(a)),(min(b),max(b)),max(abs(v-1) for v in a+b)
def nofitslow():
    """largest distance from 1 of the limits with the additional slow term, for parts of the range"""
    C=[c for c in J('check_crossing') if NOFIT[0]<=c['xi']<=NOFIT[1]]; return {c['xi']:max(abs(v-1) for n0,v,e in c['slow'][:3]) for c in C}
def upto(v,k=1):
    """rounded up, written as n·10^-k"""
    e=math.floor(math.log10(v)); m=math.ceil(v/10**e*(1-1e-9)); e,m=(e+1,1) if m==10 else (e,m); return f"{m}·10"+str(e).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
def nofitres():
    """resolution of the test when a slow term is allowed, as text"""
    w=nofitslow(); return f"{upto(max(w.values()))} ({upto(w[1.])} at ξ = 1.0)"
def nofitshort():
    C,a,b,m=nofitrange(); A=[c for c in J('check_crossing') if c['xi']>.1]; f2=lambda k:(lambda v:f'{min(v):.4f}–{max(v):.4f}')([c['av'][k] for c in A if AVG[0]<=c['xi']<=AVG[1]]); miss=lambda X:100*max(max([abs(c['rm']['two']-1)]+[abs(c['rm']['three']-1)]*(c['rm']['three']==c['rm']['three'])) for c in X); dd=1e4*max(abs(c['th']['R']['21']-c['rows'][-1]['rmTc']) for c in A); assert all(c['rows'][-1]['N']==21 for c in A); B={c['xi']:c for c in A}
    return (f"At the temperature where x_p (even N) equals its partner level (odd N), the ratio of the pair means R = (x_t+x̃_t)/4(x_p+x̃_p) of the raw levels approaches 1 like N⁻² for {NOFIT[0]:g} ≤ ξ ≤ {NOFIT[1]:g}; extrapolated with that power it is {a[0]:.4f}–{a[1]:.4f}, with a free power {b[0]:.4f}–{b[1]:.4f}. If a slower term N^(−2x_p) is allowed in addition, the limits differ from 1 by up to {nofitres()}. This is a statement about the mean of a level and its partner: a violation with opposite signs in the two would not be seen, and the single level x_t/4x_p still is {B[1.]['rows'][-1]['re']:.3f} (ξ = 1) to {B[3.4]['rows'][-1]['re']:.3f} (ξ = 3.4) at N = 21. "
     f"x_σ and c, averaged over the two lattice orientations and extrapolated with ℓ⁻², are {f2('xslim')} and {f2('clim')} for {AVG[0]:g} ≤ ξ ≤ {AVG[1]:g}. Towards both ends the corrections decay more slowly, and the simple extrapolation of R misses 1 (by up to {miss([c for c in A if c['xi']>NOFIT[1]]):.1f} % for ξ > {NOFIT[1]:g} and {miss([c for c in A if c['xi']<NOFIT[0]]):.1f} % at ξ = {A[0]['xi']:g}); the calculated corrections, without a free amplitude, reproduce R at N = 21 to {dd:.1f}·10⁻⁴ at all ξ ≥ {A[0]['xi']:g}")
def nofittext():
    C=J('check_crossing'); D,a,b,m=nofitrange(); last={c['xi']:1e6*(c['rows'][-1]['T']-c['Tc']) for c in C}; p=[c['rm']['p'] for c in D]; lo=[c for c in C if .1<c['xi']<NOFIT[0]]; hi=[c for c in C if c['xi']>NOFIT[1]]; B={c['xi']:c for c in C}; w=nofitslow(); P={r['xi']:r for r in J('check_pairs')}; rms=max(e for c in D for n0,v,e in c['slow'][:3]); one=[c for c in D if c['xi']<=1.8 and c['re']['three']==c['re']['three']]
    dt={c['xi']:1e6*(c['Tx']['three']-c['Tc']) for c in C if c['Tx']['three']==c['Tx']['three']}; no=[c['xi'] for c in C if c['xi']>=.1 and c['xi'] not in dt]; M=[c for c in C if AVG[0]<=c['xi']<=AVG[1]]; da=[abs(v) for x,v in dt.items() if x>=.1]; sm=[x for x in dt if x<=.02]; lim=lambda k,f='.4f':', '.join(f"{c['rm'][k]:{f}}" if c['rm'][k]==c['rm'][k] else '–' for c in hi)
    ck=[c for c in C if 'chk' in c]
    return (f"For ξ ≤ .1 x̃_t is mixed with other levels and R is not formed. All numbers: T24."+(f" (Check of the extrapolated curvature: spectra with N = 21 computed at T_× for ξ = {' and '.join(f'{c["xi"]:g}' for c in ck)} change R(21) by at most {num2(max(abs(c['chk']) for c in ck))}.)" if ck else '')+f"\n\n"
     f"*What R tests.* Only the mean of each pair. If x_t = 4x_p + d and x̃_t = 4x̃_p − d, R is 1 for every d. At these sizes such a d exists: the single levels differ from 4x_p by up to {100*max(abs(B[x]['rows'][-1][k]-1) for x in (1.8,) for k in ('re','ro')):.0f} % at ξ = 1.8 and {100*max(abs(B[x]['rows'][-1][k]-1) for x in (3.4,) for k in ('re','ro')):.0f} % at ξ = 3.4 (N = 21, sixth column). The difference decays with the local exponents {', '.join(f'{P[x]["t"]["exp"][-1]:.2f}' for x in (1.0,1.8,2.6))} at ξ = 1.0, 1.8, 2.6, where the AT line has 16x_p − 2 = {', '.join(f'{P[x]["w"][0]:.2f}' for x in (1.0,1.8,2.6))} (T19). x_t/4x_p of the level alone, extrapolated with a free power, gives {', '.join(f'{c["re"]["three"]:.4f}' for c in one)} at ξ = {', '.join(f'{c["xi"]:g}' for c in one)}; at larger ξ the decay is too slow for this ({', '.join(f'{B[x]["re"]["three"]:.3f}' for x in (2.6,3.4))} at ξ = 2.6, 3.4). That d → 0 there is a result of the theory and of the fits, not of this test.\n\n"
     f"*Limits.* For {NOFIT[0]:g} ≤ ξ ≤ {NOFIT[1]:g} R approaches its limit with a power between {min(p):.1f} and {max(p):.1f}, close to the N⁻² of T T̄ and the spin-4 currents, and the limits are {a[0]:.5f} to {a[1]:.5f} (N⁻²) and {b[0]:.5f} to {b[1]:.5f} (free power). Both assume a single power. The form R₀ + aN⁻² + bN^(−2x_p), which contains the slowest correction of the single levels, describes the same numbers as well (root mean square deviation at most {upto(rms)}), and its limits differ from 1 by up to {nofitres()} (fifth column). **So on this part of the line (B) can be read off the raw spectra for the pair means, without a coupling, a computed coefficient or a prior, with this resolution; if the slow term is absent from R, as the calculation below says, the resolution is {upto(m)}.** A violation of x_t = 4x_p in the pair mean that decays slowly would be seen as well: .01·(ℓ/20)^−0.3 in the mean of x_t and x̃_t (Section 6.3) would make R − 1 larger by {.01*(21*2**.5/20)**-.3/(4*B[1.]['rows'][-1]['lev']['p']):.3f} at ξ = 1.0, N = 21, where it is {B[1.]['rows'][-1]['rm']-1:.3f}. What begins only at lengths well above 30 is not seen. "
     f"For ξ ≤ .4 the local powers are smaller ({min(c['rm']['p'] for c in lo):.1f}–{max(c['rm']['p'] for c in lo):.1f}) and the two limits lie on the two sides of 1; for ξ ≥ {min(c['xi'] for c in hi):g} the limits with N⁻² are {lim('two')}, with a free power {lim('three')} (ξ = {', '.join(f'{c["xi"]:g}' for c in hi)}).\n\n"
     f"*Temperature.* T_× tends to the T_c of the reference fits: the difference at N = 21 lies between {max(last.values()):+.0f}·10⁻⁶ (ξ = {max(last,key=last.get):g}) and {min(last.values()):+.0f}·10⁻⁶ (ξ = {min(last,key=last.get):g}). This is no test of the AT line, because T_× → T_c follows from every difference x̃_p − x_p that vanishes for N → ∞; at T_c x̃_p is smaller than x_p by {', '.join(f'{-100*B[x]["rows"][-1]["dp"]:.1f} %' for x in (1.0,2.6,3.5))} at ξ = 1.0, 2.6, 3.5 (N = 21). With a free power the limit of T_× agrees with the T_c of the fits to {max(da):.0f}·10⁻⁶ or better for ξ ≥ .1{' (no extrapolation at ξ = '+', '.join(f'{x:g}' for x in no)+', where the sequence has an extremum)' if no else ''}; at ξ = {', '.join(f'{x:g}' for x in sm)} it misses it by {', '.join(f'{dt[x]:+.0f}' for x in sm)}·10⁻⁶, because there the local power still changes with N. R hardly depends on this choice of T: with T_c of the fit instead of T_× it changes by at most {max(abs(c['rows'][-1]['rm']-c['rows'][-1]['rmTc']) for c in C if c['xi']>.1):.4f} at N = 21. "
     +nofitwhy()+"\n\n"+
     f"*The other relations.* The analogous product (x_p + x̃_p)(x_plaq + x̃_plaq) for (C) has larger slow corrections of order γ² and reaches 1 in this simple way only near ξ = .6 ({B[.6]['rpl']['two']:.4f}, {B[.6]['rpl']['three']:.4f}; T24). "
     f"x_σ and c have no partner, but their corrections of spin 2 and 4 have opposite signs in the two lattice orientations. Averaged over the two orientations at equal circumference, at the limit of T_×, and extrapolated with ℓ⁻² from the two largest rows, they are x_σ = {', '.join(f'{c["av"]["xslim"]:.4f}' for c in M)} and c = {', '.join(f'{c["av"]["clim"]:.4f}' for c in M)} at ξ = {', '.join(f'{c["xi"]:g}' for c in M)}. So in the middle of the line (A), (D) and, for the pair means, (B) are visible nearly without analysis. Away from it this simple average is not enough: at ξ = 3.4 it gives x_σ = {B[3.4]['av']['xslim']:.3f} and c = {B[3.4]['av']['clim']:.3f}, because the corrections of order γ² that do not change sign decay only as ℓ^(−2x_p), and at small ξ the logarithms of the KT end remain. There the theory of Section 4 is needed.")
def nofitwhy():
    """why the ratio of the pair means converges fast in the middle of the line and slowly at the ends: calculated corrections (crossing7.py theory)"""
    C={c['xi']:c for c in J('check_crossing') if c['xi']>.1}; r={x:{q['N']:q for q in c['rows']} for x,c in C.items()}; d={x:c['th']['R']['21']-r[x][21]['rmTc'] for x,c in C.items()}; pt=lambda k,X:[1e4*C[x]['th']['parts'][k] for x in X]; mid=[x for x in C if .6<=x<=1.8]; hi=[x for x in C if x>=2.6]; rg=lambda v:f"{min(v,key=abs):+.0f} to {max(v,key=abs):+.0f}"; s2={x:abs(c['th']['S2'][0]/c['th']['S2'][1]-1) for x,c in C.items()}; lo=min(C); bw=lambda x,n:1e4*(C[x]['th']['R'][str(n)]-1)
    return (f"\n\n*Why this works, and why not at the ends.* The corrections calculated in Section 4, with the couplings of the fits in which (A)–(D) are imposed and without any free amplitude, give R(21) − 1 to within {1e4*max(map(abs,d.values())):.1f}·10⁻⁴ at every ξ (last column of the table and lines in the figure; the couplings come from fits to the same levels, so this is an explanation and not a further test). The slowest correction of the single levels, γ² ∝ ℓ^(−2x_p), cancels in R: its larger part shifts x_p and x̃_p in opposite directions, and the rest satisfies S_t − S₀ = 4(S_p − S₀) to within {100*max(v for x,v in s2.items() if x>=.6):.1f} % for ξ ≥ .6 ({100*max(s2.values()):.0f} % for all ξ), i.e. it acts like a change of x_p itself. "
     f"For .6 ≤ ξ ≤ 1.8 the spin-4 currents ({rg(pt('b',mid))}, in units 10⁻⁴ at N = 21) and T T̄ ({rg(pt('u',mid))}) remain, both ∝ N⁻². For ξ ≤ .4 the coupling of T T̄ is large, because g² feeds it ({C[lo]['th']['parts']['u']*1e4:+.0f} at ξ = {lo:g}); it decays as N⁻² ln N or N^(−2w), w = 1/x_p − 2, and no single power describes it. For ξ ≥ 2.6 the contributions of g ({rg(pt('g',hi))}) and of γ ({rg(pt('gam',hi))}; orders γ²g² and γ⁴) are large, cancel only in part and decay slowly. At ξ = 3.4 the calculated R − 1, whose limit is 0, is still {bw(3.4,101):.0f}·10⁻⁴ at N = 101 and {bw(3.4,1001):.0f}·10⁻⁴ at N = 1001. So the distance of the simple limits from 1 near the ends is what a theory with x_t = 4x_p gives at N ≤ 21.")
def efscan():
    """weight of the two-level analysis: error of S multiplied by 100"""
    E={(r['xi'],r['ef']):r for r in J('check_efscan')}; X=sorted({x for x,_ in E}); assert all(r['conv'] for r in E.values()); q=[E[x,100.] for x in X]
    return f"*How much depends on this analysis?* If the error of S is multiplied by 100, the energy levels at the sizes near the crossing have practically no weight in the fits of Section 5. Then x_t/4x_p = {', '.join(pm(*r['rt']) for r in q)} at ξ = {', '.join(f'{x:g}' for x in X)}, against {', '.join(pm(*E[x,1.]['rt']) for x in X)} in the reference fits (posterior errors; `efscan7.py`). So the two-level analysis improves the precision, but the result does not rest on it."
def have7(x,k): return not (k in ('rtb','mt','ht','rm') and x<=.1)      # x_t' is not used for xi<=.1
def nodd(): return max(max(r['ns_odd']) for r in [dict(ns_odd=[n for g,n in REC[x]['ref']['ns'] if g=='odd'] or [0]) for x in XI])
def pairrows(X):
    P={r['xi']:r for r in J('check_pairs')}; rows=[]
    for x in X:
        r=P[x]; t,pl=r['t'],r['pl']; rows.append((x,t['val'][-1][0],*((f"{t['val'][-1][1]-t['val'][-1][2]:.5f}",f"{t['exp'][-1]:.2f}") if x>.1 else ('–','–')),f"{r['w'][0]:.2f}",f"{pl['val'][-1][1]-pl['val'][-1][2]:.5f}",f"{pl['exp'][-1]:.2f}",f"{r['w'][1]:.2f}"))
    return tab(('ξ','N','x_t − x̃_t','local exponent','16x_p − 2','x_plaq − x̃_plaq','local exponent','1/x_p − 2'),rows)
def twdata():
    r={}
    for t in J('twist58'): r.setdefault(t['xi'],{})[t['N']]=t
    return r
def twist():
    """levels of dimension 5/8 at the largest N"""
    rows=[]
    for x,o in sorted(twdata().items()): t=o[max(o)]; rows.append((x,t['N'],f"{t['gam']:+.3f}",f"{t['g']:.3f}",f"{t['x']:.5f}",f"{t['xth']:.5f}",f"{t['im']:+.5f}",f"{t['im1']:+.5f}",f"{t['im2']:+.5f}"))
    return tab(('ξ','N','γ(ℓ)','g(ℓ)','x from the modulus','calculated','I from the phase','first order','first and second order'),rows)
def twistall(): return tab(('ξ','N','x from the modulus','calculated','I from the phase','first order','first and second order'),[(x,n,f"{t['x']:.5f}",f"{t['xth']:.5f}",f"{t['im']:+.5f}",f"{t['im1']:+.5f}",f"{t['im2']:+.5f}") for x,o in sorted(twdata().items()) for n,t in sorted(o.items())])
def twisttext():
    L=[o[max(o)] for x,o in sorted(twdata().items())]; V={t['xi']:t for t in L}; d={x:t['x']-t['xth'] for x,t in V.items()}; far=max(L,key=lambda t:abs(t['x']-.625)); m=max(abs(v) for x,v in d.items() if x>=.1); D={x:t['im']-t['im2'] for x,t in V.items()}; c=[(x,D[x]/V[x]['gam']**3) for x in V if x>1.]; o=twdata()[.3]
    return (f"The levels are up to {abs(far['x']-.625):.3f} away from 5/8 at these sizes (ξ = {far['xi']}). The calculation reproduces them to {m:.4f} or better for ξ ≥ .1 and to {abs(d[.02]):.3f} at ξ = .02, where g = {V[.02]['g']:.2f}; at ξ = .3, where γ is smallest, the difference falls as "+', '.join(f"{1e4*(o[n]['x']-o[n]['xth']):.1f}" for n in sorted(o))+f" (units 10⁻⁴) for N = {', '.join(map(str,sorted(o)))}. "
        f"For ξ ≥ 1.8 it does not fall in this range ({'; '.join(', '.join(f'{1e4*(twdata()[x][n]["x"]-twdata()[x][n]["xth"]):+.0f}' for n in (9,11,13))+f' at ξ = {x:g}' for x in (1.8,2.6,3.4))}, same units, N = 9, 11, 13); it has the order of magnitude of the omitted terms (γ²g, γ⁴, ℓ⁻⁴), which were not calculated for these states. "
        f"The phase is reproduced to {max(abs(D[x]) for x in D if .2<=x<=1.):.4f} or better for .2 ≤ ξ ≤ 1. At larger ξ the difference is {', '.join(f'{v:.3f}' for _,v in c)} times γ³ (ξ = {', '.join(f'{x:g}' for x,_ in c)}), i.e. of the first omitted order with a small coefficient; for ξ < .2, where g is large and I nearly vanishes, it is at most {max(abs(D[x]) for x in D if .05<x<.2):.4f} (ξ = .1, .15) and {abs(D[.02]):.3f} (ξ = .02). "
        f"{twist2()}So the states of dimension 5/8 are present, with the corrections expected for the orbifold, and the operator O has the coupling γ that the fits assign to it, also near the Potts end. This is a test of the description, not a precise test of (A)–(D).")
def twist2():
    """where do the second-order terms of the phase make the agreement worse?"""
    L=[o[max(o)] for x,o in sorted(twdata().items())]; w=[t for t in L if abs(t['im']-t['im2'])>abs(t['im']-t['im1'])]
    return '' if not w else f"The second-order terms improve the phase at ξ = {', '.join(f'{t["xi"]:g}' for t in L if t not in w)} and make it worse at ξ = {', '.join(f'{t["xi"]:g}' for t in w)} (measured − calculated without and with them: {'; '.join(f'{t["im"]-t["im1"]:+.4f}, {t["im"]-t["im2"]:+.4f}' for t in w)}): there the omitted third order is not smaller than the second. "
def pairs(): return pairrows((.005,.05,.2,.6,1.0,1.8,2.6,3.0,3.4))
def pairsall():
    rows=[]
    for r in J('check_pairs'):
        for k,n in (('t','x_t'),('pl','x_plaq'),('p','x_p')): q=r[k]; rows.append((r['xi'],n,'; '.join(f"{a[0]}: {a[1]:.6f}, {a[2]:.6f}" for a in q['val'][-3:]),f"{q['val'][-1][1]-q['val'][-1][2]:+.6f}",' '.join(f'{v:.3f}' if v==v else '–' for v in q['exp'])))
    return tab(('ξ','level','N: level (interpolated from even N), partner; both as e + 1/12','difference at the largest N','local exponents of the difference between successive N'),rows)
def pairtext():
    P={r['xi']:r for r in J('check_pairs')}; a=[(x,P[x]['t']['exp'][-1]-P[x]['w'][0]) for x in XI if .6<=x<=1.4]; b=[(x,P[x]['pl']['exp'][-1]-P[x]['w'][1]) for x in XI if x<=.6]; q=P[3.4]; m=[(x,P[x]['t']['exp'][-1]) for x in XI if x>=.6]; mono=all(u[1]>v[1] for u,v in zip(m,m[1:]))
    return (f"(The local exponent is that between the two largest N. For ξ ≤ .1 x_t and x̃_t are mixed with other levels, Section 4.3; the measured values are in T19.) x_t − x̃_t is √2g on the Potts side and x_plaq − x̃_plaq is √2g on the KT side, up to higher orders. Where γ is small the exponents are those of the two vertex operators: for ξ ≤ .6 the exponent of x_plaq − x̃_plaq differs from 1/x_p − 2 by {min(d for _,d in b):+.2f} to {max(d for _,d in b):+.2f}, for .6 ≤ ξ ≤ 1.4 that of x_t − x̃_t differs from 16x_p − 2 by {min(d for _,d in a):+.2f} to {max(d for _,d in a):+.2f}. "
     f"The exponent of x_t − x̃_t decreases {'monotonically ' if mono else ''}towards the Potts end, where the coupling is nearly marginal, and stays above 16x_p − 2 because γ² reduces g (Section 4.2). The much faster decay of x_plaq − x̃_plaq near the Potts end is that of Ṽ, also changed by γ² (Section 4.3). At ξ = 3.4 the marginal coupling separates x_t = {q['t']['val'][-1][1]:.3f} and x̃_t = {q['t']['val'][-1][2]:.3f} (N = {q['t']['val'][-1][0]}) by {100*(q['t']['val'][-1][1]-q['t']['val'][-1][2])/(q['t']['val'][-1][1]+q['t']['val'][-1][2])*2:.0f} %; 4x_p = {4*tot(3.4,'xp')[0]:.3f} lies between them.")
def dualtext(): q={r['xi']:r for r in J('check_pairs')}[3.4]; e,w=q['pl']['exp'][-1],q['w'][1]; return f"At ξ = 3.4 the local exponent of x_plaq − x̃_plaq is {e:.2f}, against 1/x_p − 2 = {w:.2f} (Section 3). The calculated function alone has the local exponent {q['dual']:.2f} there, i.e. it explains {100*(w-q['dual'])/(w-e):.0f} % of the difference; the rest is supplied by the free polynomial in γ². So the size dependence of this term near the Potts end is fitted, not predicted. It hardly matters for x_t/4x_p (fit without the partner of x_plaq: T8)."
def seven():
    rows=[]
    for x in XI:
        r=REC[x][P7+'ref']; a=REC[x].get('partners AT'); f=lambda k:pm(*tot7(x,k)) if have7(x,k) else '–'; d=' †' if r.get('run') else ''
        rows.append((x,f('rt')+d,f('rtb')+(d if have7(x,'rtb') else ''),f('mt')+(d if have7(x,'mt') else ''),f('ht'),f('rp'),f('rplb'),f('rpb'),f('xs'),f('c'),f"{r['chi']:.0f}/{r['n']}{star(r)}",(pm(*a['rt'])+star(a)) if a else '–'))
    return tab(('ξ','x_t/4x_p','x̃_t/4x_p','mean of the two','half difference','4x_p·x_plaq','4x_p·x̃_plaq','x̃_p/x_p','x_σ','c','χ²/data','partners at AT values: x_t/4x_p'),rows)
PV=(('ref','reference'),('partners of x_t, x_plaq free','x̃_t, x̃_plaq with their own'),('partner of x_p free','x̃_p with its own'),(P7+'ref','all three with their own'),('no partners','no partner levels'))
def partnererr():
    """posterior errors of x_t/4x_p and of T_c for different assumptions about the partner levels"""
    return tab(('ξ',)+tuple(n for _,n in PV),[(x,*[(f"{1e4*REC[x][k]['rt'][1]:.2g}; {1e6*REC[x][k]['dTc']:.2g}"+star(REC[x][k])) if REC[x].get(k) else '–' for k,_ in PV]) for x in XI if x in (.001,.02,.15,.4,1.,1.8,2.2,2.6,3.,3.4)])
def seventext():
    d=[((tot7(x,k)[0]-t)/tot7(x,k)[1],x,n) for x in XI for n,k,t in P7Q if have7(x,k)]; w=max(d,key=lambda t:abs(t[0])); ra=[tot7(x,'rt')[1]/tot(x,'rt')[1] for x in XI]; dl=[REC[x]['ref']['ev']-REC[x][P7+'ref']['ev'] for x in XI]; pa=[REC[x]['partners AT']['ev']-REC[x]['ref']['ev'] for x in XI if REC[x].get('partners AT')]
    return (f"(All errors are total errors, with the same variations as in Section 5.3, except in the last column (posterior error). x̃_t is not used for ξ ≤ .1.) No significant deviation appears: of the {len(d)} numbers {sum(abs(t[0])>1 for t in d)} deviate by more than one error and {sum(abs(t[0])>2 for t in d)} by more than two; the largest deviation is {w[0]:+.1f} ({w[2]}, ξ = {w[1]:g}). The errors of x_t/4x_p are {min(ra):.1f}–{max(ra):.1f} times those of the reference, at all fugacities and not only near the Potts end. "
     f"The evidence prefers the common deviation to seven free ones by {min(dl):.0f} to {max(dl):.0f} units of ln E (prior ±.3 for each deviation); against the version with the partners at their AT values the difference is {min(pa):+.1f} to {max(pa):+.1f}.")
def partnertext():
    E=lambda x,k:REC[x][k]['rt'][1]; X=[x for x in XI if x>.1]; a=[REC[x]['partner of x_p free']['dTc']/REC[x]['ref']['dTc'] for x in X]; b=[E(x,'partners of x_t, x_plaq free')/E(x,'ref') for x in X]; c=[E(x,'partner of x_p free')/E(x,'ref') for x in X]; g=[1-E(x,P7+'ref')/E(x,'no partners') for x in X]; rm=[tot7(x,'rm') for x in X]; q=[v[1]/tot(x,'rt')[1] for v,x in zip(rm,X)]; m=max(((v[0]-1)/v[1],x) for v,x in zip(rm,X)); m=max(((abs(v[0]-1)/v[1],(v[0]-1)/v[1],x) for v,x in zip(rm,X)))
    return (f"The decisive assumption is x̃_p = x_p. For ξ ≥ .15 the error of x_t/4x_p is {min(c):.1f}–{max(c):.1f} times larger than in the reference if x̃_p has a deviation of its own, and only {min(b):.1f}–{max(b):.1f} times larger if x̃_t and x̃_plaq have. The reason is T_c: when T changes, x_p and x̃_p move in opposite directions, so their equality fixes T_c; without it the error of T_c is {min(a):.1f}–{max(a):.0f} times larger. With seven free deviations the partner levels improve x_t/4x_p by {100*min(g):.0f}–{100*max(g):.0f} % compared with fits without them. "
     f"\n\n*Ratio of the pair means.* In (x_t + x̃_t)/4(x_p + x̃_p) both the first-order shift ±g/√2 and the effect of an error of T_c cancel. It is 1 on the AT line and is obtained from the fits with seven free deviations, i.e. without the assumption that a level and its partner have equal dimensions. Its values are in the last column of the second table of Section 1 (ξ ≥ .15): the errors are {min(q):.1f}–{max(q):.1f} times those of the reference, the largest deviation from 1 is {m[1]:+.1f} errors (ξ = {m[2]:g}). Section 3 extrapolates the pair means directly from the levels, without a fit (suggested by an extrapolation in `reviews/review_M3.md`). **Without equal dimensions of level and partner the precise statement is therefore one about the pair means; that x_t/4x_p itself has this precision needs x̃_p = x_p and equal deviations of x_t and x̃_t.** "+splittext()+seven2text())
def splitnum(shape='run'):
    """change of the first-order splitting of x_t, partner by 20 %: shift of the ratio of the pair means in quoted errors, change of chi2 (smaller and larger of the two signs), shift of x_t/4x_p in quoted errors.  shape 'run': running g(l), 'pow': pure power with the exponent w(20)"""
    o={}
    for r in J('check_split'):
        v=[q for q in r['runs'] if q and q['shape']==shape]
        if v: assert len(v)==2 and all(q['conv'] for q in v); o[r['xi']]=(max(abs(q['dm']) for q in v)/tot7(r['xi'],'rm')[1],min(q['dchi'] for q in v),max(q['dchi'] for q in v),max(abs(q['dt']) for q in v)/tot7(r['xi'],'rt')[1])
    return o
def splittext():
    o=splitnum(); u=splitnum('pow'); hi=[x for x in sorted(o) if 3.<=x<=3.4]; lo=[x for x in sorted(o) if x<=2.6]; return (f"The pair means are not free of AT input either, except at level 1 and in Section 3: the fits contain the AT form of the splitting of a pair, x_t − x̃_t = √2g + … . If its first-order term in x̃_t alone, g(ℓ)/√2 with the running coupling of the fit, is changed by ±20 % (`checks7.py split`, T20b; pointed out in `reviews/review_M3b.md`), the ratio of the pair means at ξ = {', '.join(f'{x:g}' for x in hi)} moves by {', '.join(f'{o[x][0]:.1f}' for x in hi)} quoted errors, while χ² changes by at most {max(o[x][2] for x in hi):.1f}. (A change that decays more slowly, as the pure power ℓ^(−w(20)), shifts it by {', '.join(f'{u[x][0]:.1f}' for x in hi)} errors, with changes of χ² up to {max(u[x][2] for x in hi):.1f}.) At ξ = {lo[0]:g}–{lo[-1]:g} χ² rises by at least {min(min(o[x][1],u[x][1]) for x in lo):.0f} in both cases, so there the data themselves fix the splitting. (x_t/4x_p itself, with seven free deviations, moves by at most {max(max(o[x][3],u[x][3]) for x in hi):.1f} of its errors at ξ ≥ 3.)")
def splittab():
    r_=[(r['xi'],{'run':'g(ℓ)','pow':'power'}[n],*[t for q in r['runs'] if q and q['shape']==n for t in (f"{q['dm']:+.1e}",f"{q['dt']:+.1e}",f"{q['dchi']:+.1f}{'' if q['conv'] else '*'}")],f"{tot7(r['xi'],'rm')[1]:.1e}") for r in J('check_split') if r['runs'] for n in ('run','pow')]; return tab(('ξ','shape','+20 %: shift of the pair means','shift of x_t/4x_p','change of χ²','−20 %: shift of the pair means','shift of x_t/4x_p','change of χ²','quoted error of the pair means'),r_)
def partnershort():
    X=[x for x in XI if x>=2.2]; return f"**Partner levels.** All three levels of input use that a level and its partner have the same dimension (level 1) or the same deviation from the AT value, with x̃_p = x_p (levels 2 and 3). This is part of the AT description, not an independent fact, and it matters at every ξ: compare the two tables above. The decisive part is x̃_p = x_p, which fixes T_c (Section 5.6). The ratio of the pair means, (x_t + x̃_t)/4(x_p + x̃_p), does not need equal dimensions, only the AT form of the splitting of a pair (Section 5.6), and has errors of {ranges()['RNG8']} for .15 ≤ ξ ≤ 1.8 and {ranges()['RNP8']} for 3.0 ≤ ξ ≤ 3.4. The relations x̃_p = x_p, x̃_t = 4x_p, 4x_p·x̃_plaq = 1 themselves are satisfied within the errors of the fits with seven free deviations (Section 5.6)."
def seventab():
    rows=[]; k=[n for n in names() if n not in SUB+CON]
    for n in k:
        c=[]
        for x in XI:
            o=REC[x]; r=o.get(P7+n); r0=o[P7+'ref']; c.append('–' if not r else (f"0({r['rt'][1]/1e-4:.0f})" if n=='ref' else f"{(r['rt'][0]-r0['rt'][0])/1e-4:+.0f}({r['rt'][1]/1e-4:.0f}){'' if r['conv'] else '*'}{'' if r['chi']/r['n']<2 else '!'}"))
        rows.append([{'ref':'seven free'}.get(n,n)]+c)
    return tab(('variation',)+tuple(f'ξ={x}' for x in XI),rows)
def b21tab():
    o=b24()['pred7']['rows']; rows=[]
    for x in XI: t={q[3]:q for q in o if q[0]==x}; rows.append((x,*[(f"{t[k][4]:+.1f} [{t[k][5]*1e7:+.1f}; {t[k][7]*1e7:+.0f}] ({t[k][6]*1e7:.0f})" if k in t else '–') for k in ('pb','tb','plb')]))
    return tab(('ξ','x̃_p','x̃_t','x̃_plaq'),rows)
def b21():
    o=b24()['pred7']; r=o['rows']; rm=lambda v:math.sqrt(sum(t*t for t in v)/len(v)); w=max(r,key=lambda q:abs(q[4])); md=lambda v:sorted(abs(t) for t in v)[len(v)//2]; return o,r,rm,w,md
def blind21text():
    o,r,rm,w,md=b21(); return (f"*Partner levels with N = 21.* The spectra with odd N were computed up to N = 19 first. The reference fits to all data available then were used to predict the partner levels at N = 21 at all {len({q[0] for q in r})} fugacities computed until then; the file was stored at {o['time'][11:16]} UTC, before the first spectrum with N = 21 was computed (`predict7.py`, `data/blind/pred7.json`, T21). The {len(r)} numbers are predicted with errors of {num(min(q[6] for q in r))} to {num(max(q[6] for q in r))}. (data − prediction)/error has root mean square {rm([q[4] for q in r]):.2f}; {sum(abs(q[4])>1 for q in r)} exceed 1, {sum(abs(q[4])>2 for q in r)} exceed 2; the largest is {w[4]:+.1f} ({KN[w[3]]}, ξ = {w[0]:g}). (Here the error is the stored posterior error of the prediction. If the assumed error of the data, 3·10⁻⁷, is added, as was done in `log.md`, the root mean square is {b21sd(r)[0]:.2f} and the two largest are {b21sd(r)[1][0]:+.1f} and {b21sd(r)[1][1]:+.1f}.) "
     f"By level: {', '.join(f'{KN[k]} {rm([q[4] for q in r if q[3]==k]):.2f}' for k in ('pb','tb','plb'))}. The median difference is {num(md([q[5] for q in r]))}, that of a polynomial in 1/N through N = 9–19 {num(md([q[7] for q in r]))}. {b21verdict(md([q[5] for q in r]),md([q[7] for q in r]))}{b21miss(r)}")
def b21verdict(t,p):
    if t<.5*p: return "For these levels the theory predicts new data better than an extrapolation without theory."
    return "So an extrapolation without theory does about as well here: the agreement shows that the new spectra, the old ones and the fits are consistent and that the predicted errors are not too small, but it does not test the theory beyond that."
def b21miss(r,lim=2.):
    """levels missed by more than lim predicted errors, and what removes the misfit"""
    m=sorted([q for q in r if abs(q[4])>lim],key=lambda q:q[0])
    if not m: return ''
    X=sorted({q[0] for q in m}); c=lambda n:', '.join(f"{REC[x][n]['chi']:.0f}" for x in X); d=max(abs(REC[x][n][k][0]-REC[x]['ref'][k][0]) for x in X for n in ('s1','l0 x 1.25') for k in ('rt','rp'))
    return f" *Missed:* {', '.join(f'{KN[q[3]]} at ξ = {q[0]:g} ({q[4]:+.1f} errors, {q[5]*1e7:+.0f}·10⁻⁷)' for q in m)}. The residuals of x_plaq and x̃_plaq there are one smooth function of N for even and odd N, i.e. the misfit is in the common corrections, not in the relation between the two levels; it is caused by the prior widths of the ℓ^{{−n}} terms, which are slightly too narrow for this level. If they are widened (s = 1 or l₀ × 1.25, two of the variations of Section 5.3) χ² at ξ = {', '.join(f'{x:g}' for x in X)} falls from {c('ref')} to {c('s1')} and {c('l0 x 1.25')}, and x_t/4x_p and 4x_p·x_plaq change by at most {num(d)}. The error budget contains these shifts. The reference was not changed after this comparison."
def b21sd(r):
    """pulls when the assumed error of the data, 3e-7 in the dimension, is added to the stored posterior error of the prediction"""
    p=[(q[4]*q[6]/math.hypot(q[6],3e-7),q) for q in r]; return math.sqrt(sum(a*a for a,_ in p)/len(p)),sorted((a for a,_ in p),key=lambda a:-abs(a))[:2]
def hist21(): o,r,rm,w,md=b21(); return f"The predictions for the partner levels with N = 21 (Section 5.5) were stored at {o['time'][11:16]} UTC, after all changes of item 16 and before these spectra were computed. Result: root mean square {rm([q[4] for q in r]):.2f} of the predicted error, largest deviation {w[4]:+.1f} ({KN[w[3]]}, ξ = {w[0]:g}; {sum(abs(q[4])>2 for q in r)} of {len(r)} above 2, all in the same level and region; cause: prior widths of the ℓ^{{−n}} terms, Section 5.5). Neither the theory nor the reference fit was changed afterwards."
if __name__=='__main__':
    T=texts(); miss=[]
    def rep(m):
        k=m[1]
        if k not in T: miss.append(k); return m[0]
        return str(T[k])
    for f in ('history','solution'): s=re.sub(r'\{\{(\w+)\}\}',rep,open(os.path.join(HERE,f'{f}.tmpl.md')).read()); assert not miss,miss; s=zeros(s); open(os.path.join(OUT,f'{f}.md'),'w').write(s)
    t=['# Tables belonging to solution.md','Generated by `code/build_solution.py` from `data/record7/`. Numbers in parentheses are errors of the last digits. `*`: the fit did not converge; `!`: χ²/data ≥ 2 (both are excluded from the error budget of the reference fits and listed as such).',
       '## T1. Raw values at T_c, largest sizes, no extrapolation','x_t at ξ ≤ .1: lowest level plus the shift S of Section 4.3 (T23).',raw(),'## T2. Fits with correction exponents only (level 1)','Free amplitude for every exponent, level and geometry, and two universal couplings U (T T̄) and B (T²+T̄²); error = posterior and spread over all prior scales with comparable evidence, ℓ ≥ 11 and ℓ ≥ 14, and shifts of x_p in the exponents.',light(),
       '## T3. Low-parameter fits, deviations free (level 2)','Rows without “+”: computed terms only. “+”: with the lowest omitted terms free (Section 5.2). “S1”, “S2”, “S3” (ξ ≤ .1): shift S from the two-level model fitted to the temperature derivatives too, with a c^1.5 term and the derivatives, with M quadratic in ln ℓ. “7”: seven free deviations. The assumed error of the data is the rms residual × √(n/(n−p)).',minfree(),'## T4. Low-parameter fits with all AT relations imposed','Root mean square residuals of all levels (and by level for ℓ ≥ 17); “+”: with the lowest omitted terms free.',minimal(),
       '## T5. Reference fits: running couplings at ℓ = 20',couplings(),'## T6. Error budget of the reference fits','posterior error ⊕ largest shift among the variations (name of the variation).',budgets(),'## T7. All variations of the reference fit','Shift with respect to the reference, posterior error of the variation in parentheses.',
       var('rt',1e-4,'x_t/4x_p, unit 1e-4'),var('xs',1e-5,'x_σ, unit 1e-5'),var('c',1e-4,'c, unit 1e-4'),var('rp',1e-4,'4x_p·x_plaq, unit 1e-4'),chi2s(),'## T8. Data subsets','pull = (subset − reference)/√(err² − err_ref²). †: the flow of this fit runs away, the ratio x_t/4x_p is formed with x_p(20).',subsets(),
       '## T9. Wrong theories, all free amplitudes kept: χ²',wrong(),'## T10. Wrong theories and wrong relations in the low-parameter fit with the lowest omitted terms (all relations imposed, ℓ ≥ 16): rms residual',wrongmin(),'### T10b. The computed γ²g terms and the computed γ⁴g term of x_t multiplied by a factor','rms residual and free γ⁶ amplitude of the energy level (diagonal geometry); all relations imposed, lowest omitted terms free.',e3tab(),'### T10c. The computed γ⁴g coefficient of x_t in the reference fits','E5 − E3²/√2 multiplied by a factor, prior width of the remainder unchanged (ξ ≥ 2.2; posterior errors).',e5tab(),
       '## T11. Injected violations','Shift of the result in units of its quoted error, in parentheses the rise of χ², for the signs + / − of the violation; bold: neither χ² (rise < 9) nor the result (shift < 3 quoted errors) shows it; `*`: fit not converged. x_σ, c, x_t/4x_p, 4x_p·x_plaq are the results that are compared; for x̃_p: x_t/4x_p. “seven free deviations”: the fit of Section 5.6.',injectall(),'## T12. Thermal exponent from temperature derivatives',slopes(),'## T13. End point of the critical line (AT relations imposed)',endpoint(),'## T14. Point-by-point comparison with arXiv:2401.14830','μ₁: caption of their Fig. 11. The other CTMRG values are read from the vector graphics of the figures in the arXiv source (`code/epsdata.py`; T_c to ±.0001); “–”: not shown in the figures.',compare(),'## T15. Evidence for the prior widths of the reference fits',f'Sum over the {len(XI)} fugacities.',evidence(),'## T16. Size of the omitted terms in the reference fits',natural(),'## T17. Prediction of the sizes N = 22, L = 22, 24 and N = 21 (partner levels) from N, L ≤ 20','(data − prediction)/error for the reference fit (ℓ ≥ 16); in brackets the difference in 10⁻⁷, for the reference fit and for a polynomial in 1/size through the last six sizes ≤ 20.',ghosttab(),'## T18. Rows L = 24: predictions stored before the spectra were computed','(data − prediction)/error; in brackets the difference in 10⁻⁷, for the prediction and for a polynomial in 1/L through the last six sizes ≤ 20. (x_t at ξ ≤ .1: the distance to the next level at L = 24 was not known, no prediction. At ξ = 3.0 the spectrum had been finished four minutes before the prediction of version 6 was stored, but had not been looked at; the spectra at ξ = 3.2 and 3.4 had been compared with the first prediction, and there is no second one.)',blind24tab(),'## T19. Levels and partner levels at T_c, no fit','Energies e = x − c/12 in units 2π/ℓ (plus 1/12). Even N: interpolated in 1/N² through six sizes; f∞ from six sizes.',pairsall(),'## T20. Reference fit with seven free deviations: x_t/4x_p in all variations','Shift with respect to this version of the reference, posterior error of the variation in parentheses; unit 1e-4. (The table of all seven deviations is in Section 5.6.)',seventab(),'### T20b. Splitting of x_t and its partner changed by 20 %','`checks7.py split`, seven free deviations, ξ ≥ .8: ±.2·f(ℓ)/√2 added to x̃_t only (Section 5.6). f = g(ℓ): running coupling of the reference fit; power: f = g(20)·(ℓ/20)^(−w(20)).',splittab(),'## T21. Partner levels with N = 21: predictions stored before the spectra were computed','(data − prediction)/error; in brackets the difference in 10⁻⁷ (units of the scaling dimension) for the prediction and for a polynomial in 1/N through N = 9–19; in parentheses the predicted error in 10⁻⁷.',b21tab(),'## T22. Levels of dimension 5/8 in the sector with odd N, K = π + π/N','Section 5.7. x = (N/π)(N f∞ − ln|q|) + 1/12; calculated without a new parameter. I = N(φ/π − 1/2), φ = modulus of the phase of q relative to e^{iK/2}; first order in γ and g₁₂ (with the factor of T T̄).',twistall(),'## T23. Energy level and marginal-operator level near the close-packed end','Section 4.3, `twolevel7.py`. E₁ < E₂: the two lowest levels of the sector (diagonal: K = 0, P = +1, q > 0; row: second and third gap of K = 0, Λ > 0), in units of the scaling dimension at T_c. cos ψ = δ/(E₂ − E₁). S with total error. Last columns: (dE₁/dT − dE₂/dT)/(dx_p/dT), measured, and a cos ψ − c sin ψ with slowly varying a, c. At ξ = .1 M is extrapolated.',twoall(),'## T24. Test without a fit: temperature T_× where x_p equals its partner level, and pair means','Section 3, `crossing7.py`. Even-N levels interpolated to odd N; partner levels x̃ + energies relative to the interpolated ground state of the same N. T_c: reference fit. x_t at ξ ≤ .1 contains the shift S of Section 4.3.',nofitall()]
    open(os.path.join(OUT,'tables.md'),'w').write(zeros('\n\n'.join(t)+'\n')); print('written',OUT,len(s),sum(map(len,t)))
