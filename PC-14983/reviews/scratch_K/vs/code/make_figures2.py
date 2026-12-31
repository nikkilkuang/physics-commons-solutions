#!/usr/bin/env python3
"""Figures 2 and 3 of solution.md.
Figure 2 (figures/lemma4.png): position of the separatrices of p and q with respect to the parabola Pi_i when xi_1>0 or xi_2>0 (section 2.2, Lemma 4).
  The directions are computed from an explicit pair (S,G); the program asserts that above/below, in/out and the counterclockwise orders at p and q agree with 2.2 and the table
  in the proof of Lemma 4.
Figure 3 (figures/prop5.png): passages of E, E_2, E_3 and of the separatrices w, w_2 of I near I and I' (proof of Proposition 5). Schematic: distances not to scale.
Usage: python3 make_figures2.py"""
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,SEC,GRID,BLUE,ORANGE='#191919','#666666','#c9c9c9','#257de0','#f47230'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'path'})
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','figures')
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
SUB=str.maketrans('123','₁₂₃'); OFF={(1,'p','L1'):(10,-13),(1,'q','L1'):(-15,-9),(1,'q','R1'):(17,3),(2,'p','L2'):(-3,14),(2,'q','L2'):(-3,15)}
fig,axs=plt.subplots(1,2,figsize=(14.6,4.6),facecolor='white')
for ax,k,E in ((axs[0],1,(6.0,0,0)),(axs[1],2,(0,1.15,0))):
    r,s=directions(np.array(E)*1.0); ax.axis('off'); ax.set_xlim(-.50,1.50); ax.set_ylim(-.56,.36)
    X=np.linspace(-.42,1.42,200); ax.plot(X,c[k-1]*X*(X-1),color=INK,lw=1.6,zorder=2)
    for x0 in (-.36,.35,.5,.65,1.36):   # crossing direction: upwards
        y0=c[k-1]*x0*(x0-1); ax.plot([x0,x0],[y0-.035,y0+.035],color=INK,lw=1.2,zorder=3); head(ax,(x0,y0+.02),(x0,y0+.062),INK,s=11)
    for pt,x0,roots in (('p',0.,r),('q',1.,s)):
        ang={sd+str(j+1):np.arctan(-roots[j] if pt=='p' else roots[j])+(0 if sd=='R' else np.pi) for sd in 'RL' for j in range(3)}; o_=sorted(ang,key=ang.get); m_=o_.index(ORDER[pt][0])
        assert o_[m_:]+o_[:m_]==ORDER[pt],(k,pt,o_)
        for side in ('R','L'):
            for j in range(3):
                nm=side+str(j+1); sg=1 if side=='R' else -1; slope=-roots[j] if pt=='p' else roots[j]
                rel=sg*(slope-(-c[k-1] if pt=='p' else c[k-1])); ab='a' if rel>0 else 'b'
                assert nm+ab in TABLE[k][pt].split(),(k,pt,nm,ab)
                out=nm in OUTGO[pt]; gv=P1.polyval(roots[j],G); assert (gv*sg>0)==out
                col=BLUE if ab=='a' else ORANGE; t=np.linspace(0,1,30); ln=.27/np.hypot(1,slope)
                xs=x0+sg*ln*t; ys=roots[j]*xs*(xs-1)          # drawn as an arc of the parabola y=c x(x-1) with the c of its direction, so it stays on its side of Pi_i
                assert np.all((ys[1:]-c[k-1]*xs[1:]*(xs[1:]-1)>0)==(ab=='a')); ax.plot(xs,ys,color=col,lw=2.3,zorder=5,solid_capstyle='round')
                m=17; a,b=((xs[m],ys[m]),(xs[m+2],ys[m+2])) if out else ((xs[m+2],ys[m+2]),(xs[m],ys[m])); head(ax,a,b,col)
                lab='$%s_%d$'%(side,j+1) if pt=='p' else '$%s_%d^q$'%(side,j+1)
                off=OFF.get((k,pt,nm),(13*sg/np.hypot(1,slope),13*slope*sg/np.hypot(1,slope)+(6 if ab=='a' else -6)))
                ax.annotate(lab,(xs[-1],ys[-1]),xytext=off,textcoords='offset points',ha='center',va='center',color=INK,fontsize=13,zorder=8)
        ax.plot(x0,0,'o',ms=9,mfc=INK,mec='white',mew=1.5,zorder=9); ax.annotate(pt,(x0,0),xytext=(0,-17),textcoords='offset points',ha='center',color=INK,fontsize=12,fontweight='bold',zorder=9)
    ax.text(.575,c[k-1]*.575*(-.425)+.045,'$Π_%d$'%k,ha='center',va='center',color=INK,fontsize=13)
    ax.set_title('(%s)  ξ%s > 0'%('ab'[k-1],str(k).translate(SUB)),loc='left',fontsize=12,fontweight='bold',color=INK,pad=20)
    ax.text(0,1.012,('above $Π_1$ and outgoing: $R_1, L_2$ at p, $R_1^q, R_3^q$ at q;   above and incoming: only $R_2^q$ at q and $L_3$ at p' if k==1 else 'above $Π_2$ and outgoing: $R_1, L_2$ at p, $L_2^q, R_3^q$ at q;   above and incoming: only $L_1^q$ at q and $L_3$ at p'),transform=ax.transAxes,color=SEC,fontsize=9.5,va='bottom')
