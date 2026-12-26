"""Run only the three checks of the run's solution/mixed_energy.py that proof.md uses for (92)-(93):
clifford(), stress() and electric_operator_jets(). The functions are the run's, unchanged.

Written for this submission (PC-4671). The run's own main block also runs mixed_topologies(), lens_and_fans(),
limits_on_more_rods() and reference_bound(), which concern results that are not claimed; they are not run here.
Usage (from verify/): python -B mixed_energy_core.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "solution"))
import mixed_energy  # noqa: E402

mixed_energy.clifford()
mixed_energy.stress()
mixed_energy.electric_operator_jets()
