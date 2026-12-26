"""Run only clifford_checks() of the run's solution/charged_bound.py: the zero Lichnerowicz matrices, the formal
adjoint and the four boundary eigenvalues used for (56). The function is the run's, unchanged.

Written for this submission (PC-4671). The run's own main block also runs order_checks() and sphere_checks(), which
concern the two-sphere and mixed diagrams; they are not claimed and are not run here.
Usage (from verify/): python -B charged_bound_core.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "solution"))
import charged_bound  # noqa: E402

charged_bound.clifford_checks()