fig.text(.015,.03,'blue: separatrix starts or ends above the parabola Π through p and q     orange: below     arrow heads: outgoing / incoming     thin arrows: the flow crosses Π only upwards',color=SEC,fontsize=9.5)
fig.subplots_adjust(left=.01,right=.99,top=.83,bottom=.10,wspace=.03)
fig.savefig(os.path.join(OUT,'lemma4.png'),dpi=130); fig.savefig(os.path.join(OUT,'lemma4.svg')); print('lemma4 ok')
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
        q=a*s[-1]; f=lambda u:np.array([np.interp(u,s,C[:,0]),np.interp(u,s,C[:,1])]); head(ax,f(q-.02),f(q+.05),c_,z=z+2,s=15)
fig,ax=plt.subplots(figsize=(13.6,8.2),facecolor='white'); ax.axis('off'); ax.set_aspect('equal'); ax.set_xlim(-2.25,4.75); ax.set_ylim(-2.1,2.05)
I,J=np.array([0.,-.14]),np.array([2.6,.14])          # I and I' (=J); the separatrix of I' passes above that of I
Lh,Lv=1.75,1.55
# separatrices of I and I' (grey)
for P,at in (([(I[0]+1.95,I[1]),tuple(I)],(.42,)),([(I[0]-Lh,I[1]),tuple(I)],(.35,)),([(J[0],J[1]+Lv-.14),tuple(J)],(.4,)),([(J[0],-Lv),tuple(J)],(.33,)),([tuple(J),(J[0]-1.95,J[1])],(.62,)),([tuple(J),(J[0]+Lh,J[1])],(.6,))): line(ax,P,SEC,1.4,at=at,z=3)
top,bot=Lv,-Lv
E=[(J[0]-.16,bot),(J[0]-.16,.0),(.30,.0),(.30,top)]; line(ax,E,INK,3.2,at=(.12,.52,.9),z=6,r=.2)
E2=[(-Lh,I[1]-.44),(-.44,I[1]-.44),(-.44,bot)]; line(ax,E2,BLUE,2.6,at=(.3,.85),z=5)
E3=[(J[0]+.40,top),(J[0]+.40,J[1]+.40),(J[0]+Lh,J[1]+.40)]; line(ax,E3,ORANGE,2.6,at=(.25,.82),z=5)
dash=(0,(4,2))
w1=[tuple(I),(0,top)]; w2=[(-Lh,I[1]-.20),(-.20,I[1]-.20),(-.20,bot)]; w3=[(J[0]-.25,bot),(J[0]-.25,-.07),(.15,-.07),(.15,top)]
for P,at in ((w1,(.62,)),(w2,(.3,.85)),(w3,(.10,.50,.9))): line(ax,P,BLUE,1.6,dash,at,7,r=.2)
v1=[tuple(I),(0,bot)]; v2=[(J[0]-.72,bot),(J[0]-.72,-.42),(.42,-.42),(.42,bot)]
for P,at in ((v1,(.62,)),(v2,(.12,.5,.88))): line(ax,P,SEC,1.6,dash,at,7,r=.3)
for p,t,o in ((I,'I',(-13,12)),(J,'I′',(16,-13))): ax.plot(*p,'o',ms=11,mfc=INK,mec='white',mew=1.5,zorder=10); ax.annotate(t,p,xytext=o,textcoords='offset points',ha='center',va='center',fontsize=14,fontweight='bold',color=INK,zorder=11)
T=lambda x,y,s,c_=INK,ha='center',fs=11,**k: ax.text(x,y,s,color=c_,ha=ha,va='center',fontsize=fs,zorder=12,**k)
T(.30,top+.13,'E',fontweight='bold',fs=13); T(.13,top+.13,'w³',BLUE); T(-.04,top+.13,'w¹',BLUE); T(.14,top+.34,'to S₁',SEC)
T(-Lh-.10,I[1]-.44,'E₂',BLUE,'right',13); T(-Lh-.10,I[1]-.19,'w²',BLUE,'right'); T(-Lh-.10,I[1]+.03,'from M',SEC,'right')
T(J[0]+.40,top+.13,'E₃',ORANGE,fs=13); T(J[0]-.02,top+.13,'from S₁',SEC,'right'); T(J[0]+Lh+.08,J[1],'to M′',SEC,'left'); T(J[0]+Lh+.08,J[1]+.40,'E₃',ORANGE,'left',13)
T(-.46,bot-.13,'E₂',BLUE,fs=13); T(-.21,bot-.13,'w²',BLUE); T(.02,bot-.13,'w₂',SEC); T(-.2,bot-.36,'to S₂',SEC)
T(J[0]-.13,bot-.13,'E',fontweight='bold',fs=13); T(J[0]-.32,bot-.13,'w³',BLUE); T(J[0]-.73,bot-.13,'w₂',SEC); T(J[0]-.35,bot-.36,'from S₂',SEC)
# distances
def dist(a,b,txt,off,c_=INK):
    ax.annotate('',xy=a,xytext=b,arrowprops=dict(arrowstyle='<->',color=c_,lw=1,shrinkA=0,shrinkB=0,mutation_scale=8),zorder=12); m=(np.array(a)+np.array(b))/2; ax.annotate(txt,m,xytext=off,textcoords='offset points',ha='center',va='center',fontsize=11,color=c_,zorder=12)
