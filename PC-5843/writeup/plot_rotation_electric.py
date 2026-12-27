"""Plot the minimal-theory reference count and the three solutions of (1055)."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

from check_stu_rotation_threshold import critical_coefficients, critical_direction, speed


def main():
    h = u = 3.0
    critical_slope, critical_e, critical_w = critical_direction(h,u)
    cutoff = -critical_slope
    transition = 27.0
    samples = np.r_[np.linspace(12+8*np.sqrt(3)+1e-5,transition,460),
                    np.linspace(transition+1e-7,critical_e-1e-9,310)]
    lower,upper = [],[]
    ymax = 330
    for e in samples:
        c = e/4-u
        zeros = sorted(x.real for x in np.roots(critical_coefficients(h,u,c))
                       if abs(x.imag)<1e-8 and x.real>0)
        assert len(zeros)==2
        lower.append((speed(zeros[0],c,h,u)-1)/2)
        upper.append((speed(zeros[1],c,h,u)-1)/2 if e>transition else ymax)
    samples=np.r_[samples,critical_e]
    lower=np.r_[lower,cutoff]
    upper=np.r_[upper,cutoff]

    teal,blue,amber,ink,grid = "#29766f","#cbe5e5","#a64c18","#192c37","#d4dfe2"
    plt.rcParams.update({"font.size":10,"axes.labelsize":11,"axes.titlesize":12,
                         "axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#66808b","axes.labelcolor":ink,"text.color":ink,
                         "xtick.color":ink,"ytick.color":ink,"axes.unicode_minus":True})
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10.5,4.1),layout="constrained")
    ax.fill_between(samples,lower,np.minimum(upper,ymax),where=lower<ymax,
                    color=blue,interpolate=True,zorder=1)
    ax.plot(samples,lower,color=teal,linewidth=1.8)
    clip=np.array((samples>transition)&(upper<ymax))
    ax.plot(samples[clip],upper[clip],color=teal,linewidth=1.8)
    ax.scatter([critical_e],[cutoff],s=22,color=teal,zorder=4)
    ax.annotate("critical direction",xy=(critical_e,cutoff),xytext=(26.63,76),
                arrowprops={"arrowstyle":"-","color":teal},color=ink,fontsize=9)
    ax.text(26.83,261,"3 models",color="#174d4c",ha="center",weight="bold")
    ax.text(26.24,160,"1 model",ha="center")
    ax.scatter([27],[128],s=31,facecolor=amber,edgecolor="white",linewidth=0.7,zorder=5)
    ax.set(xlim=(26.15,27.30),ylim=(58,ymax),xlabel=r"Squared maximum electric strength  $d_+^2/g^2$",
           ylabel=r"Negative rotation slope  $-R$",title="Number of regular CCLP references")
    ax.set_xticks([26.2,26.4,26.6,26.8,27,27.2])
    ax.grid(axis="y",color=grid,linewidth=0.6,zorder=-1)
    ax.set_axisbelow(True)

    def magnitude(w):
        return (3*(w**3+4*w*w+31*w+108)/(w*np.abs(w-1)*np.sqrt(w*w+2*w+33))-1)/2
    for interval in ((0.22,0.998),(1.002,1.55)):
        z=np.linspace(*interval,550)
        bx.plot(z,magnitude(z),color=teal,linewidth=2)
    roots=[brentq(lambda w:magnitude(w)-128,left,right) for left,right in
           ((0.1,0.5),(0.5,0.95),(1.01,2))]
    bx.axhline(128,color=amber,linewidth=1.2,linestyle="--")
    bx.scatter(roots,[128]*3,s=35,color=amber,edgecolor="white",linewidth=0.7,zorder=4)
    bx.axvline(1,color=grid,linewidth=1,linestyle=":")
    bx.text(1,191,r"$S=L$",ha="center",color="#59707b",fontsize=9)
    bx.set(xlim=(0.22,1.54),ylim=(75,205),xlabel=r"Horizon parameter  $w=LS-h$",
           ylabel=r"Negative rotation slope  $-R$",title=r"Three intersections at $d_+^2/g^2=27$")
    bx.set_yticks([80,100,128,150,175,200])
    bx.grid(axis="y",color=grid,linewidth=0.6)
    bx.set_axisbelow(True)
    fig.align_ylabels()
    target=Path(__file__).resolve().with_name("rotation_electric_count.png")
    fig.savefig(target,dpi=220,facecolor="white")
    plt.close(fig)
    print(target)


if __name__=="__main__":
    main()
