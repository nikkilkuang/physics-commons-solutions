import own_glued_onehole as o
for nu in (-0.5,-0.1):
    for mm in (1e-3,1e-5,1e-6):
        for nel,P0 in ((1.5,16),(2.5,20),(4,20)):
            s0,s1,dim,Es=o.run(mm,nu,nel,P0,'w')
            print(f'norm=w nu={nu} m={mm:.0e} dim={dim}: s0={s0:.4e} s0/m^2={s0/mm**2:.3f} 1/s0={1/s0:.3e}; with lambda s1={s1:.5f} 1/s1={1/s1:.3f}',flush=True)