dist((J[0]-.16,-1.12),(J[0],-1.12),'x₁',(22,0)); dist((.52,I[1]),(.52,0),'x₂',(0,19)); dist((-1.25,I[1]),(-1.25,I[1]-.44),'y₁',(-11,-9)); dist((J[0],1.15),(J[0]+.40,1.15),'z₁',(0,11))
T(1.30,-1.05,'region ℛ around the\nantisaddle of f₂₃:\nw₂ is trapped',SEC,fs=10)
T(1.45,.95,'f₁₂',SEC,fs=12); T(-1.0,.85,'f₁',SEC,fs=12); T(J[0]+1.1,-.85,'f₂',SEC,fs=12); T(1.30,-1.55,'f₂₃',SEC,fs=12)
T(-1.35,-1.25,'outer side',SEC,fs=10,style='italic'); T(J[0]+1.35,1.25,'outer side',SEC,fs=10,style='italic')
fig.text(.02,.955,'Passages near I and I′ in the proof of Proposition 5',fontsize=12.5,fontweight='bold',color=INK); fig.text(.02,.925,'schematic; the distances are exponentially small in the proof.  Levels: x₁, x₂ have the level η,  y₁, z₁ the level η/2',color=SEC,fontsize=10)
fig.text(.02,.03,'grey: separatrices of I and I′     w¹, w², w³: successive arcs of the separatrix w, which winds onto γ = E∪E₁∪E₂     dashed grey w₂: the other outgoing separatrix of I',color=SEC,fontsize=10)
fig.subplots_adjust(left=.01,right=.99,top=.92,bottom=.06)
fig.savefig(os.path.join(OUT,'prop5.png'),dpi=120); fig.savefig(os.path.join(OUT,'prop5.svg')); print('prop5 ok')
