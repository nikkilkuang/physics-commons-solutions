#!/usr/bin/env python3
"""numbers that the texts derive from several tables (ratios, distances in errors, largest values), so that they are not typed by hand -> solution/tables/headline_der.json (placeholders @@N:der.group.key:digits@@).
 w: exponent of the fast terms (headline_w.json); t: likelihood comparison (s1s2.txt); r: ratios of errors and of slow amplitudes, distance of the amplitude needed at d = 5 from the measured ones, prior width translated into alpha; e: form (b2) for the models with evaporation; q: single powers with two higher cubic terms at d = 4 (n2qh output); p: probability of the rule from the synthetic data
 usage: derived.py"""
import json,re,math,os
T='./solution/tables/'; J=lambda n: json.load(open(T+f'headline_{n}.json')); W=J('w'); D={d:J(f'd{d}') for d in (2,3,4,5,6)}; bs=J('bs'); sl=J('slow'); O={}
w={}
for d in (2,3,4,5,6):
    for k,h in (('a','protocol'),('b2','k05_03'),('aq',None),('b2q',None)):
        x=W.get(f'd{d}{k}')
        if not x: continue
        sc=None
        for l in open(T+'wfree.txt'):
            c=[v.strip() for v in l.strip().strip('|').split('|')]
            if c[0]==str(d) and {'(a)':'a','(b2)':'b2','(a) with two higher cubic terms':'aq','(b2) with two higher cubic terms':'b2q'}.get(c[1])==k: m=re.match(r'([.\d]+)\((\d+)\)',c[2]); sc=float(m.group(1)); esc=float(m.group(2))*1e-4
        w[f'low_d{d}{k}']=round((2-2*sc-x['w'])/x['ew'],2); w[f'exp_d{d}{k}']=round(2-2*sc,3); w[f'move_d{d}{k}']=round(abs(x['afree']-sc)/esc,2); w[f'shift_d{d}{k}']=round(x['atied']-sc,4); w[f'up_d{d}{k}']=round(x['atied']+1.645*x['eatied'],4); w[f'dev_d{d}{k}']=round((x['atied']-1/d)/x['eatied'],2)
w['shrel']=max(abs(w[f'shift_d{d}b2'])/D[d]['k05_03']['err'] for d in (4,5)); w['shrel']=round(w['shrel'],2); w['movemax']=max(v for k,v in w.items() if k.startswith('move_')); w['shiftamax']=max(abs(v) for k,v in w.items() if re.fullmatch(r'shift_d[456]a',k)); O['w']=w
t={}
for l in open(T+'s1s2.txt'):
    c=[v.strip() for v in l.strip().strip('|').split('|')]
    if c[0].isdigit(): t['sep'+c[0]]=max(float(v) for v in re.findall(r'\d+\.\d+',c[-1])); t['max'+c[0]]=max(abs(float(v)) for v in re.findall(r'[-+]?\d+\.\d+',' '.join(c[4:7]).replace('(','').replace(')','')))
    if c[0].isdigit(): v_=[float(v) for v in re.findall(r'[-+]?\d+\.\d+',' '.join(c[4:7]).replace('(','').replace(')',''))]; v_=[v for k_,v in enumerate(v_)]; t['lo'+c[0]]=min(v_); t['hi'+c[0]]=max(v_); t['lr'+c[0]]=round(math.exp(max(abs(min(v_)),abs(max(v_)))/2),1)
for l in open(T+'s1s2.txt'): # the same separately for the k^w amplitude with its prior (p) and free (f): cells "prior; free"
    c=[v.strip() for v in l.strip().strip('|').split('|')]
    if c[0].isdigit():
        for x,i in (('p',0),('f',1)): v_=[float(v) for z in c[4:7] for v in re.findall(r'[-+]?\d+\.\d+',z.split(';')[i])]; t[f'lo{c[0]}{x}']=min(v_); t[f'hi{c[0]}{x}']=max(v_); t[f'lr{c[0]}{x}']=round(math.exp(max(abs(min(v_)),abs(max(v_)))/2),1)
        for x,i in (('p',0),('f',1)): v_=float(re.findall(r'[-+]?\d+\.\d+',c[6].split(';')[i])[0]); t[f'wf{c[0]}{x}']=v_; t[f'lrw{c[0]}{x}']=round(math.exp(abs(v_)/2),1) # exponent w left free
