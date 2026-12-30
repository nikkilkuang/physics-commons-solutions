"""with-lambda constant on exact SdS when Theta uses the cut-off of the text, chi(rho/(4m)) with rho = (r-m+sqrt(r^2-2mr))/2, instead of chi(r/(8m)) of the script."""
import numpy as np, own_singvals as o
base=o.chi
def run(mm,nu,nel,p):
    o.chi=lambda t: base(((t*mm)-mm+np.sqrt(np.maximum((t*mm)**2-2*mm*(t*mm),0)))/2/(4*mm))      # called with t=R/(1*mm)
    try: return o.run(mm,nu,nel,p,8,chi_nodes=(4*(1+1/8)**2,8*(1+1/16)**2),chifac=1.)
    finally: o.chi=base
for nu in (-0.5,-0.1):
    for mm in (1e-3,1e-5):
        for nel,p in ((1,16),(1.5,20)):
            s=run(mm,nu,nel,p); print(f'nu={nu} m={mm:.0e} dim={s[4]}: without {1/s[0]:.4e}; with lambda (cut-off of the text) 1/s1={1/s[2]:.4f}; incl. |lambda|: {1/s[3]:.4f}')
