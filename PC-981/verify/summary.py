"""Prints the facts F1-F22 of proof.md (Part II, section 2.5) from the results in the given directory and re-tests the inequalities on which the theorems rest (F8 is only printed; its bounds are applied inside fate.py).  Takes a few seconds; it does
not repeat the computations (for that see run_pipeline.sh, run_fate_data.sh).  Upper bounds are printed rounded up, lower bounds rounded down.   usage: summary.py <data directory>"""
import sys,os,json,pickle,numpy as np
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR
from flint import arb,ctx
ctx.prec=300; D=sys.argv[1]; J=lambda f:json.load(open(os.path.join(D,f))); fails=[]
def line(n,ok,t):
    if not ok: fails.append(n)
    print('%-4s %-5s %s'%(n,'ok' if ok else 'FAIL',t))
def up(v,n,mode=ROUND_CEILING): return format(Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-n),mode),'f')
def dn(v,n): return up(v,n,ROUND_FLOOR)
def ue(v,n):
    d=Decimal(repr(float(v))); e=d.adjusted(); q=d.scaleb(-e).quantize(Decimal(1).scaleb(-n),ROUND_CEILING)
    if q>=10: q,e=(q/10).quantize(Decimal(1).scaleb(-n)),e+1
    return '%se%+03d'%(q,e)
def has(*f): return all(os.path.exists(os.path.join(D,x)) for x in f)
r=J('residual.json'); line('F1',r['eps_residual']<=2.03e-80,'residual of the approximate DSS solution <= %s'%ue(r['eps_residual'],2))
b=J('background_cert.json'); n=b['norm_D1']; line('F2',all(np.isfinite(float(v)) for v in n.values()),'sup norms of the background functions on D1, |Im S|<=1/2: '+' '.join('%s %s'%(k,up(v,2)) for k,v in list(n.items())[:10]))
e=np.load(os.path.join(D,'evolve.npz')); ex=J('existence.json'); s=J('spectrum.json'); lnG=float(e['exponent_plus']); line('F3',float(e['exponent'])<=8.932 and ex['Gamma']<=2.25e5,'growth exponent <= %s, sup/inf of the weight <= %s, Gamma=%s'%(up(e['exponent'],4),up(float(e['om_sup'])/float(e['om_inf']),2),ue(ex['Gamma'],2)))
line('F4',float(e['eps'])<=3.54e-6 and e['Sa'].shape[1]==360,'|S_B-S_a| <= %s, N_c=%d'%(ue(e['eps'],2),e['Sa'].shape[1]))
line('F5',s['certified'] and s['count']==4 and s['eps']*s['sup_resolvent']<1 and s['r']==.5 and all(c[1] is not None for c in s['enclosures']),'eigenvalues outside |z|=1/2: %d; eps*sup|(z-S_a)^-1| <= %s; eigenvalues %s'%(s['count'],ue(s['eps']*s['sup_resolvent'],2),' '.join('%.7f(+-%s)'%(c[0],ue(c[1]+1e-7,1)) for c in s['enclosures'])))
q=s['bordered']; line('F6',q['E1']<=261.4 and q['d1']<=12.99,'bordered operator: |E|<=%s|g|, |d|<=%s|g|'%(up(q['E1'],1),up(q['d1'],2)))
line('F7',ex['crit']<1 and 2*ex['K2']*ex['eps']<ex['R']/2 and ex['product']<1 and abs(2*ex['L']*ex['K2']**2*ex['eps']/ex['crit']-1)<1e-2,'2 L K2^2 eps <= %s; |y_*-y_a|<=%s; |S_*-S_B| R\' <= %s; T = %s'%(ue(ex['crit'],1),ue(ex['dist_y'],1),ue(ex['product'],1),ex['T']))
if has('spectrum_inner.json'):
    v=J('spectrum_inner.json'); z=v['r']; Rb=v['sup_resolvent']/(1-v['eps']*v['sup_resolvent']); Rp=1/z+ex['Gamma']/z**2+ex['Gamma']**2*Rb/z**2; m,d=v['enclosures'][4]; T0=1.7227262011139107; L0=4.606703665248051; line('F22',v['certified'] and v['count']==5 and z==.15 and v['eps']*v['sup_resolvent']<1 and Rp*ex['dS']<1 and d is not None and abs(m-.2141)+d<.0035 and v['eps']==s['eps'],'eigenvalues outside |z|=0.15: %d; eps*sup|(z-S_a)^-1| <= %s; |S_*-S_B| R\' <= %s; mu_2 = %.4f(+-%s), alpha_2 in [%s,%s], beta in [%s,%s]'%(v['count'],up(v['eps']*v['sup_resolvent'],3),ue(Rp*ex['dS'],1),m,up(d+abs(m-round(m,4)),4),dn(-np.log(m+d)/T0,4),up(-np.log(m-d)/T0,4),dn(-np.log(m+d)/L0,4),up(-np.log(m-d)/L0,4)))