t['sep45']=max(t['sep4'],t['sep5']); t['sep456']=max(t['sep45'],t['sep6']); t['max456']=max(t['max4'],t['max5'],t['max6']); t['lr456']=round(math.exp(t['max456']/2),2); t['max45']=max(t['max4'],t['max5']); t['lr45']=round(math.exp(t['max45']/2),2); O['t']=t
PUB={4:.0008,5:.007,6:.008}; r={f'err{d}':round(D[d]['k05_03']['err']/PUB[d],2) for d in PUB}; r.update({f'prsh{d}':round(100*(1-(D[d]['k05_03']['err']/D[d]['k05_free']['err'])**2),1) for d in (4,5,6)}); r.update({'b5_b3':round(bs['d5']['need_pub']/sl['d3']['b'],2),'b5_b4':round(bs['d5']['need_pub']/sl['d4']['b'],2)}); r.update({f'ch{d}{q}{x}':v for d in (4,5,6) for q,k,kl in (('a','protocol','protocol_Lmaxdown'),('b','k05_03','k05_03_Lmaxdown')) if kl in D[d] for x,v in (lambda n,o: (('',round(n['alpha']-o['alpha'],4)),('e',round(max(o['err']**2-n['err']**2,1e-12)**.5,4)),('z',round((n['alpha']-o['alpha'])/max(o['err']**2-n['err']**2,1e-12)**.5,2)),('old',o['alpha']),('eold',o['err'])))(D[d][k],D[d][kl])}); r.update({f'sk{d}':round(abs(sl[f'd{d}']['bS'])/sl[f'd{d}']['ebS'],2) for d in (2,3,4)}); r['b5_lo'],r['b5_hi']=min(r['b5_b3'],r['b5_b4']),max(r['b5_b3'],r['b5_b4']); r['qh4']=round(D[4]['protocol']['alpha']-D[4]['protocol_qh']['alpha'],4); r.update({'db5_b3':round((bs['d5']['need_pub']-sl['d3']['b'])/math.hypot(bs['d5']['eneed_pub'],sl['d3']['eb']),2),'db5_b4':round((bs['d5']['need_pub']-sl['d4']['b'])/math.hypot(bs['d5']['eneed_pub'],sl['d4']['eb']),2)}); r.update({f'pri{d}':round(bs[f'd{d}']['slope']*.3/2**.5,4) for d in (4,5,6)}) # prior width .3 of the slow term translated into alpha (two models, equal weights)
r.update({f'bz{d}':round(abs(sl[f'd{d}']['b'])/sl[f'd{d}']['eb'],2) for d in (2,3,4)}); r.update({f'pz{d}':round(abs(sl[f'd{d}']['bP'])/sl[f'd{d}']['ebP'],2) for d in (2,3,4)}) # slow amplitude from skewness and powers together, and from the powers alone, in errors
for d in (4,5): x_=bs[f'd{d}']; v_=((D[d]['published'][0] if isinstance(D[d].get('published'),list) else {4:.2537,5:.232}[d])-x_['a0'])/3; q_=v_**2-x_['e0']**2-PUB[d]**2; r[f'needb{d}']=round(max(q_,0)**.5/x_['slope'],3) # accuracy of b with which the published value would lie 3 combined errors from the fit if b = 0
r['ab4']=round((D[4]['k05_03_qh']['alpha']-D[4]['protocol_qh']['alpha'])/(D[4]['k05_03_qh']['err']**2-D[4]['protocol_qh']['err']**2)**.5,2) # form (b2) minus form (a), both with the two higher cubic terms, in errors of the difference (nested fits of the same data)
q={}
for l in open(T+'onepw.txt'):
    c=[v.strip() for v in l.strip().strip('|').split('|')]
    if c[0].isdigit(): q.setdefault(int(c[0]),[]).append(float(c[2].split('(')[0]))
