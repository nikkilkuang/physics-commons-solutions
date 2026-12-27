"""Plot the complete inhomogeneous minimal horizon area inverse."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq


def saturation_data(root):
    lower = root*(3*root+3)/(root**3+1)
    w = (3*root**2-3)/(root**3+1)
    peak = 4*(3+root+lower)-w*w
    return peak, np.sqrt(peak)/(root*(root-lower))


def main():
    teal, ink = "#176b69", "#1b303c"
    blue, gold, grid = "#cbe4e2", "#a64c18", "#d2dce0"
    plt.rcParams.update({"font.size":10, "axes.labelsize":11, "axes.titlesize":12,
                         "axes.spines.top":False,"axes.spines.right":False,
                         "axes.edgecolor":"#657982","axes.labelcolor":ink,"text.color":ink,
                         "xtick.color":ink,"ytick.color":ink})
    fig,(ax,bx) = plt.subplots(1,2,figsize=(11,4.3),layout="constrained")
    peak0=np.linspace(24,27,340)
    s=np.linspace(2.000001,7.1,1100)
    e1,vol1=saturation_data(s)
    peaks=np.r_[peak0,e1]
    top=np.r_[np.full(peak0.size,10000.),vol1]
    lower=16*np.sqrt(peaks)/(peaks-3)**2
    ax.fill_between(peaks,0.015,lower,color="#ecf0f0",zorder=0)
    ax.fill_between(peaks,lower,top,color=blue,zorder=0)
    ax.plot(peaks,lower,color="#849999",lw=1.05)
    ax.plot(e1,vol1,color=teal,lw=2.1)
    cusp=brentq(lambda x:saturation_data(x)[0]-28,2.001,6)
    ax.scatter([28],[saturation_data(cusp)[1]],s=24,color=teal,zorder=4)
    ax.annotate("sharp bound",xy=(28,saturation_data(cusp)[1]),xytext=(30.0,2.0),
                arrowprops={"arrowstyle":"-","color":teal},color=teal,fontsize=9)
    ax.scatter([36],[0.2],s=32,color=gold,zorder=4)
    ax.annotate("measured pair",xy=(36,.2),xytext=(36.7,.37),fontsize=9,
                arrowprops={"arrowstyle":"-","color":gold},color=gold)
    ax.text(31,.05,"1 model",ha="center")
    ax.text(27.0,.33,"2 models",ha="center",weight="bold",color=teal)
    ax.text(35.5,1.1,"no horizon",ha="center",color="#526670")
    ax.set(yscale="log",xlim=(24,41),ylim=(.032,4),
           xlabel=r"Squared peak electric strength  $e=d_+^2/g^2$",
           ylabel=r"Horizon area  $g^3|\mathcal{H}|/\pi^2$",
           title="Minimal theory on the sphere cover")
    ax.set_yticks([.04,.1,.2,.5,1,2,4],["0.04","0.1","0.2","0.5","1","2","4"])
    ax.grid(axis="y",color=grid,lw=.5,zorder=-1)
    ax.set_axisbelow(True)

    def measured(S):
        return 12+8*S-120/S-(S*S-33)**2
    crit=brentq(lambda S:8+120/S**2-4*S*(S*S-33),np.sqrt(33),6.4)
    roots=[brentq(lambda S:measured(S)-36,*region)
           for region in [(np.sqrt(30),crit),(crit,6.4)]]
    xx=np.linspace(np.sqrt(30),6.3,720)
    bx.plot(xx,measured(xx),color=teal,lw=2)
    bx.axhline(36,color=gold,ls="--",lw=1.1)
    bx.scatter(roots,[36,36],s=32,color=gold,zorder=4)
    bx.annotate(r"$R>1$",xy=(roots[0],36),xytext=(roots[0]-.07,37.65),
                arrowprops={"arrowstyle":"-","color":ink},ha="center")
    bx.annotate(r"$R<-1$",xy=(roots[1],36),xytext=(roots[1]+.07,37.65),
                arrowprops={"arrowstyle":"-","color":ink},ha="center")
    bx.set(xlim=(5.48,6.24),ylim=(29,39.3),
           xlabel=r"Larger root of the horizon cubic  $S$",
           ylabel=r"Squared peak in the area inverse  $F_{30}(S)$",
           title=r"Two references at $e=36$ and area $1/5$")
    bx.grid(axis="y",color=grid,lw=.55)
    fig.align_ylabels()
    dest=Path(__file__).resolve().with_name("peak_area_bound.png")
    fig.savefig(dest,dpi=200,facecolor="white")
    plt.close(fig)
    print(dest)


if __name__=="__main__":
    main()
