"""From symplectic-potential series to the 5D fields: f^{-1}, omega_i, and null coordinate function S. l=1."""
from series import *
def fields(a,qs,nmax):
    g=geometry(a,qs,nmax); G,M,R,lam=g['G'],g['M'],g['R'],g['lam']
    d1=lambda u:u.d1(); d2=lambda u:u.d2()
    tr=R*R*Q(1,4)+lam
    A1=d2(R)*M[0][0]-d1(R)*M[1][0]-d2(tr)
    A2=d2(R)*M[0][1]-d1(R)*M[1][1]+d1(tr)
    L1=G[1][1]*A1-G[0][1]*A2; L2=G[0][0]*A2-G[0][1]*A1           # d^1 Lambda, d^2 Lambda
    Lr=L1+(L2*ETA); Le=S(L2.v+1,L2.c)                               # d_rho Lambda, d_eta Lambda
    # integrate
    n=min(len(Lr.c),len(Le.c))
    co=[]; v=Lr.v+1
    for i in range(len(Lr.c)):
        p=v+i
        if p==0:
            assert Lr.c[i]==0,('log in Lambda',Lr.c[i])
            q=Le[0].integral(); q=q-Pz([q(Q(1))]); co.append(q)      # vanish at eta=1
        else: co.append(Lr.c[i]*Q(1,p))
    Lam=S(v,co)
    chk=[Lam.c[i].derivative()-Le[v+i] for i in range(min(len(co),Le.top()-v))]
    ax=[(Lam.c[i](Q(1)),Lam.c[i](Q(-1))) for i in range(len(co))]
    # Lambda=(1-eta^2)*Lh
    Lh=S(v,[divmod(x,W)[0] for x in co]); rem=[divmod(x,W)[1] for x in co]
    # (1-eta^2) G^{jk} = adj(G)/ (det G/(1-eta^2))
    dW=inv_unit(g['detG_over_W'].strip())
    Hu=[[G[1][1]*dW,-(G[0][1]*dW)],[-(G[0][1]*dW),G[0][0]*dW]]
    c48=Q(1,48)
    Wm=[[ (R*M[0][0]-tr+Lh*Hu[0][1])*c48,(R*M[0][1]-Lh*Hu[0][0])*c48],[(R*M[1][0]+Lh*Hu[1][1])*c48,(R*M[1][1]-tr-Lh*Hu[0][1])*c48]]  # [j][i]=d^j omega_i
    om=[];logs=[];cons=[]
    for i in range(2):
        wr=Wm[0][i]+Wm[1][i]*ETA; we=S(Wm[1][i].v+1,Wm[1][i].c)
        v=wr.v+1; co=[]
        for j in range(len(wr.c)):
            p=v+j
            if p==0:
                logs.append(wr.c[j]); co.append(we[0].integral())
            else: co.append(wr.c[j]*Q(1,p))
        o=S(v,co); cons+= [o.c[j].derivative()-we[v+j] for j in range(min(len(co),we.top()-v)) if v+j!=0]
        om.append(o)
    # constants at rho^0: omega(v)=0 on axis: eta=+1: v=d_phi-d_psi.. (m1 ~ psi/a - phi/a): m1=(1/a)(d_psi-d_phi), m2=(1/a)(d_psi+d_phi)
    # omega_{m1}=0 at eta=1 : om_psi(1)-om_phi(1)=0 ; omega_{m2}=0 at eta=-1: om_psi(-1)+om_phi(-1)=0
    p0,p1=om[0][0],om[1][0]
    x=p0(Q(1))-p1(Q(1)); y=p0(Q(-1))+p1(Q(-1))   # need c0-c1=-x, c0+c1=-y
    c0=-(x+y)/2; c1=(x-y)/2
    om[0].c[0-om[0].v]=p0+Pz([c0]); om[1].c[0-om[1].v]=p1+Pz([c1])
    axis=[(om[0].c[j](Q(1))-om[1].c[j](Q(1)), om[0].c[j](Q(-1))+om[1].c[j](Q(-1))) for j in range(min(len(om[0].c),len(om[1].c)))]
    finv=R*Q(-1,24)
    return dict(g=g,finv=finv,om=om,Lam=Lam,Lchk=chk,Lax=ax,Lrem=rem,logs=logs,cons=cons,axis=axis,Hu=Hu,Lh=Lh)
def nullfun(a,F,verbose=True):
    """|grad S|^2 = f^{-3}-|omega|^2 ; S=-c/rho+c1 log rho+...  returns right side series and c1(eta)"""
    g=F['g']; G=g['G']; o=F['om']; fi=F['finv']
    dW=inv_unit(g['detG_over_W'].strip())
    num=o[0]*o[0]*G[1][1]-o[0]*o[1]*G[0][1]*2+o[1]*o[1]*G[0][0]        # adj(G) omega omega ; must be divisible by (1-eta^2)
    nw=S(num.v,[divmod(x,W)[0] for x in num.c]); rem=[divmod(x,W)[1] for x in num.c]
    rhs=(fi*fi*fi-nw*dW)
    return rhs,rem
if __name__=='__main__':
    for (a,q2,name) in ((Q(1,3),Pz([Q(-1,2)]),'CCLP a=1/3'),(Q(1,6),Pz([Q(-1,2)])+leg(2)*Q(1,10),'a=1/6 eps=1/10'),(Q(1,6),leg(2),'a=1/6, s=0, eps=1')):
        qs=solve(a,q2,8); F=fields(a,qs,7)
        print('==',name); print(' Lambda closed:',all(x==0 for x in F['Lchk']),' Lambda on axes:',F['Lax'][:4],' logs:',F['logs'],' omega consistent:',all(x==0 for x in F['cons']),' axis reg:',all(x==0 and y==0 for x,y in F['axis']))
        rhs,rem=nullfun(a,F); print(' rem zero:',all(x==0 for x in rem[:5]),' rhs leading:',rhs.v,[str(x) for x in rhs.c[:3]])
        # leading: G_11~rho+..., S=-c/rho: |dS|^2 = S_rho^2 *h^{rho rho}+S_eta^2 h^{eta eta}
        G=g=F['g']['G']; hrr=G[0][0]      # h^{rho rho}=G_{psi psi}=G_11
        # order: rho^-3: c^2 ; order rho^-2: hrr_2 c^2 + 2 c c1
        c2=rhs[-3]; print(' c^2=',c2,'; h^{rr}=',[str(hrr[i]) for i in (1,2)])
        t=rhs[-2]-hrr[2]*c2; print(' 2 c c1(eta)=',t)
