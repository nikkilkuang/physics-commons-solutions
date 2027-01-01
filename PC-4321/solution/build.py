#!/usr/bin/env python3
"""Assemble solution.md from parts/."""
import os
d=os.path.dirname(os.path.abspath(__file__)); order=['00_header.md','A_counterexample.md','E_cohomogeneity_one.md','D_zero_dipole_nogo.md','B_zero_dipole.md','C_rigidity.md','F_global_rings.md','G_families.md','H_zero_dipole.md','J_local_rigidity.md','K_magnetic_rings.md','L_reflection_symmetry.md','M_zero_dipole_minimal.md','N_numerics.md','99_reproduce.md']
open(os.path.join(d,'solution.md'),'w').write('\n\n'.join(open(os.path.join(d,'parts',f)).read().rstrip() for f in order)+'\n'); print('solution.md written')
