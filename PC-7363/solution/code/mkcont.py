"""Job list of the continuum campaign. usage: mkcont.py name spec a0 Qc plist Ulist seeds burn meas out  (comma lists)"""
import sys
name, spec, a0, Qc, ps, Us, ns, burn, meas, out = sys.argv[1:11]
for p, U in zip(ps.split(","), Us.split(",")):
    for sd in range(1, int(ns)+1):
        for dq in (.045, .027, .009, -.009, -.027, -.045): print(name, spec, p, round(float(Qc)+dq, 4), a0, U, burn, meas, sd, out)