r.update({f'mv{d}':round(max(v)-min(v),4) for d,v in q.items()}); r['mv45']=max(r['mv4'],r['mv5']); r['mv23']=max(r['mv2'],r['mv3']) # movement of form (a) between the windows
from scipy.stats import chi2 as X2
mw=J('mw'); ta=J('ta'); ms_=J('ms'); m_={} # choice of modes at d = 4 (src/modesel2.py, src/tallmodes.py): distances in errors
W_={}
for l in open(T+'d4_win.txt'): # distance of the published value from form (a) with free k^w amplitude in all windows (modes of the main fits)
    q_=re.match(r'\| k <= ([0-9.]+) \|[^|]*\| ([0-9.]+)\((\d+)\)',l)
    if q_: W_[float(q_.group(1))]=(.2537-float(q_.group(2)))/math.hypot(float(q_.group(3))*1e-4,.0008)
v=[x['pub'] for k,x in mw.items() if k.endswith('.afree')]+[x for k,x in W_.items() if .5<=k<=.8]; m_['publo'],m_['pubhi']=round(min(v),2),round(max(v),2); m_['pub04'],m_['pub10']=round(W_[.4],2),round(W_[1.],2); v=[mw[f'all{n}k80.{k}']['bz'] for n in (150,1000) for k in ('bc','bcqh')]; m_['bzall_lo'],m_['bzall_hi']=round(min(v),2),round(max(v),2)
if os.path.exists(T+'d5_win.txt'): # the same at d = 5
    v=[(.232-float(a))/math.hypot(float(b)*1e-4,.007) for a,b in re.findall(r'^\| k <= [0-9.]+ \|[^|]*\| ([0-9.]+)\((\d+)\)',open(T+'d5_win.txt').read(),re.M)]; m_['pub5lo'],m_['pub5hi']=round(min(v),2),round(max(v),2)
v=[x['pub'] for k,x in mw.items() if k.endswith('k80.a')]; m_['apublo'],m_['apubhi']=round(min(v),2),round(max(v),2) # published value above form (a) with free k^w amplitude (all windows and modes), above form (a) (k <= .8)
v=[mw['all1000k80.'+k]['dev'] for k in ('b2','b2qh')]; m_['dlo'],m_['dhi']=round(min(v),2),round(max(v),2); v=[mw[f'all{n}k80.{k}']['alpha']+1.645*mw[f'all{n}k80.{k}']['err'] for n in (150,1000) for k in ('b2','b2qh')]; m_['uplo'],m_['uphi']=round(min(v),4),round(max(v),4)
v=[mw['all1000k80.'+k]['bz'] for k in ('bc','bcqh')]; m_['bzlo'],m_['bzhi']=round(min(v),2),round(max(v),2); v=[mw[f'all1000k{k}.b2']['dev'] for k in (60,50)]; m_['wlo'],m_['whi']=round(min(v),2),round(max(v),2); v=[mw[f'main150k{k}.b2']['dev'] for k in (60,50)]; m_['wmlo'],m_['wmhi']=round(min(v),2),round(max(v),2)
for k,x in (('a','n66w150.a'),('b2','n66w150.b2'),('b2qh','n66w150.b2qh'),('all','allw1000.b2'),('allqh','allw1000.b2qh')): m_['p_'+k]=float(f"{X2.sf(ms_[x]['c2'],ms_[x]['nd']):.1e}"); m_['r_'+k]=round(ms_[x]['c2']/ms_[x]['nd'],3)
if os.path.exists(T+'covtest_fin.txt'): # synthetic data with the final design: difference between all modes (n0 = 1000) and the limited selection in the same data set, compared with the real difference
    c=[v.strip() for v in [l for l in open(T+'covtest_fin.txt') if l.startswith('| 1000, 1000 |')][-1].strip().strip('|').split('|')]; m_['c_am'],m_['c_as'],m_['c_bm'],m_['c_bs'],m_['c_p2']=(float(v) for v in c[1:6]); m_['c_real']=round(ms_['allw1000.b2']['alpha']-ms_['n66w150.b2']['alpha'],4); m_['c_z']=round((m_['c_real']-m_['c_bm'])/m_['c_bs'],1); m_['c_realqh']=round(ms_['allw1000.b2qh']['alpha']-ms_['n66w150.b2qh']['alpha'],4)
