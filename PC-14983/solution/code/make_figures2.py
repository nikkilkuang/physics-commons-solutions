#!/usr/bin/env python3
"""Figures 2 and 3 of solution.md. The explanations are in the captions (part2.md, part4.md).
Figure 2 (figures/lemma4.png): position of the separatrices of p and q with respect to the parabola Pi_i when xi_1>0 or xi_2>0 (section 2.2, Lemma 4).
  The directions are computed from an explicit pair (S,G); the program asserts that above/below, in/out and the counterclockwise orders at p and q agree with 2.2 and the table
  in the proof of Lemma 4.
Figure 3 (figures/prop5.png): passages of E, E_2, E_3 and of the separatrices w, w_2 of I near I and I' (proof of Proposition 5). Schematic: distances not to scale.
Usage: python3 make_figures2.py"""
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,SEC,GRID,BLUE,ORANGE='#191919','#666666','#c9c9c9','#257de0','#f47230'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12.5,'svg.fonttype':'path','mathtext.fontset':'dejavusans'})        # the figures are printed with 0.69 of their size
OUT=os.environ.get('OUTDIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','figures')
def head(ax,a,b,c,z=6,s=15): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',color=c,lw=0,mutation_scale=s,shrinkA=0,shrinkB=0),zorder=z)
# ------------------------------------------------------------------ Figure 2
c=np.array([-1.0,0.1,1.0]); l=np.array([3.,1.,4.]); L=l.sum()
P1=np.polynomial.polynomial
G=sum(l[i]*P1.polyfromroots([c[j] for j in range(3) if j!=i]) for i in range(3)); F=-2*L*P1.polyfromroots(c)
def directions(xi):                      # d=1: S(c_i)=xi_i-c_i G(c_i);  n_p=S+cG, n_q=S+H-cG=S+cG+F
    S=P1.polyfit(c,[xi[i]-c[i]*P1.polyval(c[i],G) for i in range(3)],2)
    np_=P1.polyadd(S,P1.polymulx(G)); nq=P1.polyadd(np_,F)
    r,s=np.sort(P1.polyroots(np_)),np.sort(P1.polyroots(nq)); assert np.all(np.abs(np.imag(r))<1e-9) and np.all(np.abs(np.imag(s))<1e-9); return np.real(r),np.real(s)
TABLE={1:dict(p='R1a R2b R3b L1b L2a L3a',q='L1b L2b L3b R1a R2a R3a'),2:dict(p='R1a R2b R3b L1b L2a L3a',q='L1a L2a L3b R1b R2b R3a')}     # proof of Lemma 4
OUTGO={'p':{'R1','R3','L2'},'q':{'L2','R1','R3'}}                                                                                          # (2.8)
ORDER={'p':'R3 R2 R1 L3 L2 L1'.split(),'q':'R1 R2 R3 L1 L2 L3'.split()}                                                                             # counterclockwise order, end of 2.2
SUB=str.maketrans('123','₁₂₃'); OFF={(1,'p','L1'):(10,-13),(1,'q','L1'):(-15,-9),(1,'q','R1'):(17,3),(2,'p','L2'):(6,13),(2,'q','L2'):(-3,15)}
fig,axs=plt.subplots(1,2,figsize=(9.5,3.4),facecolor='white')
for ax,k,E in ((axs[0],1,(6.0,0,0)),(axs[1],2,(0,1.15,0))):
    r,s=directions(np.array(E)*1.0); ax.axis('off'); ax.set_xlim(-.45,1.45); ax.set_ylim(-.50,.43)
    X=np.linspace(-.36,1.36,200); ax.plot(X,c[k-1]*X*(X-1),color=INK,lw=1.4,zorder=2)
    for x0 in (-.335,.43,.515,.60,1.335):   # crossing direction: upwards
        y0=c[k-1]*x0*(x0-1); ax.plot([x0,x0],[y0-.04,y0+.04],color=INK,lw=1.1,zorder=3); head(ax,(x0,y0+.02),(x0,y0+.075),INK,s=10)
    for pt,x0,roots in (('p',0.,r),('q',1.,s)):
        ang={sd+str(j+1):np.arctan(-roots[j] if pt=='p' else roots[j])+(0 if sd=='R' else np.pi) for sd in 'RL' for j in range(3)}; o_=sorted(ang,key=ang.get); m_=o_.index(ORDER[pt][0])
        assert o_[m_:]+o_[:m_]==ORDER[pt],(k,pt,o_)
        for side in ('R','L'):
            for j in range(3):
                nm=side+str(j+1); sg=1 if side=='R' else -1; slope=-roots[j] if pt=='p' else roots[j]
                rel=sg*(slope-(-c[k-1] if pt=='p' else c[k-1])); ab='a' if rel>0 else 'b'
                assert nm+ab in TABLE[k][pt].split(),(k,pt,nm,ab)
                out=nm in OUTGO[pt]; gv=P1.polyval(roots[j],G); assert (gv*sg>0)==out
                col=BLUE if ab=='a' else ORANGE; t=np.linspace(0,1,30); ln=.29/np.hypot(1,slope)
                xs=x0+sg*ln*t; ys=roots[j]*xs*(xs-1)          # drawn as an arc of the parabola y=c x(x-1) with the c of its direction, so it stays on its side of Pi_i
                assert np.all((ys[1:]-c[k-1]*xs[1:]*(xs[1:]-1)>0)==(ab=='a')); ax.plot(xs,ys,color=col,lw=2,zorder=5,solid_capstyle='round')
                m=17; a,b=((xs[m],ys[m]),(xs[m+2],ys[m+2])) if out else ((xs[m+2],ys[m+2]),(xs[m],ys[m])); head(ax,a,b,col,s=13)
                lab='$%s_%d$'%(side,j+1) if pt=='p' else '$%s_%d^q$'%(side,j+1)
                off=OFF.get((k,pt,nm),(13*sg/np.hypot(1,slope),13*slope*sg/np.hypot(1,slope)+(6 if ab=='a' else -6)))
                ax.annotate(lab,(xs[-1],ys[-1]),xytext=off,textcoords='offset points',ha='center',va='center',color=INK,fontsize=12.5,zorder=8)
        ax.plot(x0,0,'o',ms=7.5,mfc=INK,mec='white',mew=1.2,zorder=9); ax.annotate('$%s$'%pt,(x0,0),xytext=(0,-19),textcoords='offset points',ha='center',color=INK,zorder=9)
    ax.text(*((.80,.245) if k==1 else (.515,.115)),r'$\Pi_%d$'%k,ha='center',va='center',color=INK)
    ax.text(-.445,.425,'(%s)'%'ab'[k-1],ha='left',va='top',fontsize=13,fontweight='bold',color=INK); ax.text(-.285,.425,r'$\xi_%d>0$'%k,ha='left',va='top',color=INK)
