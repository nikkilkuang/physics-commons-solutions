"""second-order energy (order g^2) of the state O=(A alpha_-2+B alpha_-1^2)|p> (spin-2 quasi-primary) and of its primary |p> for V=cos(beta phi), <VV>=1, D_V=2+w:  E=-(1/4pi) int d^2z/|z|^2 <V(1)V(z)>_state.
 pole at w=0: X'(y)/(16 w), regular part D(0).  D_O(0) is the g^2 term of -d ln(gamma_hat)/dL for the unit-normalised operator O.   usage: dO.py"""
import mpmath as mp
mp.mp.dps=30
def I(a,ab,b,bb):      # (1/pi) int d^2z z^a zb^ab (1-z)^b (1-zb)^bb, a-ab and b-bb integer
    return mp.gamma(1+a)*mp.gamma(1+b)*mp.gamma(-ab-bb-1)/(mp.gamma(-ab)*mp.gamma(-bb)*mp.gamma(a+b+2))
def laurent_terms(A,B,beta):      # M(z)=<chi|V-(1)V+(z)|chi>/<p|..|p> as dict power of z -> coefficient (s=+1 charge); for the opposite charge f_n -> -f_n
    def mul(P,Q):
        R={}
        for i,u in P.items():
            for j,v in Q.items(): R[i+j]=R.get(i+j,0)+u*v
        return R
    def add(*L):
        R={}
        for c,P in L:
            for i,u in P.items(): R[i]=R.get(i,0)+c*u
        return R
    f=lambda n,s:{n:s*beta,0:-s*beta}; one={0:mp.mpf(1)}; out={}
    for s in (1,-1):
        f1,f2,m1,m2=f(1,s),f(2,s),f(-1,s),f(-2,s)
        out[s]=add((A*A,add((2,one),(-1,mul(f2,m2)))),(A*B,add((1,mul(f2,mul(m1,m1))),(-1,mul(mul(f1,f1),m2)))),(B*B,add((2,one),(-4,mul(f1,m1)),(1,mul(mul(f1,f1),mul(m1,m1))))))
    return out
def E2(pL,pR,w,state=None):
    """state None: primary |pL,pR>; (A,B): left descendant"""
    b2=2+mp.mpf(w); beta=mp.sqrt(b2); tot=0
    for s in (1,-1):
        M={s_:{0:mp.mpf(1)} for s_ in (1,-1)} if state is None else laurent_terms(*state,beta); N=1 if state is None else 2*state[0]**2+2*state[1]**2
        for k,c in M[s].items(): tot+=c/N*I(s*beta*pL+b2/2-1+k,s*beta*pR+b2/2-1,-b2,-b2)
    return -tot/8      # (1/4pi)*pi*(1/2 for cos cos -> two neutral terms of weight 1/2)
def Ostate(pL): x=pL*pL; a=mp.mpf(3)/(2*(x+1)); return (pL*(1-a),mp.mpf(1)/2-a*x)      # c11,c2 for |p>, h=x/2, x=pL^2
if __name__=='__main__':
    for kind in 'em':
        print('kind',kind)
        for w in ('1e-3','1e-4','1e-5'):
            w=mp.mpf(w); r=[]
            for sg in (1,-1):
                v=sg*w; y=(2+v)/16
                if kind=='e': q=mp.sqrt(y); p=(q,q); X1=1
                else: x=1/(16*y); q=mp.sqrt(x); p=(q,q); X1=-1/(16*y*y)      # V=(0,2): momenta of V are (beta,-beta); handled by reversing pR
                pR=p[1] if kind=='e' else -p[1]; e=E2(p[0],pR,v); o=E2(p[0],pR,v,Ostate(p[0])); r.append((e-X1/(16*v),o-X1/(16*v)))
            print(mp.nstr(w,3),'D_p(0)=',mp.nstr((r[0][0]+r[1][0])/2,10),' D_O(0)=',mp.nstr((r[0][1]+r[1][1])/2,10),' poles left:',mp.nstr((r[0][0]-r[1][0])/2*w,4),mp.nstr((r[0][1]-r[1][1])/2*w,4))