if os.path.exists(T+'d4_pred96_192.txt'): # measured effective exponent between L = 96 and 192, m = 0 (table of the saved forecasts)
    c=re.search(r'\*\*measured\*\*.*?([0-9.]+)\((\d+)\) \|\s*$',open(T+'d4_pred96_192.txt').read(),re.M); m_['meas192'],m_['emeas192']=float(c.group(1)),int(c.group(2))
if os.path.exists(T+'slowcal_d4.txt'): # calibration of the common slow amplitude with synthetic data (src/slowcal.py): percentages over the rows with b = 0 and b = 0.1
    R_=[[v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+'slowcal_d4.txt') if l.startswith('|')]; h=R_[0]; R_=R_[2:]
    for nm,b_ in (('0',0.0),('1',.1)):
        q_=[r for r in R_ if abs(float(r[1])-b_)<1e-6]
        for key,col in (('g2','> 2'),('l2','< -2'),('g1','b/error > 1')): i=h.index(col); v=[100*float(r[i]) for r in q_]; m_[f'k{key}lo{nm}'],m_[f'k{key}hi{nm}']=min(v),max(v)
        i=[j for j,x in enumerate(h) if x.startswith('>= ')]
        if i: v=[100*float(r[i[0]]) for r in q_]; m_[f'kzlo{nm}'],m_[f'kzhi{nm}']=min(v),max(v); m_['kz']=float(h[i[0]][3:])
    j_=h.index('form (b2): mean deviation'); N_=lambda x: .5*(1+math.erf(x/2**.5)); v=[N_((.25+2*float(r[j_+2])-.2537-float(r[j_].split('(')[0]))/float(r[j_+1])) for r in R_ if abs(float(r[1])-.1)<1e-6]; m_['kPlo'],m_['kPhi']=round(min(v),3),round(max(v),3) # probability of 'consistent' if the published value is right (b = 0.1, close to the amplitude needed), with bias, scatter and error of form (b2) in these synthetic data
    v=[abs(float(r[h.index('form (b2): mean deviation')].split('(')[0])) for r in R_]; m_['kbias']=max(v); i_=h.index('scatter'); v=[float(r[i_])/float(r[i_+1]) for r in R_]; m_['kslo'],m_['kshi']=round(min(v),2),round(max(v),2); w_=[[100*float(x) for x in r[-1].split('/')] for r in R_]; m_['k1lo'],m_['k1hi']=min(x[0] for x in w_),max(x[0] for x in w_); m_['k2lo'],m_['k2hi']=min(x[1] for x in w_),max(x[1] for x in w_)