fig.subplots_adjust(left=.004,right=.996,top=.99,bottom=.01,wspace=.02)
fig.savefig(os.path.join(OUT,'lemma4.png'),dpi=230); fig.savefig(os.path.join(OUT,'lemma4.svg')); print('lemma4 ok')
# ------------------------------------------------------------------ Figure 3
def path(P,r=.22,n=14):                  # polyline with rounded corners
    P=[np.array(p,float) for p in P]; out=[P[0]]
    for a,b,c_ in zip(P,P[1:],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); v=(c_-b)/np.linalg.norm(c_-b); rr=min(r,.49*np.linalg.norm(a-b),.49*np.linalg.norm(c_-b)); t=np.linspace(0,1,n)[:,None]
        out+=list((1-t)**2*(b+rr*u)+2*(1-t)*t*b+t**2*(b+rr*v))
    out.append(P[-1]); return np.array(out)
def line(ax,P,c_,lw=2,ls='-',at=(.5,),z=4,r=.22):
    C=path(P,r); ax.plot(C[:,0],C[:,1],color=c_,lw=lw,ls=ls,zorder=z,solid_capstyle='round'); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    for a in at:
        q=a*s[-1]; f=lambda u:np.array([np.interp(u,s,C[:,0]),np.interp(u,s,C[:,1])]); head(ax,f(q-.02),f(q+.055),c_,z=z+2,s=13)