if has('manifold_A_res.json','manifold_Nneg_res.json','manifold_Npos_res.json','correction.json'):
    t=[]
    for f in('A','Nneg','Npos'): v=[x for x in J('manifold_%s_res.json'%f).values() if isinstance(x,dict)]; t.append('%s (%d boxes) %s'%(f,len(v),' '.join(ue(max(x[k] for x in v),1) for k in('eps_q','eps_H','eps_z'))))
    c=J('correction.json'); print('%-4s %-5s %s'%('F8','info','printed only, not re-tested here (fate.py reads these residual bounds and uses them in F10): residuals (q,H,H_eta): '+'; '.join(t)+'; orders 0,1: %s'%' '.join(ue(x,1) for x in c['corr'])))
if has('correction.json'):
    c=J('correction.json'); lam,T=arb(c['lam']),arb(ex['T']); g=T/lam.log(); line('F9',g.overlaps(arb(c['gamma'])) and abs(lam.mid()-arb(s['enclosures'][0][0])*-1)<arb(s['enclosures'][0][1]),'lambda_1 = %s; ln lambda_1 = %s; gamma = %s'%(lam.str(26),lam.log().str(26),g.str(26)))
def cover(R): R=sorted(R,key=lambda v:v['lo']); return abs(R[0]['lo'])<1e-15 and abs(R[-1]['hi']-1)<1e-12 and all(abs(u['hi']-v['lo'])<1e-15 for u,v in zip(R,R[1:]))
past=False; pt='fate_past_16_400.npz missing'
if has('fate_past_16_400.npz'): i=json.loads(str(np.load(os.path.join(D,'fate_past_16_400.npz'))['info'])); past=i['check']<1 and i['log_theta']<i['two_log_lambda']; pt='majorant growth <= e^%s < lambda_1^2=e^%s.., condition (8.7): %s<1'%(up(i['log_theta'],4),dn(i['two_log_lambda'],4),up(i['check'],4))
if has('fate_neg.pkl'):
    R=pickle.load(open(os.path.join(D,'fate_neg.pkl'),'rb'))['res']; line('F10-',past and cover(R) and all(v['ok'] for v in R),pt+'; side A<0: %d S0-cells, errors at |A|=A1 %s, on the last cone %s'%(len(R),' '.join(ue(x,1) for x in np.max([v['WA'] for v in R],0)),' '.join(ue(x,1) for x in np.max([v['log'][-1][1:] for v in R],0))))
    E=[(v,u) for v in R for u in v['ends']]; ok=all(u[2] and u[3]['tz']<=u[3]['tau'] and (1+u[3]['F1']**2)*u[3]['y0']<1 and u[3]['v1']<=3200/1.05 for v,u in E) and all(abs(v['ends'][0][0]-v['lo'])<1e-12 and abs(v['ends'][-1][1]-v['hi'])<1e-12 for v in R); line('F11',ok,'trapped sphere (Lemma 8.2) on %d S0-cells; tz/tau<=%s, tau<=%s, (1+F1^2)y0<=%s'%(len(E),up(max(u[3]['tz']/u[3]['tau'] for v,u in E),3),up(max(u[3]['tau'] for v,u in E)-1e-12,2),up(max((1+u[3]['F1']**2)*u[3]['y0'] for v,u in E),3)))
if has('fate_pos.pkl'): R=pickle.load(open(os.path.join(D,'fate_pos.pkl'),'rb'))['res']; line('F10+',past and cover(R) and all(v['ok'] for v in R) and all(abs(v['t_end']/2/np.pi-1.6)<1e-9 for v in R),'side A>0: %d S0-cells up to t=1.6*2pi, errors at |A|=A1 %s, on the last cone %s; 2m/r<1 on the last cone'%(len(R),' '.join(ue(x,1) for x in np.max([v['WA'] for v in R],0)),' '.join(ue(x,1) for x in np.max([v['log'][-1][1:] for v in R],0))))
for n,f in(('F12','exterior_start.json'),('F13','exterior_pos.json')):
    if has(f): o=J(f); nu=o['nu']; line(n,o['ok'] and nu*nu<1/6 and o['old'][0]<=nu and o['old'][1]<=nu and o['old'][2]<=nu*nu and max(o['sup'][2],nu*nu)<.5,'outside label b: r|h_r|<=%s, |Psi|<=%s, 2m/r<=%s at all times; rays older than %d half echoes %s %s %s; nu=%.2f'%(up(max(o['sup'][0],nu),3),up(max(o['sup'][1],nu),3),up(max(o['sup'][2],nu*nu),3),o['ages'],*[up(x,3) for x in o['old']],nu))
