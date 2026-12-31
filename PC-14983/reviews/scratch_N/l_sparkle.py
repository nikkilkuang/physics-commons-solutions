# Prop. 6 in the corner-map model: break E by eps (measured on I->S1), keep E1..E4; count turns of w (forward) and w' (backward)
import mpmath as mp, random, time
mp.mp.dps=2500
def model(l,eta,C,eps):
    l1,l2,l3=[mp.mpf(v) for v in l]
    lam={'M':l1/l2,'S1':l3/l1,'I':l2/l3,'Ip':l1/l2,'S2':l3/l1,'Mp':l2/l3}
    D=lambda v,x,c:C[(v,c)]*x**lam[v]; Di=lambda v,y,c:(y/C[(v,c)])**(1/lam[v])
    x1=mp.e**(-eta/l1); x2=mp.e**(-eta/l2); y1=mp.e**(-eta/(2*l2)); z1=mp.e**(-eta/(2*l1))
    vs=x2+D('Ip',x1,'f23'); E=D('I',x2,'f12'); wS1=E-eps   # eps>0: incoming separatrix of S1 on the int(gamma) side of E
    qS2=D('I',y1,'out'); bMp=D('Ip',z1,'out')
    def turns_w(nmax):
        c=mp.mpf(0); n=0       # position on I->S1
        while n<nmax:
            s=wS1-c            # >0: passes on the M side
            if s<=0: return n
            r=y1-D('M',D('S1',s,'f1'),'f1')
            if r<=0: return ('to f1',n)
            q=D('I',r,'out'); t=x1+D('S2',qS2-q,'f23')
            v=vs-D('Ip',t,'f23')
            if v<=0: return ('to f23',n)
            c=D('I',v,'f12'); n+=1
        return n
    def turns_wp(nmax):
        u=mp.mpf(0); n=0      # position on S2->I' ; sep of S2 at x1; int(gamma') side: u<x1
        # condition of a connection S2 -> I' measured on S2->I': u = x1
        while n<nmax:
            s=x1-u            # >0: passes S2 backwards on the M' side
            if s<=0: return n
            b=bMp-Di('Mp',Di('S2',s,'f2'),'f2')
            if b<=0: return ('to f2',n)
            a=Di('Ip',b,'out'); 
            w=wS1+Di('S1',z1-a,'f12')
            if w<=0: return ('?',n)
            v=Di('I',w,'f12')
            if v>=vs: return ('to f12',n)
            u=Di('Ip',vs-v,'f23'); n+=1
        return n
    return turns_w,turns_wp
def consts(seed):
    rnd=random.Random(seed); C={}
    for v,cs in dict(I=['f12','f1','out','f23'],Ip=['f23','f12','out','f2'],S1=['f1','f12'],S2=['f23','f2'],M=['f1'],Mp=['f2']).items():
        for c in cs: C[(v,c)]=mp.mpf(rnd.uniform(0.3,3))
    return C
def thresholds(l,eta,C,which,nlist,lo,hi):
    # largest eps with turns >= n  (turns as function of eps is nonincreasing)
    out=[]
    for n in nlist:
        a,b=mp.mpf(lo),mp.mpf(hi)     # ln(1/eps): a small -> few turns ; b large -> many turns
        for _ in range(60):
            m=(a+b)/2
            t=model(l,eta,C,mp.e**(-m))[which](n)
            ok=(t==n)
            if ok: b=m
            else: a=m
        out.append(b)
    return out
if __name__=='__main__':
    t0=time.time()
    for l,eta in (((3,1,4),20),((1.5,1,1.7),40)):
        C=consts(11)
        l1,l2,l3=[mp.mpf(v) for v in l]
        A1=mp.log(l3**2/(l1*l2)); A2=mp.log(l1**2/(l2*l3))
        for sgn in (-1,):
            for e in (60,200):
                print(l,'eps<0: turns of w, w\'',[model(l,eta,C,sgn*mp.e**(-mp.mpf(e)))[k](5) for k in (0,1)])
        n1=[2,3,4,5]; n2=[2,3,4,5,6,7]
        th=thresholds(l,eta,C,0,n1,1,3000 if l[0]==3 else 3000); th2=thresholds(l,eta,C,1,n2,1,3000)
        d=[th[i+1]-th[i] for i in range(len(th)-1)]; d2=[th2[i+1]-th2[i] for i in range(len(th2)-1)]
        print('  ln 1/eps_n ',[mp.nstr(v,7) for v in th],' ratios',[mp.nstr(d[i+1]/d[i],6) for i in range(len(d)-1)],' lambda(gamma)=',mp.nstr(mp.e**A1,6))
        print("  ln 1/eps'_n",[mp.nstr(v,7) for v in th2],' ratios',[mp.nstr(d2[i+1]/d2[i],6) for i in range(len(d2)-1)]," 1/lambda(gamma')=",mp.nstr(mp.e**A2,6))
        print('  time',round(time.time()-t0,1))
