#!/usr/bin/env python3
"""Schematic figure for solution.md: (a) double eye (set T), (b) the nine connections (set T'), (c) hidden pair (set Sigma).
Static drawing with splines through hand-chosen control points; offsets in (c) are exaggerated (in reality exp(-eta)).
Usage: python3 make_figures.py   -> ../figures/geometry.png, geometry.svg"""
import os, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch
INK,SEC,GRID,BLUE,ORANGE='#191919','#666666','#c9c9c9','#257de0','#f47230'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
def curve(P,n=60):           # centripetal Catmull-Rom spline through the points P
    P=np.array(P,float)
    if len(P)==2: return np.linspace(P[0],P[1],n)
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1:i+3]; t0=0; t1=t0+np.linalg.norm(p1-p0)**.5; t2=t1+np.linalg.norm(p2-p1)**.5; t3=t2+np.linalg.norm(p3-p2)**.5
        t=np.linspace(t1,t2,n)[:,None]
        A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1; A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2; A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
        B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2; B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3
        out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    return np.vstack(out)
def bez(a,b,c,d,n=9):
    t=np.linspace(0,1,n)[:,None]; a,b,c,d=map(np.array,(a,b,c,d)); return [tuple(r) for r in (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t**2*c+t**3*d]
def draw(ax,P,c=INK,lw=2,arrow=.5,ls='-',z=3):
    C=curve(P); ax.plot(C[:,0],C[:,1],color=c,lw=lw,ls=ls,zorder=z,solid_capstyle='round')
    for a in np.atleast_1d(arrow if arrow is not None else []):
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; k=min(np.searchsorted(s,a*s[-1]),len(C)-3); 
        ax.annotate('',xy=C[k+2],xytext=C[k],arrowprops=dict(arrowstyle='-|>',color=c,lw=0,mutation_scale=15,shrinkA=0,shrinkB=0),zorder=z+1)
    return C
def dot(ax,p,txt,off,saddle=True):
    ax.plot(*p,'o' if saddle else 's',ms=8,mfc=INK if saddle else 'white',mec='white' if saddle else SEC,mew=1.5,zorder=8)
    if txt: ax.annotate(txt,p,xytext=off,textcoords='offset points',ha='center',va='center',color=INK if saddle else SEC,fontsize=11,zorder=9)
def setup(ax,title,sub):
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-.36,1.36); ax.set_ylim(-.60,.60)
    ax.set_title(title,loc='left',color=INK,fontsize=12,fontweight='bold',pad=20); ax.text(0,1.015,sub,transform=ax.transAxes,color=SEC,fontsize=9.5,va='bottom')
fig,axs=plt.subplots(1,3,figsize=(17,5.0),facecolor='white')
# ---------------- (a)
ax=axs[0]; setup(ax,'(a)  α∈𝐓: the double eye'.replace('𝐓','T'),'two six-sector saddles p, q joined by three connections')
X=np.linspace(0,1,9)
for h,name,d in ((.42,'κ₁',1),(0,'κ₂',-1),(-.42,'κ₃',1)):
    P=[(x,4*h*x*(1-x)) for x in X]; P=P if d==1 else P[::-1]
    draw(ax,P); ax.annotate(name,(.5,h),xytext=(0,12),textcoords='offset points',ha='center',color=INK,fontsize=12)
for s,x0 in ((-1,0),(1,1)):
    for k,(dy,inn) in enumerate(((.26,None),(0,None),(-.26,None))):
        far=(x0+s*.30,dy); inn=(s==-1 and dy!=0) or (s==1 and dy==0)
        P=[(x0,0),(x0+s*.16,dy*.62),far]; draw(ax,P[::-1] if inn else P,c=SEC,lw=1.3,arrow=.55)