m_['lr_p']=round(math.exp(abs(ta['p']['free'])/2),1); m_['lr_pt']=round(math.exp(abs(ta['p']['tied'])/2),1); lm_=J('lm'); m_['ch96']=round(math.sqrt(max(lm_['d4L96']['eb']**2-lm_['d4L192']['eb']**2,0)),4) if 'd4L192' in lm_ else None; sj=J('slow'); tj=J('tq4'); m_.update({'dM20':round((sj['d4s20']['alphaM']-.25)/sj['d4s20']['errM'],2),'dM35':round((sj['d4s35']['alphaM']-.25)/sj['d4s35']['errM'],2),'dS20':sj['d4s20']['dev'],'dS35':sj['d4s35']['dev'],'dtq35':round((tj['0.35']['tied']-.25)/tj['0.35']['etied'],2) if tj else None}); m_['a_below']=round((.25-D[4]['protocol']['alpha'])/D[4]['protocol']['err'],2); m_['lr_f']=round(math.exp(abs(ta['f']['free'])/2),1); O['m']=m_
v=[D[d][k]['pub_dev'] for d in (4,5) for k in ('protocol','kw_free')]+[m_['publo']]; r['b0lo'],r['b0hi']=min(v),max(v); q=2*.158/1.158; eq=2*.006/1.158**2; r['kk4']=round((q-D[4]['k05_03']['alpha'])/math.hypot(eq,D[4]['k05_03']['err']),2); r['kk4a']=round((q-D[4]['protocol']['alpha'])/math.hypot(eq,D[4]['protocol']['err']),2); O['r']=r
ev=J('ev'); O['e']={'dev2':round((ev['d2']['b2']-.3869)/math.hypot(ev['d2']['eb2'],.0004),2),'dev3':round((ev['d3']['b2']-.3135)/math.hypot(ev['d3']['eb2'],.0015),2),'dev4':round((ev['d4e5']['b2']-ev['d4e5']['pb2'])/math.hypot(ev['d4e5']['eb2'],ev['d4e5']['epb2']),2)} # distance of form (b2) for the models with evaporation from the known, published or (d = 4) own value without evaporation, in combined errors
p='./data/an/after_d4_n2qh.txt'; q={}
if os.path.exists(p):
    s=open(p).read(); m=re.search(r'kw own [-\d.]+ [\d.]+ [\d.]+ kw common [-\d.]+ ([\d.]+)',s); a=float(re.match(r'a [\d.]+ ([\d.]+)',s).group(1)); q['kw']=round(float(m.group(1))-a,1); q['free']=min(float(v) for v in re.findall(r'diff ([-\d.]+)',s))
O['q']=q; Ph=lambda x: .5*(1+math.erf(x/2**.5)); AL={4:.2537,5:.232}; ROW={4:'k^0.5, +0.1 in both models',5:'k^0.5, +0.3 in both'}; pw=J('pw'); P={}
for d in (4,5): # probability that the rule says "consistent" if the published alpha is right: bias and scatter from the synthetic data with a slow term of about the needed size; error of the synthetic and of the real fit
    for l in open(T+f'synth3_d{d}.txt'):
        c=[v.strip() for v in l.strip().strip('|').split('|')]
        if c[0]==ROW[d]: b,sc,e=(float(v) for v in c[5:8]); v=[Ph((1/d+2*x-AL[d]-b)/sc) for x in (e,D[d]['k05_03']['err'])]; P[f'd{d}lo']=round(min(v),3); P[f'd{d}hi']=round(max(v),3)
s_={} # coverage of form (b2) in synthetic data, in percent: rows with slow terms of the size that the prior allows (range), with the slow term of the models with evaporation (ev), with +0.3 in both models (p3)
for d in (4,5,6):
    q_=[[v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+f'synth3_d{d}.txt') if l.startswith('| ') and '/' in l and not l.startswith('| slow term')]; g=lambda c: [round(100*float(v)) for v in c[8].split('/')]; N=[c for c in q_ if 'evaporation' not in c[0] and '+0.3' not in c[0]]
    s_.update({f'lo1_{d}':min(g(c)[0] for c in N),f'hi1_{d}':max(g(c)[0] for c in N),f'lo2_{d}':min(g(c)[1] for c in N),f'hi2_{d}':max(g(c)[1] for c in N)})
    for nm,key in (('ev','evaporation'),('p3','+0.3')): c=[c for c in q_ if key in c[0]][0]; s_[f'{nm}1_{d}'],s_[f'{nm}2_{d}']=g(c); s_[f'{nm}b_{d}']=float(c[5])
