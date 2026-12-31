# Explicit Darboux field with three invariant parabolas F_i = y - c_i x^2 - b_i x - a_i :
#   P = sum l_i prod_{j!=i} F_j ,  Q = sum l_i F_i' prod_{j!=i} F_j   (F_i' = 2 c_i x + b_i)
# => lies in T' (nine connections); exponents exactly l_in/l_out.
# Compute skeleton, orientation, cyclic orders of separatrices at the 6 saddles, corners.
import numpy as np, itertools, sys, math
import sympy as sp

def make(c,l,s_p=0.12,s_q=0.12, asym=(1.0,1.0,1.0,1.0)):
    # F_i = y - c_i x(x-1) - (alpha_i + beta_i x)
    # choose heights: at p (x=0): offset h_i^p, at q (x=1): offset h_i^q
    # near p: F_i ~ y + c_i x - h_i^p ; near q: F_i ~ y - c_i x' - h_i^q
    # type X : at p order on L2 : M < I ; at q order on L2 : I' < M'
    c=np.array(c,float); 
    # zero of L_i on Y=0 (line 2 is y = -c2 x): take L2 offset 0
    # vertices on L2 : near p, L_i cap L_2: (c_i-c_2) x = h_i^p ; M=L1^L2, I=L2^L3 : x_M=h1/(c1-c2), x_I=h3/(c3-c2)
    hp=np.array([ s_p*asym[0]*(c[1]-c[0]), 0.0, s_p*asym[1]*(c[2]-c[1]) ]) # x_M=-s_p*asym0 , x_I=+s_p*asym1
    # near q: L_i cap L_2 : (c_i-c_2) x' = -h_i^q ; I'=L1^L2 : x' = -h1/(c1-c2) = h1/(c2-c1) <0 -> h1<0 ; M'=L2^L3: x'=-h3/(c3-c2) >0 -> h3<0
    hq=np.array([ -s_q*asym[2]*(c[1]-c[0]), 0.0, -s_q*asym[3]*(c[2]-c[1]) ])
    return hp,hq

def field_sym(c,l,hp,hq):
    x,y=sp.symbols('x y')
    F=[y-c[i]*x*(x-1)-(hp[i]+(hq[i]-hp[i])*x) for i in range(3)]
    P=sum(l[i]*sp.prod([F[j] for j in range(3) if j!=i]) for i in range(3))
    Q=sum(-l[i]*sp.diff(F[i],x)*sp.prod([F[j] for j in range(3) if j!=i]) for i in range(3))
    return x,y,F,sp.expand(P),sp.expand(Q)