dot(ax,(0,0),'p',(-3,17)); dot(ax,(1,0),'q',(3,17)); dot(ax,(.5,.2),'N₁₂',(20,0),False); dot(ax,(.5,-.2),'N₂₃',(20,0),False)
# ---------------- vertices for (b),(c)
M,S1,I=(-.02,-.02),(.14,.17),(.30,-.02); I2,S2,M2=(.70,.02),(.86,-.17),(1.02,.02)
ax=axs[1]; setup(ax,"(b)  α∈T′: both saddles split, nine connections",'each of the four triangles contains one antisaddle')
draw(ax,[I,S1]); draw(ax,[S1,M]); draw(ax,[M,I]); draw(ax,[I2,M2]); draw(ax,[M2,S2]); draw(ax,[S2,I2])
draw(ax,bez(S1,(.36,.50),(.62,.56),I2)); draw(ax,[I2,(.5,0),I]); draw(ax,bez(I,(.38,-.56),(.64,-.50),S2))
for P in ([S1,(.02,.29),(-.12,.40)][::-1],[M,(-.14,-.12),(-.28,-.22)][::-1],[M,(-.16,.01),(-.32,.03)],[S2,(.98,-.29),(1.12,-.40)],[M2,(1.16,.12),(1.28,.22)],[M2,(1.16,-.01),(1.32,-.03)][::-1]): draw(ax,P,c=SEC,lw=1.3,arrow=.6)
for p,t,o in ((M,'M',(-8,15)),(S1,'S₁',(21,-2)),(I,'I',(15,-7)),(I2,'I′',(-15,8)),(S2,'S₂',(-21,2)),(M2,'M′',(10,-16))): dot(ax,p,t,o)
for p,t,o in (((.14,.045),'',(0,0)),((.5,.2),'N₁₂',(20,0)),((.5,-.2),'N₂₃',(20,0)),((.86,-.045),'',(0,0))): dot(ax,p,t,o,False)
# ---------------- (c)
ax=axs[2]; setup(ax,'(c)  α∈Σ: the hidden pair with common edge E','offsets exaggerated; the dashed separatrix w of I winds onto γ')
E=[S2,(.79,-.10),(.66,-.075),(.5,0),(.34,.075),(.21,.10),S1]
E2=[M,(.12,-.045),(.27,-.115),(.38,-.27),(.52,-.41),(.70,-.34),S2]; E1=[S1,M]
E3=[S1,(.30,.34),(.48,.41),(.62,.27),(.73,.115),(.88,.045),M2]; E4=[M2,S2]
cE,c1,c2,c3,c4=[curve(P) for P in (E,E1,E2,E3,E4)]
for loop,col in ((np.vstack([cE,c1,c2]),BLUE),(np.vstack([cE,c3,c4]),ORANGE)): ax.add_patch(PathPatch(Path(loop),fc=col,ec='none',alpha=.10,zorder=1))
draw(ax,E1,BLUE,2.4); draw(ax,E2,BLUE,2.4,(.35,.75)); draw(ax,E3,ORANGE,2.4,(.3,.72)); draw(ax,E4,ORANGE,2.4); draw(ax,E,INK,3,(.22,.55,.84))
w=[I,(.24,.05),(.155,.105),(.085,.07),(.05,.015),(.13,-.022),(.262,-.078),(.34,-.17),(.43,-.30),(.54,-.36),(.68,-.295),(.76,-.18),(.68,-.115),(.56,-.055),(.44,.005)]
draw(ax,w,BLUE,1.4,(.12,.45,.9),ls=(0,(4,2)),z=5)
for p,t,o in ((M,'M',(-8,15)),(S1,'S₁',(-2,16)),(I,'I',(13,-5)),(I2,'I′',(13,-4)),(S2,'S₂',(4,-16)),(M2,'M′',(8,15))): dot(ax,p,t,o)
for p in ((.50,.22),(.50,-.19),(.175,.012),(.865,-.045)): dot(ax,p,'',(0,0),False)
ax.annotate('E',(.5,0),xytext=(3,12),textcoords='offset points',color=INK,fontsize=12,fontweight='bold',ha='center')
ax.annotate('γ′ = E∪E₃∪E₄, repelling',(.50,.41),xytext=(0,14),textcoords='offset points',color=INK,ha='center'); ax.annotate('γ = E∪E₁∪E₂, attracting',(.50,-.41),xytext=(0,-16),textcoords='offset points',color=INK,ha='center')
for x,y,c in ((.235,.462,ORANGE),(.235,-.470,BLUE)): ax.plot([x-.05,x-.005],[y,y],color=c,lw=4,solid_capstyle='butt')
ax.annotate('w',(.68,-.295),xytext=(-2,14),textcoords='offset points',color=INK,fontsize=11)
fig.text(.012,.025,'● saddle (index −1; six-sector saddle in (a))     □ antisaddle (index +1)     grey: separatrices leaving the neighbourhood',color=SEC,fontsize=9.5)
fig.subplots_adjust(left=.01,right=.99,top=.84,bottom=.07,wspace=.02)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','figures'); fig.savefig(os.path.join(out,'geometry.png'),dpi=130); fig.savefig(os.path.join(out,'geometry.svg')); print('ok')