for x,f_ in (('lo1',min),('hi1',max),('lo2',min),('hi2',max)): s_[x+'_45']=f_(s_[x+'_4'],s_[x+'_5'])
O['s']=s_
u_={}; B_={} # start-up check (src/burntab.sh): mean deviation of the first part in units of its error, and the largest bias of the powers if all of it came from a slow start-up (first part only, one sixth of the run)
for d in (4,5,6):
    if os.path.exists(T+f'burn_d{d}.txt'): B_[d]=[(c[0],)+tuple(float(v) for v in re.match(r'([-+0-9.]+)\(([0-9.]+)\)',c[3]).groups()) for c in ([v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+f'burn_d{d}.txt') if re.match(r'\| \d:',l))]
for nm,D_ in (('45',(4,5)),('4',(4,)),('5',(5,)),('6',(6,)),('456',(4,5,6))):
    q_=[x for d in D_ for x in B_.get(d,[])]
    if q_: z=[x[1]/x[2] for x in q_]; u_['n'+nm]=len(z); u_['z'+nm]=round(sum(z)/len(z),2); u_['ez'+nm]=round(len(z)**-.5,2); u_['bias'+nm]=round(max(abs(u_['z'+nm])*x[2]/6 for x in q_),3); u_['set'+nm]=max(q_,key=lambda x:x[2])[0]
O['u']=u_
x_={} # d = 6: ranges over the rows of the tables d6_forms, d6_slowp, d6_protocol and powprof that the text quotes
if 1:
    R_=[[v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+'d6_forms.txt') if l.startswith('| ') and not l.startswith('| isotropic')]; c_=[re.match(r'([\d.]+)/(\d+) ',c[2]) for c in R_]; AE=lambda t: tuple(float(v) for v in re.match(r'([-\d.]+)\(([\d.]+)\)',t).groups())
    x_['c2lo'],x_['c2hi']=min(float(m.group(1)) for m in c_),max(float(m.group(1)) for m in c_); x_['nlo'],x_['nhi']=min(int(m.group(2)) for m in c_),max(int(m.group(2)) for m in c_)
    v=[AE(c[1])[0] for c in R_ if c[0].startswith(('k^1.07 only','w=1.07 in every','one power k^q'))]; x_['splo'],x_['sphi']=min(v),max(v); z=[AE(c[1]) for c in R_ if c[0].startswith('one power k^q, q free: ')][0]; x_['free'],x_['efree']=z
    Q_=[[v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+'d6_slowp.txt') if l.startswith('| k^')]; v={c[0]:AE(c[4])[1] for c in Q_}; x_['w1_05'],x_['w1_18']=v['k^0.5'],v['k^1.8']
    c=[c for c in ([v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+'powprof.txt')) if c[0]=='6'][0]; v=[(float(re.match(r'([\d.]+)\(',t).group(1)),float(t.split(';')[1])) for t in c[1:]]; x_['pplnL'],x_['ppspan']=max(q[1] for q in v),round(max(q[0] for q in v)-min(q[0] for q in v),3)
    P_=open(T+'d6_protocol.txt').read().split('--- additional')[0]; v=[(l[:34].strip(),)+tuple(float(x) for x in re.search(r'alpha=([-\d.]+) \+- ([\d.]+) .*?err=([-+\d.]+)',l).groups()) for l in P_.splitlines() if 'alpha=' in l and not l.startswith('PRIMARY')]; x_['pmax']=max(q[3] for q in v); x_['pmin']=min(q[3] for q in v); x_['n18']=sum(q[3]>1.95 for q in v); print('d = 6, largest excesses in the protocol table:',sorted([(q[3],q[0]) for q in v])[-4:])
    for d_,x in ((6,''),(5,'_5')): # cubic amplitudes of the two models in the protocol fit
        z=open(T+f'd{d_}_protocol.txt').read(); z=z[z.index('PRIMARY'):].split('\n')[1]
        for m in '10': g=re.search(r'cw\[%s\]=([-\d.]+)\(([\d.]+)\)'%m,z); x_[f'cw{m}{x}'],x_[f'ecw{m}{x}']=float(g.group(1)),float(g.group(2))
    if os.path.exists(T+'d6_pred32_48.txt'): # measured effective exponent from L = 32 (and 24) to 48, m = 0
        for nm in ('32','24'):
            m=re.search(r'\*\*measured\*\*.*?([0-9.]+)\((\d+)\) \|\s*$',open(T+('d6_pred32_48.txt' if nm=='32' else 'd6_pred48.txt')).read(),re.M)
            if m: x_['meas'+nm],x_['emeas'+nm]=float(m.group(1)),int(m.group(2))
    v=[100*0+float(c[7].split()[0]) for c in ([v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+'d6_data.txt') if re.match(r'\| \d+ \| m=[01] ',l)) if int(c[0])>=12]; x_['e1lo'],x_['e1hi']=min(v),max(v) # relative errors of the lowest mode in per cent
