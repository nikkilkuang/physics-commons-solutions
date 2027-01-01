Stored solutions, one JSON record per line, one file per run (TAG.jsonl). All quantities are in units of the AdS radius with G5=1 absorbed (S means G5 S, etc.).

Rings (ringpath.py), Saturns (saturnpath.py), rings held by a strut (ringstrut.py, files STR*):
  kap, O1, O2     surface gravity kappa=2 pi T and horizon angular velocities (input of the solver)
  S, J1, J2       from horizon integrals;  Saturns also Sr,J1r,J2r (ring component) and Sc,J1c,J2c (hole)
  kerr            relative error of the surface gravity recomputed from the solution
  xi2             largest value of xi^a xi_a (DeTurck vector) on the grid; z = xi2*min(1,S^(2/3)) is the accuracy variable of the text
  axes            conical defects (relative deviation of the period from 2 pi) on the axes: outer phi axis, inner phi axis, psi axis (Saturns: five pieces)
  a, nu           parameters of the ring coordinates (y_h=-1/nu); Saturns also uc (hole horizon) and um (patch boundary)
  n               numbers of grid points; rims: inner and outer radius data of the ring; spin: 1 = J2 off, 2 = J2 on
  L (STR* only)   conical defect of the disk inside the ring, period 2 pi exp(-L/2)
Limit Omega1 -> 1 (nullpath.py):
  kap, O2; Se=lim (Omega1-1) S, f=lim (Omega1-1)^2 J1, J2e=lim (Omega1-1) J2; w, Yh gauge parameters; ratio: S/S* computed with the direct f

A run stops when it leaves the accuracy range or its time limit.  Tables and fits use the records with kerr<1e-3, z<0.01 and axes<5e-3 up to the first record of a run that violates these limits with z<0.1 (tables6.py: XC, ZC, AXC);
limit solutions: kerr<4e-3 (limit_table.py).  The runs with two spins contain 12 solutions with O2=0 (start points); sec6_numbers.txt counts them as doubly spinning (1417), the text does not (1405).  E is not stored: it follows from the first law on the net of all runs (phi_net.py, tables6.py).

Names: L, M15, U, V, I, A, B: rings with one spin; S1xx..S2xx, K, X (also XR), Z105: rings with two spins (number = 100 Omega1); T, TS, TK, SA, S1..S21: black Saturns; Q*, W*, ZA*, A140, A150, A170, A200, A240, A280, A350: solutions repeated on other
grids, used only in resolution.py; STR*: rings held by a strut; LT*, Y*, Z05..Z15j, LB, M3: limit strings (LT117, LT118: Omega2 lowered at fixed kappa; QT115: one solution on a finer grid).  The column "kind" of runs.txt says what every run is.

runs.txt        start, options and path of every run used in the tables or in resolution.py
start/          states from which runs were started, and last states of the first runs (numpy .npz, read by Ring.load, Saturn.load, NRing.load)
states/         27 rings and Saturns at maxima and cold ends of lines (input of check_local.py; not one for every line), and limit strings lim_* (input of limit_inner.py).  The .npz files contain the metric functions on the grid and the parameters, not the reference metric;
                when a state is loaded, its own metric is the reference metric, so xi^2 is zero by construction until it is solved again (ringpath.py does this).  Load a state with the value of LOGV
                stored in it (entry logv; environment variable LOGV): with the other choice the interpolation between the nodes differs, S changes by up to 3e-4 and the kappa error looks up to 8 times larger
checks/         output of the check and test scripts
rows_*.json     cache of the rows computed by tables6.py (recreated when missing or when a data file is newer)
flat_saturn.json exact flat equilibrium Saturns used by foldsat.py (recreated when missing)
*.txt           output of the scripts of the same name (tables6, foldline, folddbl, foldsat, resolution, limit_table, limit, limit_inner, thin_own, m10, sec6_numbers, strut_table, cold_ring_holes, check_energy)