fig,ax=plt.subplots(figsize=(9.5,5.2),facecolor='white'); ax.axis('off'); ax.set_aspect('equal'); ax.set_xlim(-2.42,5.08); ax.set_ylim(-2.05,2.055)
I,J=np.array([0.,-.20]),np.array([2.7,.20])          # I and I' (=J); the separatrix of I' passes above that of I
Lh,top,bot=1.75,1.60,-1.60
# separatrices of I and I' (grey)
for P,at in (([(I[0]+2.0,I[1]),tuple(I)],(.42,)),([(I[0]-Lh,I[1]),tuple(I)],(.42,)),([(J[0],top),tuple(J)],(.4,)),([(J[0],bot),tuple(J)],(.45,)),([tuple(J),(J[0]-1.72,J[1])],(.62,)),([tuple(J),(J[0]+Lh,J[1])],(.6,))): line(ax,P,SEC,1.2,at=at,z=3)
E=[(J[0]-.20,bot),(J[0]-.20,.0),(.42,.0),(.42,top)]; line(ax,E,INK,2.6,at=(.17,.52,.9),z=6,r=.2)
E2=[(-Lh,I[1]-.56),(-.56,I[1]-.56),(-.56,bot)]; line(ax,E2,BLUE,2.2,at=(.3,.85),z=5)
E3=[(J[0]+.50,top),(J[0]+.50,J[1]+.50),(J[0]+Lh,J[1]+.50)]; line(ax,E3,ORANGE,2.2,at=(.25,.82),z=5)
dash=(0,(4,2))
w1=[tuple(I),(0,top)]; w2=[(-Lh,I[1]-.27),(-.27,I[1]-.27),(-.27,bot)]; w3=[(J[0]-.36,bot),(J[0]-.36,-.10),(.21,-.10),(.21,top)]
for P,at in ((w1,(.62,)),(w2,(.42,.85)),(w3,(.10,.50,.9))): line(ax,P,BLUE,1.5,dash,at,7,r=.2)
v1=[tuple(I),(0,bot)]; v2=[(J[0]-1.10,bot),(J[0]-1.10,-.58),(.50,-.58),(.50,bot)]
for P,at in ((v1,(.62,)),(v2,(.18,.5,.85))): line(ax,P,SEC,1.5,dash,at,7,r=.3)
for p,t,o in ((I,r'$I$',(-10,10)),(J,"$I'$",(12,-10))): ax.plot(*p,'o',ms=9,mfc=INK,mec='white',mew=1.3,zorder=10); ax.annotate(t,p,xytext=o,textcoords='offset points',ha='center',va='center',fontsize=14,color=INK,zorder=11)
ax.plot(1.05,-1.10,'s',ms=6,mfc='white',mec=SEC,mew=1.1,zorder=8)      # antisaddle of f_23
T=lambda x,y,s,c_=INK,ha='center',**k: ax.text(x,y,s,color=c_,ha=ha,va='center',zorder=12,**k)
T(.42,top+.14,'$E$'); T(-.06,top-.12,'$w$ (1)',ha='right'); T(.21,top+.36,'to $S_1$',SEC)
T(-Lh-.08,I[1]-.56,'$E_2$',ha='right'); T(-Lh-.08,I[1]-.27,'$w$ (2)',ha='right'); T(-Lh-.08,I[1]+.03,'from $M$',SEC,'right')
T(J[0]+.50,top+.14,'$E_3$'); T(J[0]+.25,top+.36,'from $S_1$',SEC); T(J[0]+Lh+.08,J[1],"to $M'$",SEC,'left'); T(J[0]+Lh+.08,J[1]+.50,'$E_3$',ha='left')
T(-.56,bot-.13,'$E_2$'); T(-.26,bot-.13,'$w$'); T(.04,bot-.13,'$w_2$'); T(-.26,bot-.36,'to $S_2$',SEC)
T(J[0]-.17,bot-.13,'$E$'); T(J[0]-.41,bot-.13,'$w$'); T(J[0]-.41,-1.28,'$w$ (3)',ha='right'); T(J[0]-1.10,bot-.13,'$w_2$'); T(J[0]-.30,bot-.36,'from $S_2$',SEC)
# distances
def dist(a,b,txt,off,c_=INK):
    ax.annotate('',xy=a,xytext=b,arrowprops=dict(arrowstyle='<->',color=c_,lw=1,shrinkA=0,shrinkB=0,mutation_scale=8),zorder=12); m=(np.array(a)+np.array(b))/2; ax.annotate(txt,m,xytext=off,textcoords='offset points',ha='center',va='center',color=c_,zorder=12)
dist((J[0]-.20,-.95),(J[0],-.95),'$x_1$',(22,0)); dist((.72,I[1]),(.72,0),'$x_2$',(0,21)); dist((-1.42,I[1]),(-1.42,I[1]-.56),'$y_1$',(-11,-13)); dist((J[0],1.18),(J[0]+.50,1.18),'$z_1$',(0,11))
T(1.05,-.82,r'$\mathcal{R}$',SEC,fontsize=14)
T(1.50,.95,'$f_{12}$',SEC); T(-1.0,.85,'$f_1$',SEC); T(J[0]+1.1,-.75,'$f_2$',SEC); T(1.05,-1.42,'$f_{23}$',SEC)
T(-1.42,-1.25,'outer side',SEC); T(J[0]+1.35,1.25,'outer side',SEC)
fig.subplots_adjust(left=.002,right=.998,top=.998,bottom=.002)
fig.savefig(os.path.join(OUT,'prop5.png'),dpi=230); fig.savefig(os.path.join(OUT,'prop5.svg')); print('prop5 ok')
