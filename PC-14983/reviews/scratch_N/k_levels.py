# Own simulation of the passages in Prop. 5 with exact power law corner maps D_v(x)=C_v x^lambda_v (mpmath, high precision).
# Geometry (type X), own derivation:
#  sections on arrows; coordinate on each section: signed distance s from the reference separatrix gap structure
#  arrows into I'  : from S2 (line1), from S1 (line1);  out of I' : to I (2), to M' (2)
#  arrows into I   : from I' (2), from M (2);           out of I  : to S1 (3), to S2 (3)
# We put the coordinates so that each section has coordinate u with u=0 = the incoming separatrix of the end vertex.
import mpmath as mp, random
mp.mp.dps=400
def run(l,eta,th,consts,verbose=False):
    l1,l2,l3=[mp.mpf(v) for v in l]
    lam={'M':l1/l2,'S1':l3/l1,'I':l2/l3,'Ip':l1/l2,'S2':l3/l1,'Mp':l2/l3}
    lam={k:v*(1+th[k]) for k,v in lam.items()}
    C=consts
    def D(v,x,corner): 
        assert x>0
        return C[(v,corner)]*x**lam[v]
    def Dinv(v,y,corner): return (y/C[(v,corner)])**(1/lam[v])
    x1=mp.e**(-eta/l1); x2=mp.e**(-eta/l2); y1=mp.e**(-eta/(2*l2)); z1=mp.e**(-eta/(2*l1))
    # section conventions: 
    # sec S2->I': coordinate u>0 on the side f23, u<0 on side f2; incoming sep of I' u=0; sep of S2 (E) at u=x1
    # sec I'->I : coordinate v>0 on side f12, v<0 on side f23; incoming sep of I at v=0; sep of I' (to I) at v=x2+D_I'(x1)  [E is at distance D from it on the f23 side]
    # sec I->S1 : coordinate w>0 on side f12, w<0 side f1; outgoing sep of I at w=0; incoming sep of S1 at w=D_I(x2)
    # sec S1->M : gap 0; coordinate>0 on the f1 side
    # sec M->I  : coordinate r>0 on the outer side, r<0 on f1 side; incoming sep of I at 0; sep of M at y1
    # sec I->S2 : coordinate q>0 outer side, q<0 on f23 side; outgoing sep of I at 0; incoming sep of S2 at D_I(y1)
    # sec S1->I': coordinate a>0 outer side, a<0 on f12 side; incoming sep of I' at 0; sep of S1 at z1
    # sec I'->M': coordinate b>0 outer side, b<0 on f2 side; sep of I' at 0; incoming sep of M' at D_I'(z1)
    # sec M'->S2: gap 0 ; coordinate >0 on f2 side
    DI=lambda x,c:D('I',x,c); DIp=lambda x,c:D('Ip',x,c)
    vsepIp=x2+DIp(x1,'f23')
    wS1=DI(x2,'f12'); rM=y1; qS2=DI(y1,'out'); aS1=z1; bMp=DIp(z1,'out')
    # forward flow: state (section, coordinate); returns next
    def fwd(sec,c):
        if sec=='S2Ip':
            if c>0: return ('IpI', vsepIp-DIp(c,'f23'))
            if c<0: return ('IpMp', -DIp(-c,'f2'))
        if sec=='IpI':
            if c>0: return ('IS1', DI(c,'f12'))
            if c<0: return ('IS2', -DI(-c,'f23'))
        if sec=='IS1':
            s=c-wS1  # >0 : f12 side of incoming sep of S1 -> goes to I' ; <0: f1 side -> M
            if s>0: return ('S1Ip', aS1-D('S1',s,'f12'))
            if s<0: return ('S1M', D('S1',-s,'f1'))
        if sec=='S1M':
            if c>0: return ('MI', rM-D('M',c,'f1'))
            return None
        if sec=='MI':
            if c>0: return ('IS2', DI(c,'out'))
            if c<0: return ('IS1', -DI(-c,'f1'))
        if sec=='IS2':
            s=c-qS2
            if s<0: return ('S2Ip', x1+D('S2',-s,'f23'))
            return None # leaves
        if sec=='S1Ip':
            if c>0: return ('IpMp', DIp(c,'out'))
            if c<0: return ('IpI', vsepIp+DIp(-c,'f12'))
        if sec=='IpMp':
            s=c-bMp
            if s<0: return ('MpS2', D('Mp',-s,'f2'))
            return None
        if sec=='MpS2':
            if c>0: return ('S2Ip', x1-D('S2',c,'f2'))
            return None
        return 'hit'
    inv={}
    def bwd(sec,c):
        # inverse
        if sec=='IpI':
            s=c-vsepIp
            if s<0: return ('S2Ip', Dinv('Ip',-s,'f23'))
            if s>0: return ('S1Ip', -Dinv('Ip',s,'f12'))
        if sec=='IS1':
            if c>0: return ('IpI', Dinv('I',c,'f12'))
            if c<0: return ('MI', -Dinv('I',-c,'f1'))
        if sec=='S1M':
            if c>0: return ('IS1', wS1-Dinv('S1',c,'f1'))
            return None
        if sec=='S1Ip':
            s=c-aS1
            if s<0: return ('IS1', wS1+Dinv('S1',-s,'f12'))
            return None
        if sec=='MI':
            s=c-rM
            if s<0: return ('S1M', Dinv('M',-s,'f1'))
            return None
        if sec=='IS2':
            if c>0: return ('MI', Dinv('I',c,'out'))
            if c<0: return ('IpI', -Dinv('I',-c,'f23'))
        if sec=='S2Ip':
            s=c-x1
            if s>0: return ('IS2', qS2-Dinv('S2',s,'f23'))
            if s<0: return ('MpS2', Dinv('S2',-s,'f2'))
        if sec=='IpMp':
            if c>0: return ('S1Ip', Dinv('Ip',c,'out'))
            if c<0: return ('S2Ip', -Dinv('Ip',-c,'f2'))
        if sec=='MpS2':
            if c>0: return ('IpMp', bMp-Dinv('Mp',c,'f2'))
            return None
    def orbit(step,st,n):
        out=[st]
        for _ in range(n):
            st=step(*st)
            if st is None or st=='hit': out.append(st); break
            out.append(st)
        return out
    w=orbit(fwd,('IS1',mp.mpf(0)),60)
    w2=orbit(fwd,('IS2',mp.mpf(0)),60)
    wp=orbit(bwd,('S2Ip',mp.mpf(0)),60)
    wp2=orbit(bwd,('S1Ip',mp.mpf(0)),60)
    return w,w2,wp,wp2,dict(x1=x1,x2=x2,wS1=wS1,rM=rM,qS2=qS2,aS1=aS1,bMp=bMp,vsepIp=vsepIp)