if has('dispersal.json'): o=J('dispersal.json'); line('F14',o['ok'] and o['lhs']<o['Nm'] and o['second']<1,'last cone: sup (r+L0)|h_r| <= %s (L0=%.2f r_b); closing condition %s<%.4f, second weight %s<1'%(up(o['N0'],4),o['kappa'],up(o['lhs'],4),o['Nm'],up(o['second'],3)))
if has('peak.json'): o=J('peak.json'); line('F15',o['ok'] and o['ratio']>1,'max|h_r(u,0)| before the last cone >= %s, afterwards <= %s'%(dn(o['peak'],2),up(o['later'],2)))
if has('transversality.json'): o=J('transversality.json'); v=arb(o['h_* (amplitude of the scalar field)']); line('F16',bool(v<-2.28),'Dd(h_*)h_* = %s'%v.str(8))
if has('modulation.json'): o=J('modulation.json'); lo,hi=max(o['lower']),min(o['upper']); line('F17',o['ok'] and len(o['k'])==256 and lo-hi>.091,'modulation of the mass law: max-min >= %s'%dn(lo-hi,4))
if has('modulation_peak.json'): o=J('modulation_peak.json'); (a,b),(c,d)=o['enclosures']; line('F18',o['ok'] and a-d>.25,'modulation of the peak curvature law: enclosures [%s,%s] (k=%d), [%s,%s] (k=%d): max-min >= %s'%(dn(a,4),up(b,4),o['k'][0],dn(c,4),up(d,4),o['k'][1],dn(a-d,4)))
if has('mts_radius.json'):
    o=J('mts_radius.json'); C=sorted(o['cells'],key=lambda t:t[1]); fl=lambda x:np.floor(x*1e4)/1e4; ok=abs(C[0][1])<1e-15 and abs(C[-1][2]-1)<1e-12 and all(abs(u[2]-v[1])<1e-12 for u,v in zip(C,C[1:])) and o['rho0']==min(c[0] for c in C) and o['rhoN']==min(c[6] for c in C) and all(c[4]<=1.05 for c in C); line('F19',ok and o['rho0']>=.2644 and o['rhoN']>=.2274,'marginally trapped sphere on a ray v1<=b: radius >= %.4f r_b(u0), on N >= %.4f r_b(u0) (%d S0-cells)'%(fl(o['rho0']),fl(o['rhoN']),len(C)))
if has('tail_start.json','tail_orbit.json'):
    a,o=J('tail_start.json'),J('tail_orbit.json'); w=np.maximum(a['old'],o['old']); line('F20',a['ages']==o['ages']==4 and o['cells']==1024 and w[0]<=w[1] and w[1]**2<=w[2] and 3*w[1]*w[2]<w[0]*(1-3*w[2]) and o['lmin']>5.4 and max(o['sup'][1:])<.5,'tail: rays older than 4 half echoes |n|<=%s, |Psi|<=%s, 2m/r<=%s; all rays, A<0, up to the cone t=0: %s, %s, %s; envelopes on the cone t=0 up to l=%s'%(*[up(x,5) for x in w],*[up(x,4) for x in o['sup']],dn(o['lmin'],2)))
if has('final_mass.json','tail_start.json','tail_orbit.json','mts_radius.json','exterior_start.json'):
    c=J('final_mass.json'); x=J('exterior_start.json')['old']; w=np.maximum(J('tail_start.json')['old'],J('tail_orbit.json')['old']); e=np.array(J('tail_orbit.json')['env']); i=int(round(c['lR']/J('tail_orbit.json')['dl']))
    ok=c['ok'] and c['mu1']<c['mu'] and c['d1_new']<c['d1'] and c['lhs']<c['N'] and c['b1']<=c['be'] and min(c['D1'],c['D2'])>0 and c['I2']<1 and c['hom']<1 and c['Finf']*c['N0']<c['N'] and max(x[0],x[1],x[2]**.5)<c['N0'] and c['nu1']>=max(w[0],e[0,i:].max()) and c['PsiR']>=e[1,i] and c['mu0']>=e[2,:i+1].max() and c['rho0']==J('mts_radius.json')['rho0'] and c['mu0']<c['mu'] and c['PsiR']<c['d1']
    line('F21',ok,'final mass: far region %s<%.2f, 2m_R<=%s<%.2f, |Psi_R|<=%s<%s, homogeneous condition %s<1: r_MTS<=2M_f<=%s r_MTS'%(up(c['lhs'],4),c['N'],up(c['mu1'],4),c['mu'],up(c['d1_new'],5),dn(c['d1'],5),up(c['hom'],4),up(c['mu1']/J('mts_radius.json')['rhoN'],2)))
miss=[f for f in('spectrum_inner.json','manifold_A_res.json','manifold_Nneg_res.json','manifold_Npos_res.json','correction.json','fate_past_16_400.npz','fate_neg.pkl','fate_pos.pkl','exterior_start.json','exterior_pos.json','dispersal.json','peak.json','transversality.json','modulation.json','modulation_peak.json','mts_radius.json','tail_start.json','tail_orbit.json','final_mass.json') if not has(f)]; print('missing results: %s'%miss if miss else 'all results present'); print('ALL INEQUALITIES HOLD' if not fails and not miss else 'failed: %s'%fails)
