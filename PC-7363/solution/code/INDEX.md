# Index of the scripts (sections refer to ../solution.md)

Every script prints or contains its usage in the first lines. Scripts that measure something append one JSON line per result to the output file given on the command line.

**Kernels (C, called through ctypes)**
pd.c population dynamics for (R); bl.c bounds B_l; blx.c one generation with perturbed messages (for fullgrad.py); mc.c Monte Carlo on graphs; pd_v2.c first version of pd.c, which draws neighbours with replacement (only for the window-bias test of Sec. 4). pdlib.py and blib.py are the Python drivers of pd.c and bl.c; optlib.py keeps populations between calls (ascents of Sigma_d).

**Thresholds and complexities at fixed overlap**
qrun.py one overlap value of one weight; qfit.py fold (alpha_d, Sigma_d) from the rows of qrun.py; mkfinal.py job list of table 5.1; quick_check.py the main numbers of table 5.1 in about a minute.

**Explicit families at p = 200 (5.2, 5.3)**
contactmax.py positions of the two maxima in the contact family; surf.py designs of the four-parameter family; surffit.py response surfaces and their maximizers; boxfit.py, boxtop.py, boxjobs.py with the argument p200: maximizers over the whole parameter box (see 6.1); polish.py ascent of Sigma_d with all bins free (weight fS).

**All weights at p = 200 (5.4)**
bound0.py maximum of the explicit bound B_0; ubmax.py maximum of B_l, l >= 1; maskscan.py maximum of B_0 with empty bins; ballsearch.py and segball.py search from the boundary of the ball outside which B_0 is below a given level; kkt0.py stationarity of the maximizer; holetest.py single bins emptied; ubline.py B_l between two end points; interval.py bounds of Sigma_d for all weights with alpha_d >= a; holed.py diluted flat weights; mkmix.py the same with a contact peak; mkeps.py strictly positive versions; fixa.py ascent of Sigma at fixed alpha on the fixed point; fixval.py Sigma of a stored weight at fixed alpha; evalfix.py the same for stored iterates of fixa.py; concav.py Sigma along segments between weights.

**First-order test (5.5)**
gradcheck.py gradients of alpha_d and Sigma_d from (G2); t_grad.py the same in the contact family; gradtest.py comparison with the slopes of table 5.2.

**Bounded functions on the circle (6.1)**
cfam.py the family (F); csurf.py and csurffit.py response surfaces (two regions); boxfit.py maximizers over the whole parameter box from all members simulated (raw folds, surfaces over the whole box, local surfaces), boxtop.py further designs where a fit predicts a large value, boxjobs.py job list for the direct runs of the candidates, boxfiner.py their change from p = 800 to 1600, a linear model of this change and its predictions for the members without a direct run; fitdeg.py effect of the fit (parabola, quartic, cubic without the outer overlaps) on every threshold and complexity of the tables (Sec. 4) and on the two small differences in 6.1; mkcont.py job list and cont_report.py extrapolation in 1/p^2; famb.py largest B_3 over the whole parameter box; famd.py the same bound without log p, for p -> infinity; perc.py percolation of contact edges (8).

**All weights on finer grids (6.2)**
maskscan.py random and soft patterns; maskevol.py directed search; maskopt.py annealed patterns; optscan.py, roughscan.py, holescan.py, blockscan.py B_l of rough weights without optimization; mkstart3.py and mkstart5.py starts for the ascents of B_3; kscan.py largest B_3 for every number of empty pairs; ubmax.py these ascents; localmax.py Newton steps in 9 to 12 smooth directions; fullgrad.py derivative of B_l with respect to all bins, including the dependence of P_l on f (Sec. 4), check_fullgrad.py exact test of this formula by enumeration, fullgrad_small.py test of the population code in small models; fullgrad_eps.py dependence of the implicit responses on the replacement fraction eps (reason for the extrapolation in fullgrad.py); ubfull.py ascent over all bins with it; rough3.py derivative in random bin-to-bin directions by finite differences (test of fullgrad.py); pat3.py comparison of annealed patterns of empty bins by their B_3; swapstat.py change of B_l when single empty pairs are moved, added or refilled at fixed local average of the weight (pattern.py); reopen.py effect of refilling the empty bins; plant.py planted start at fixed alpha.

**Other angles (7)**
qang.py thresholds; maskscan.py, holed.py, mkeps.py as above.

**Checks (table in Sec. 4)**
check_bound.py, check_convex.py, check_identity.py theorem and identities by exact enumeration; indep.py independent numpy code for (R); check_ref.py a second one against pd.c after a few iterations; depth.py separate numpy code for B_l; bound_check.py, bcheck_fine.py, bcheck_more.py comparison of the codes for B_l; bl_conv.py B_l against Sigma of the fixed point; decay.py, decay2.py planted start at fixed alpha; wtest.py window size; t_G.py, t_bounds.py tests of the kernels; arearule.py dSigma = -e dalpha; fullcurve.py, fullreport.py lower branch and area rule; scan_Q.py search for further branches; mcrun.py Monte Carlo; extract_fopt.py, extract_sigma.py published weight and complexity curves read off the vector figures.

**Tables and figure**
soltables.py the tables of solution.md; tables.py listing with more digits; figure.py the figure; job.sh and run_to.sh run one job of a list and keep its log.