O['x']=x_
y_={} # treatment of the sets with the fewest blocks (src/topcheck.py): largest change of alpha against the value used, over all rows with the set; value without the set
for d_,n_ in ((4,'d4_top192'),(5,'d5_top64'),(6,'d6_top48')):
    if os.path.exists(T+n_+'.txt'):
        R_=[[v.strip() for v in l.strip().strip('|').split('|')] for l in open(T+n_+'.txt') if l.startswith('| ')][1:]; F_=lambda t: float(t.split('(')[0]); u0=[r for r in R_ if r[0].startswith('as used')][0]; w0=[r for r in R_ if r[0].startswith('without')][0]; q_=[r for r in R_ if r not in (u0,w0)]
        for x,i in (('a',3),('b',5)): y_[f'{x}{d_}']=round(max(abs(F_(r[i])-F_(u0[i])) for r in q_),4)
        y_[f'wo{d_}']=F_(w0[5]); y_[f'woa{d_}']=F_(w0[3])
O['y']=y_
f_={} # formula alpha = 7/(4 d + 10) (arXiv:2212.03847, converted in arXiv:2611.26166): its distance from the forms (b2) and (a) in errors of this work (positive: the formula lies higher)
for d in (4,5,6): v=7/(4*d+10); f_[f'v{d}']=round(v,4); f_[f'b{d}']=round((v-D[d]['k05_03']['alpha'])/D[d]['k05_03']['err'],2); f_[f'a{d}']=round((v-D[d]['protocol']['alpha'])/D[d]['protocol']['err'],2); f_[f'k{d}']=round((v-D[d]['kw_free']['alpha'])/D[d]['kw_free']['err'],2)
O['f']=f_
P['lo45']=min(P['d4lo'],P['d5lo'],pw['d4']['P'],pw['d5']['P'],m_.get('kPlo',1)); P['hi45']=max(P['d4hi'],P['d5hi'],pw['d4']['P'],pw['d5']['P']); O['p']=P; json.dump(O,open(T+'headline_der.json','w'),indent=1)
def lengths(): # total measured lengths at the two largest sizes of each model, from the data tables of the appendix -> tables/lengths.txt
    o=['| d | model | total length in units of L^z (replicas) at the two largest sizes |','|---|---|---|']
    for d in (4,5,6):
        q={}
        for l in open(T+f'd{d}_data.txt'):
            c=[v.strip() for v in l.strip().strip('|').split('|')]
            if c[0].isdigit(): q.setdefault(c[1],[]).append((int(c[0]),int(c[5]),int(c[3])))
        for m in ('m=1','m=0'): o.append(f"| {d} | {m.replace('=',' = ')} | "+'; '.join(f'L = {L}: {n:,} ({r})'.replace(',',' ') for L,n,r in sorted(q[m])[-2:])+' |')
    open(T+'lengths.txt','w').write('\n'.join(o)+'\n'); return o
if __name__=='__main__':
    print('\n'.join(lengths()))
    for g in O: print(g,{k:v for k,v in O[g].items()})