def skeleton(c,l,hp,hq,verbose=True):
    x,y,F,P,Q=field_sym(c,l,hp,hq)
    fP=sp.lambdify((x,y),P); fQ=sp.lambdify((x,y),Q)
    J=sp.Matrix([[sp.diff(P,x),sp.diff(P,y)],[sp.diff(Q,x),sp.diff(Q,y)]])
    fJ=sp.lambdify((x,y),J)
    curve=[lambda X,i=i: c[i]*X*(X-1)+hp[i]+(hq[i]-hp[i])*X for i in range(3)]
    dcurve=[lambda X,i=i: c[i]*(2*X-1)+(hq[i]-hp[i]) for i in range(3)]
    pts={}
    for (i,j) in [(0,1),(0,2),(1,2)]:
        A=c[i]-c[j]; B=-(c[i]-c[j])+(hq[i]-hp[i])-(hq[j]-hp[j]); C=hp[i]-hp[j]
        r=np.roots([A,B,C]); r=np.sort(r.real) if np.all(np.abs(r.imag)<1e-12) else None
        pts[(i,j)]=r
    names={}
    names['M']=(pts[(0,1)][0],(0,1)); names["I'"]=(pts[(0,1)][1],(0,1))
    names['S1']=(pts[(0,2)][0],(0,2)); names['S2']=(pts[(0,2)][1],(0,2))
    names['I']=(pts[(1,2)][0],(1,2)); names["M'"]=(pts[(1,2)][1],(1,2))
    res={}
    P0={}
    for n,(X,(i,j)) in names.items():
        P0[n]=(X,curve[i](X)); 
    # order of the vertices along each parabola and flow direction in between
    arrows=[]
    incid={n:[] for n in names}
    for i in range(3):
        on=[(names[n][0],n) for n in names if i in names[n][1]]
        on.sort()
        Xs=[t[0] for t in on]
        ivs=[(Xs[0]-1.0,None,on[0][1])]+[((Xs[k]+Xs[k+1])/2,on[k][1],on[k+1][1]) for k in range(3)]+[(Xs[3]+1.0,on[3][1],None)]
        for (xm,a,b) in ivs:
            d=np.sign(fP(xm,curve[i](xm)))
            if d>0: src,dst=a,b
            else: src,dst=b,a
            arrows.append((src,dst,i+1))
            # incidences with direction angle
            if a is not None:
                ang=math.atan2(dcurve[i](names[a][0]),1.0)
                incid[a].append((ang%(2*math.pi),'out' if src==a else 'in', dst if src==a else src,i+1))
            if b is not None:
                ang=math.atan2(-dcurve[i](names[b][0]),-1.0)
                incid[b].append((ang%(2*math.pi),'out' if src==b else 'in', dst if src==b else src,i+1))
    expo={}
    for n in names:
        ev=np.linalg.eigvals(np.array(fJ(*P0[n]),float)).real
        expo[n]=-min(ev)/max(ev)
    for n in incid: incid[n].sort()
    return dict(P=P,Q=Q,F=F,pts=P0,arrows=arrows,incid=incid,expo=expo,fP=fP,fQ=fQ)

def cyc_equal(a,b):
    n=len(a)
    rots=lambda s:[tuple(s[(k+i)%n] for i in range(n)) for k in range(n)]
    return 'ccw' if tuple(b) in rots(a) else ('cw' if tuple(b) in rots(a[::-1]) else None)

paper={
 'S1':[('in','I'),('out','M'),('in',None),('out',"I'")],
 'S2':[('in','I'),('out',"I'"),('in',"M'"),('out',None)],
 'M':[('in','S1'),('out','I'),('in',None),('out',None)],
 "M'":[('in',"I'"),('out','S2'),('in',None),('out',None)],
 'I':[('in',"I'"),('out','S1'),('in','M'),('out','S2')],
 "I'":[('in','S2'),('out','I'),('in','S1'),('out',"M'")],
}
G={('I','S1',3),('S1','M',1),('M','I',2),("I'",'I',2),('S1',"I'",1),('I','S2',3),('S2',"I'",1),("I'","M'",2),("M'",'S2',3)}
if __name__=='__main__':
    rng=np.random.default_rng(1)
    nok=0; ntot=0
    for trial in range(400):
        c=np.sort(rng.uniform(-2,2,3)); 
        if min(np.diff(c))<0.3: continue
        l=rng.uniform(0.3,4,3)
        hp,hq=make(c,l,rng.uniform(0.01,0.12),rng.uniform(0.01,0.12),rng.uniform(0.6,1.4,4))
        try: S=skeleton(c,l,hp,hq)
        except Exception as e: 
            continue
        ntot+=1
        ar=set((a,b,i) for a,b,i in S['arrows'] if a and b)
        ok=(ar==G)
        orient={}
        for n in paper:
            got=[(k,o) for ang,k,o,i in S['incid'][n]]
            orient[n]=cyc_equal(got,paper[n]); ok&=orient[n] is not None
        exp_expected={'I':l[1]/l[2],'S1':l[2]/l[0],'M':l[0]/l[1],"I'":l[0]/l[1],'S2':l[2]/l[0],"M'":l[1]/l[2]}
        ok&=all(abs(S['expo'][n]/exp_expected[n]-1)<1e-6 for n in paper)
        nok+=ok
        if trial<3: print(c,l,orient); print({n:[(round(math.degrees(a)),k,o) for a,k,o,i in S['incid'][n]] for n in paper})
    print('type X skeletons tested',ntot,'agree with the paper (arrows, line numbers, cyclic orders, exponents):',nok)