cyc_g=['IS1','S1M','MI','IS2','S2Ip','IpI']
cyc_gp_b=['S2Ip','MpS2','IpMp','S1Ip','IS1','IpI']
def follows(orb,cyc):
    return all(o not in (None,'hit') and o[0]==cyc[i%len(cyc)] for i,o in enumerate(orb))
def test(l,eta,delta,seed,verbose=False):
    rnd=random.Random(seed)
    th={k:mp.mpf(rnd.uniform(-delta,delta)) for k in ['M','S1','I','Ip','S2','Mp']}
    consts={}
    for v,cs in dict(I=['f12','f1','out','f23'],Ip=['f23','f12','out','f2'],S1=['f1','f12'],S2=['f23','f2'],M=['f1'],Mp=['f2']).items():
        for c in cs: consts[(v,c)]=mp.mpf(rnd.uniform(0.3,3))
    w,w2,wp,wp2,geo=run(l,eta,th,consts)
    a=follows(w,cyc_g)
    # distance to E on S2->I' decreasing to 0
    ds=[o[1]-geo['x1'] for o in w if o not in(None,'hit') and o[0]=='S2Ip']
    a2=all(ds[i+1]<ds[i] for i in range(len(ds)-1)) and all(q>0 for q in ds)
    b=all(o not in(None,'hit') and o[0]==['IS2','S2Ip','IpI'][i%3] for i,o in enumerate(w2))
    c=follows(wp,cyc_gp_b)
    d=all(o not in(None,'hit') and o[0]==['S1Ip','IS1','IpI'][i%3] for i,o in enumerate(wp2))
    if verbose:
        print('w ',[o[0] for o in w[:14] if o]); print('w2',[o[0] if o else o for o in w2[:10]]); print("w'",[o[0] if o else o for o in wp[:14]]); print("w2'",[o[0] if o else o for o in wp2[:10]])
    return a and a2,b,c,d
if __name__=='__main__':
    print(test((3,1,4),60,0.0,1,True))
    rnd=random.Random(5)
    bad=0;n=0
    for t in range(60):
        # random l in Lambda
        while True:
            l=[mp.e**mp.mpf(rnd.uniform(-1.2,1.2)) for _ in range(3)]
            if l[2]**2>1.15*l[0]*l[1] and l[0]**2>1.15*l[1]*l[2]: break
        for s in range(3):
            r=test(l,400,0.002,100*t+s); n+=1
            if not all(r): bad+=1; print('BAD',[mp.nstr(v,6) for v in l],r)
    print('tests',n,'bad',bad)
    # outside Lambda: what fails?
    for l in [(3,1,mp.mpf('1.6')),(mp.mpf('1.6'),1,3),(1,2,mp.mpf('1.2')),(mp.mpf('0.7'),1,mp.mpf('0.8'))]:
        print('outside Lambda',l,[test(l,400,0.0,7)])
