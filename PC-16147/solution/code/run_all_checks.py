"""Runs every check and every analysis quoted in solution.md from the stored lists and writes the raw output of each to ../data/out/<name>.txt (first line: the command; last line: exit code
and time). The production lists themselves are made by run_windows.py and run_exact.py (section 9 of solution.md).
Only missing outputs are made unless --force is given; --list prints the commands and runs nothing.
usage: run_all_checks.py [--np 8] [--only regular_expression] [--force] [--list]"""
import argparse, os, re, subprocess, sys, time, multiprocessing as mp
D='../data/'; X=D+'exact_d6_'; J=[]
def add(name,cmd): J.append((name,cmd))
# section 2
add('s2_table_posing_paper','table_posing_paper.py')
for d in (6,8,10): add(f's2_classical_d{d}',f'classical.py {d}'); add(f's2_bounds_d{d}',f'dimension_bounds.py {d}'); add(f's2_direct_d{d}',f'dimension_direct.py {d} 9 11'); add(f's2_rigorous_d{d}_434',f'dimension_rigorous.py {d} 4 3 4 1')
add('s2_rigorous_d6_414','dimension_rigorous.py 6 4 1 4 1'); add('s2_rigorous_d6_464','dimension_rigorous.py 6 4 6 4 3')
add('s2_test_rigorous_d6_414','test_dimension_rigorous.py 6 4 1 4 600')
for d,n in ((6,600),(8,300),(10,300)): add(f's2_test_rigorous_d{d}_434',f'test_dimension_rigorous.py {d} 4 3 4 {n}')
for d,T in ((6,14),(8,13),(10,13)): add(f's2_box_d{d}',f'box_counting.py {d} {T}')
# section 3
add('s3_orbits','test_orbits.py'); add('s3_traces','test_traces.py 6'); add('s3_repro_fig6','repro_fig6.py'); add('s3_repro_fig678','repro_fig678.py'); add('s3_kmax_scan','kmax_scan.py'); add('s3_fig6_model','fig6_model.py')
for k,d in ((2000,8),(3000,8),(2000,10),(3000,10),(5000,10)): add(f's3_fig6_model_d{d}_{k}',f'fig6_model.py {k} {d}')
for d,i,k,q,C in ((6,'E','1e5','4,1,4',.7),(6,'T1','9000','3,1,4',.7),(6,'A2','1e6','5,1,4',.7),(8,'T1','1.2e5','3,1,4',.7),(10,'E','5000','3,1,4',.7)): add(f's3_solver_d{d}_{i}_{k}',f'test_solver2.py {d} {i} {k} {q} {C}')
add('s3_lost_zero_newton','test_one_zero.py 6 T1 94927.4812272-0.6794397j 4,1,4 5,1,4'); add('s3_lost_zero_count',f'test_count_full.py 6 T1 94927.4 0.16 0.69 4,1,4 {D}d6_T1_log_4_6.npz')         # the zero that the first list of T1 had lost
add('s3_zeros_A2','test_zeros.py A2 1500'); add('s3_block_A2','test_block.py A2 1e5 4,1,4'); add('s3_shrink_A2','test_shrink.py A2 3,1,6 100,500,1500 0.75')
for i,a,w,q,f in (('A2',1000,3,'3,1,4','full_1e4'),('A2',5000,30,'3,1,4','full_1e4'),('A2',9000,1.5,'3,1,4','full_1e4'),('A2',29972,4,'4,1,4','log_4_6'),('A2',104455,2,'4,1,4','log_4_6'),('E',1000,1.5,'3,1,4','full_1e4'),('E',5000,6,'3,1,4','full_1e4'),
                  ('T1',1000,1.5,'3,1,4','full_1e4'),('T1',5000,6,'3,1,4','full_1e4'),('T2',1000,1.5,'3,1,4','full_1e4'),('T2',5000,6,'3,1,4','full_1e4')): add(f's3_count_{i}_{a}',f'test_count_full.py 6 {i} {a} {w} 0.69 {q} {D}d6_{i}_{f}.npz')
for i,a,b,q,n,f in (('A2',12,300,'3,1,6',100,'full_1e4'),('A2',300,1e4,'3,1,4',300,'full_1e4'),('E',300,1e4,'3,1,4',150,'full_1e4'),('T1',300,1e4,'3,1,4',60,'full_1e4'),('T2',300,1e4,'3,1,4',60,'full_1e4'),('A2',1.1e4,1.2e5,'4,1,4',60,'log_4_6'),('A2',9e5,1.2e6,'5,1,4',8,'log_4_6')):
    add(f's3_polish_{i}_{a:g}',f'test_polish.py 6 {i} {D}d6_{i}_{f}.npz {a:g} {b:g} {q} {n}')
for d,i,k,p,b,w in ((6,'E',1.2e4,'3,1,4','4,1,6',1.5),(6,'T1',1.2e4,'3,1,4','4,1,5',1.5),(6,'T1',1.2e5,'4,1,4','5,1,4',.5),(6,'A2',1.15e6,'5,1,4','6,1,5',.5),(6,'E',1.15e6,'5,1,4','5,1,6',.5),(6,'T2',1.15e6,'5,1,4','6,1,4',.5),
                    (8,'A2',1.15e5,'3,1,4','4,1,5',1.5),(8,'E',1.15e5,'3,1,4','4,1,5',1.0),(8,'T1',1.15e5,'3,1,4','4,1,4',.5),(8,'A2',1.15e6,'4,1,4','5,1,5',.5),(8,'E',1.15e6,'4,1,4','5,1,4',.5),(8,'T2',1.15e6,'4,1,4','5,1,4',.5),
                    (10,'A2',1.15e5,'3,1,4','4,1,5',1.5),(10,'E',1.15e5,'3,1,4','4,1,5',1.0),(10,'T2',1.15e5,'3,1,4','4,1,4',.5),(10,'A2',1.15e6,'4,1,4','5,1,5',.5),(10,'E',1.15e6,'4,1,4','5,1,4',.5)): add(f's6_convergence_d{d}_{i}_{k:.3g}',f'convergence.py {d} {i} {k:g} {p} {b} {w}')
add('s3_joints_A2','test_joints.py 6 A2 1000 12'); add('s3_joints_E','test_joints.py 8 E 5000 8')
for r in ('full_1e4','log_4_6'):
    for i in ('A2','E'):
        if os.path.exists(f'{D}second/d6_{i}_{r}.npz'): add(f's3_compare_wide_{i}_{r}',f'compare_lists.py {D}wide/d6_{i}_{r}.npz {D}second/d6_{i}_{r}.npz --test')
    for i in ('A2','E','T1','T2'):
        if os.path.exists(f'{D}second/d6_{i}_{r}.npz'): add(f's3_compare_second_d6_{i}_{r}',f'compare_lists.py {D}d6_{i}_{r}.npz {D}second/d6_{i}_{r}.npz --test')
for d in (8,10):
    for i in ('A2','E','T1','T2'):
        for r in ('full_1e4','log_4_5','log_5_6','ext_6_7'):
            if os.path.exists(f'{D}second/d{d}_{i}_{r}.npz'): add(f's3_compare_second_d{d}_{i}_{r}',f'compare_lists.py {D}d{d}_{i}_{r}.npz {D}second/d{d}_{i}_{r}.npz --test')
for d in (6,8,10):
    for i in ('A2','E','T1','T2'): add(f's3_shared_joints_d{d}_{i}',f'shared_joints.py --np 3 --only d{d}_{i}_')         # third computation at the joints that both determinations share
add('s3_joint_risk','joint_risk.py')         # lists above K = 1.2e6 without a second determination
add('s3_all_joints_wide_A2','shared_joints.py --all wide/d6_A2_log_4_6 --np 8')         # all joints of the one list whose zeros below Im k = -0.70 have no second determination
for d in (6,8,10):
    for i in ('A2','E','T1','T2'):
        L=f'{d} {i} {D}d{d}_{i}_full_1e4.npz {D}second/d{d}_{i}_full_1e4.npz'; add(f's3_position_errors_d{d}_{i}',f"test_position_errors.py {L} 3,1,4 {dict(A2=12,E=8).get(i,6) if d==6 else 6}"); add(f's3_position_errors_low_d{d}_{i}',f'test_position_errors.py {L} 3,1,6 3 0 300')
# section 4
add('s4_exact_blocks','test_exact.py'); add('s4_translation','test_translation.py')
for i,z in (('A2','20.14321-0.64074j'),('E','14.67193-0.42874j'),('T1','12.49347-0.39607j'),('T2','12.83859-0.49012j')): add(f's4_boundary_values_{i}',f'test_bc.py {i} {z}')
for i,k in (('A2',20),('E',14.3),('T1',12.1),('T2',12.3)): add(f's4_winding_{i}',f'test_exact2.py {i} {k}')
add('s4_full_matrix',f'test_full_matrix.py 0.1 4.9 0.69 {X}A1_0_60.npz {X}A2_0_200.npz {X}E_0_200.npz {X}T1_0_200.npz {X}T2_0_200.npz')
add('s4_henseler_A2',f'test_henseler.py A2 13 22 0.69 {X}A2_0_200.npz'); add('s4_henseler_A1',f'test_henseler.py A1 0.1 8 0.69 {X}A1_0_60.npz'); add('s4_henseler_A1_poles',f'cmp_henseler.py {D}henseler_check_A1_0_20.npz')
add('s3_recompute','test_recompute.py'); add('s3_pairs','test_pairs.py'); add('s3_lists','list_summary.py')
for d in (6,8,10): add(f's3_close_pairs_d{d}',f'close_pairs.py {d} 1e-3')
for d in (6,8,10): add(f's4_exact_vs_semiclassical_d{d}',f'exact_vs_sc.py {d}')
for i,k,q,f,n in (('A2',100,'3,1,6','full_1e4',30),('A2',1000,'3,1,4','full_1e4',30),('A2',9000,'3,1,4','full_1e4',30),('A2',113000,'4,1,4','log_4_6',30),('A2',1.14e6,'5,1,4','log_4_6',12),('E',1000,'3,1,4','full_1e4',30),('T1',1000,'3,1,4','full_1e4',20),('T2',1000,'3,1,4','full_1e4',20)): add(f's4_shift_sensitivity_{i}_{k:g}',f'shift_sensitivity.py 6 {i} {D}d6_{i}_{f}.npz {k:g} {q} {n}')
# the same test in the other sectors and at the other distances
for d,i,k,q,f,n in ((6,'E',113000,'4,1,4','log_4_6',12),(6,'T1',113000,'4,1,4','log_4_6',8),(6,'T2',113000,'4,1,4','log_4_6',8),
                    (8,'A2',1000,'3,1,4','full_1e4',20),(8,'A2',1.14e6,'4,1,4','log_5_6',12),(8,'E',1000,'3,1,4','full_1e4',20),(8,'E',1.14e6,'4,1,4','log_5_6',12),(8,'T1',1000,'3,1,4','full_1e4',12),(8,'T1',1.14e6,'4,1,4','log_5_6',8),(8,'T2',1000,'3,1,4','full_1e4',12),(8,'T2',1.14e6,'4,1,4','log_5_6',8),
                    (10,'A2',1000,'3,1,4','full_1e4',20),(10,'A2',1.14e6,'4,1,4','log_5_6',12),(10,'E',1000,'3,1,4','full_1e4',20),(10,'E',1.14e6,'4,1,4','log_5_6',12),(10,'T1',1000,'3,1,4','full_1e4',12),(10,'T1',1.14e6,'4,1,4','log_5_6',8),(10,'T2',1000,'3,1,4','full_1e4',12),(10,'T2',1.14e6,'4,1,4','log_5_6',8)): add(f's4_shift_sensitivity_d{d}_{i}_{k:g}',f'shift_sensitivity.py {d} {i} {D}d{d}_{i}_{f}.npz {k:g} {q} {n}')
# the first correction to the semiclassical spectrum, computed with the true operator
for d in (6,8,10):
    add(f's4_first_two_d{d}',f'first_correction.py two {d}')
    for i in ('A2','E','T1','T2'):
        add(f's4_first_exact_d{d}_{i}',f"first_correction.py exact {d} {i} {'4,1,4' if i=='A2' else '3,1,6'} 2 200 100000 --save {D}first_d{d}_{i}_0_200.npz"); add(f's4_first_exact500_d{d}_{i}',f'first_correction.py exact {d} {i} 4,1,4 400 600 100 --save {D}first_d{d}_{i}_500.npz')
# complete windows near k = 1000 (exact poles by run_exact.py, semiclassical zeros by sc_ref.py, see section 9 of solution.md)
for d in (6,8,10):
    add(f's4_k1000_vs_sc_d{d}',f'exact_vs_sc.py {d} {D}k1000')
    for i in ('A2','E','T1','T2'): add(f's4_k1000_first_d{d}_{i}',f'first_correction.py exact {d} {i} 4,1,4 900 1100 100 --save {D}k1000/first_d{d}_{i}_1000.npz --folder {D}k1000')
for d,i,h,k,n,v in ((6,'A2',.75,'1000.75,1002.25',20,42),(6,'E',.375,'1000.375,1001.125',18,42),(6,'T1',.5,'1000.5',22,50),(6,'T2',.5,'1000.5',22,50),(8,'A2',.5,'1000.5,1001.5,1002.5',22,50),(8,'E',.375,'1000.375,1001.125',14,36),
                    (8,'T1',.5,'1000.5',18,42),(8,'T2',.5,'1000.5',18,42),(10,'A2',.375,'1000.375,1001.125,1001.875,1002.625',14,36),(10,'E',.375,'1000.375,1001.125',14,36),(10,'T1',.25,'1000.25,1000.75',18,42),(10,'T2',.25,'1000.25,1000.75',18,42)):
    add(f's4_k1000_complete_d{d}_{i}',f'test_complete_k1000.py {d} {i} {h} {k} {n} {v}')         # are the exact lists complete? (operator of review 13)
add('s4_k1000_edges','edge_predictions.py')         # the predictions next to an edge: which zeros are they? (reads the twelve outputs s4_k1000_complete_*)
for d,i,r in ((10,'E',22),(10,'T1',34),(10,'T2',36),(8,'T2',44)): add(f's4_k1000_polish_worst_d{d}_{i}',f'test_polish_worst.py {d},{i},{r}')
for d,k,f,n in ((6,113000,'log_4_6',12),(8,1.14e6,'log_5_6',8),(10,1.14e6,'log_5_6',6)): add(f's4_first_memory_d{d}',f'first_correction.py memory {d} A2 {D}d{d}_A2_{f}.npz {k:g} 5 {n}')
for d,i,a,b,q,f in [(d,i,1000,1000+w,'4,1,4','full_1e4') for d in (6,8,10) for i,w in (('A2',3),('E',1.5),('T1',.6),('T2',.6))]+[(6,'A2',9000,9001,'4,1,4','full_1e4'),(6,'E',9000,9000.6,'4,1,4','full_1e4'),(6,'A2',114976,114976.5,'5,1,4','log_4_6')]: add(f's4_first_count_d{d}_{i}_{a}',f'first_correction.py count {d} {i} {D}d{d}_{i}_{f}.npz {a} {b} {q}')
R=[(6,'A2',1000,'4,1,4','full_1e4','30 --dense'),(6,'A2',9000,'5,1,4','full_1e4','20 --dense'),(6,'A2',113000,'6,1,4','log_4_6','20'),(6,'A2',1.14e6,'7,1,4','log_4_6','12'),(6,'A2',1.14e7,'8,1,4','ext_6_7','6'),
   (8,'A2',1000,'4,1,4','full_1e4','20 --dense'),(8,'A2',113000,'5,1,4','log_4_5','12 --dense'),(8,'A2',1.14e6,'6,1,4','log_5_6','12'),(8,'A2',1.14e7,'7,1,4','ext_6_7','6'),
   (10,'A2',1000,'4,1,4','full_1e4','20 --dense'),(10,'A2',1.14e6,'6,1,4','log_5_6','12'),(10,'A2',1.14e7,'7,1,4','ext_6_7','6')]
for i in ('E','T1','T2'): R+=[(6,i,1000,'4,1,4','full_1e4','20 --dense'),(6,i,113000,'6,1,4','log_4_6','8'),(6,i,1.14e6,'7,1,4','log_4_6','6'),(8,i,1.14e6,'6,1,4','log_5_6','8'),(10,i,1.14e6,'6,1,4','log_5_6','8')]
for d,i,k,q,f,n in R: add(f's4_first_large_d{d}_{i}_{k:g}',f'first_correction.py large {d} {i} {D}d{d}_{i}_{f}.npz {k:g} {q} {n}')
for i,k,q,f,n in (('A2',1000,'4,1,4','full_1e4','20 --dense'),('E',1000,'4,1,4','full_1e4','20 --dense'),('A2',113000,'6,1,4','log_4_6','8')): add(f's4_first_deep_d6_{i}_{k:g}',f'first_correction.py large 6 {i} {D}wide/d6_{i}_{f}.npz {k:g} {q} {n} --strip 0.7,0.95')
add('s4_main2002_A1',f'cmp_main2002.py {X}A1_0_60.npz {D}d6_A1_full_1e4.npz 0.69'); add('s4_main2002_A1_deep',f'cmp_main2002.py {D}wide/exact_d6_A1_0_50.npz {D}wide/d6_A1_0_60.npz 0.94')
for d in (6,8,10): add(f's4_shift_effect_d{d}',f'shift_effect.py {d}')
add('s4_two_sphere_shift','two_sphere_shift.py 6 10,20,50,100,200,500,1000,2000')
for d in (8,10): add(f's4_two_sphere_shift_d{d}',f'two_sphere_shift.py {d} 10,20,50,100,200,500,1000')
# sections 5 and 6
add('s5_sector_correction_d6_low','sector_correction.py 6 1e3 5e3')
C={6:'0.60,0.65,0.70',8:'0.48,0.52,0.56',10:'0.405,0.44,0.47'}
for d in (6,8,10):
    add(f's5_mirror_trace_d{d}',f'mirror_trace.py {d}'); add(f's6_freeb_d{d}',f'final_exponents.py {d} 1.2e6 --freeb --json {D}exponents_freeb_d{d}.json'); add(f's6_strip_derivative_d{d}',f'strip_derivative.py {d} 1.2e7')
    add(f's5_sector_correction_d{d}',f'sector_correction.py {d}'); add(f's6_exponents_d{d}',f'final_exponents.py {d} 1.2e6 --json {D}exponents_d{d}.json'); add(f's6_nocorr_d{d}',f'final_exponents.py {d} 1.2e6 --nocorr --json {D}exponents_nocorr_d{d}.json'); add(f's6_robustness_d{d}',f'robustness.py {d}'); add(f's6_binning_d{d}',f'binning.py {d}'); add(f's6_one_period_d{d}',f'one_period.py {d}'); add(f's6_selfsim_d{d}',f'selfsim.py {d} {C[d]}')
    add(f's6_ratio_d{d}',f'fit_ratio.py {d} {C[d]} 300,3000,30000 1.2e6 --irr A2,E,T1,T2'); add(f's6_strips_d{d}',f"strip_ratio.py {d} {C[d].split(',')[0]},{C[d].split(',')[2]}")
for d in (6,8,10): add(f's5_absolute_count_d{d}',f'absolute_count.py {d}')
for d in (6,8,10): add(f's5_operator_levels_d{d}',f'operator_levels.py {d}')
for d,m in ((6,'6,7'),(8,'6'),(10,'6')): add(f's5_operator_levels_high_d{d}',f'operator_levels.py {d} --block {m}')
for d in (6,8,10): add(f's5_phase_velocity_d{d}',f'operator_levels.py {d} --phase 2,3,4'); add(f's5_absolute_count_layers_d{d}',f'absolute_count.py {d} --layers 0.02,0.03,0.045,0.06,0.08,0.10,0.15')
add('s5_absolute_count_wide_d6','LISTS=../data/wide/ absolute_count.py 6 --C 0.80,0.875,0.95')
for d in (6,8,10): add(f's5_sector_constant_d{d}',f'sector_constant.py {d}'); add(f's6_sums_d{d}',f'sector_sums.py {d}')
add('s6_share_d6','strip_share.py 6 0.44,0.46,0.48,0.50,0.60')
add('s6_low_strips_d6','final_exponents.py 6 1.2e6 --C 0.44,0.46,0.48 --irr A2,E,T1,T2')
# wider strips at d/R = 6 (lists with C = 0.95)
W='LISTS=../data/wide/ '
for n,o in (('',''),('_freeb','--freeb '),('_nocorr','--nocorr ')): add(f's6_wide{n}_d6',W+f'final_exponents.py 6 1.2e6 {o}--C 0.80,0.875,0.95 --irr A2,E,T1,T2 --json {D}exponents_wide{n}_d6.json')
for i,k,p,b,w in (('A2',1.2e4,'3,1,4','4,1,6',1.0),('E',1.2e4,'3,1,4','4,1,5',1.0),('A2',1.2e5,'4,1,4','5,1,4',.5),('A2',1.15e6,'5,1,4','6,1,4',.3)): add(f's6_wide_convergence_{i}_{k:.3g}',f'convergence.py 6 {i} {k:g} {p} {b} {w} 0.95')
for n,o in (('',''),('_freeb',' --freeb'),('_nocorr',' --nocorr')): add(f's6_wide_ext{n}_d6',W+f'final_exponents.py 6 1.2e7 --ext{o} --C 0.80,0.875,0.95 --irr A2 --json {D}exponents_wide_ext{n}_d6.json')
# extension of the windows to K = 1.15e7 (T1 and T2 at d/R = 6: 4.85e6)
for d in (6,8,10):
    for n,o in (('',''),('_freeb',' --freeb'),('_nocorr',' --nocorr')): add(f's6_ext{n}_d{d}',f"final_exponents.py {d} 1.2e7 --ext{o} --irr A2,E,T1,T2 --json {D}exponents_ext{n}_d{d}.json")
for d,K in ((6,'5e6'),(8,'1.2e7'),(10,'1.2e7')): add(f's6_ext_sums_d{d}',f'sector_sums.py {d} {K} --ext'); add(f's5_ext_sector_constant_d{d}',f'sector_constant.py {d} {K} --ext')
for d,c,o in ((6,'0.50,0.55,0.60,0.65,0.70,0.75,0.80,0.85,0.90,0.95',' --wide 0.705'),(8,'0.40,0.44,0.48,0.52,0.56',''),(10,'0.335,0.37,0.405,0.44,0.47','')): add(f's6_strip_scan_d{d}',f'strip_scan.py {d} {c} 1.2e7 --ext{o}')
for d in (6,8,10): add(f's6_mean_contraction_d{d}',f'mean_contraction.py {d}')
for d,c,o in ((6,'0.50,0.55,0.60,0.70,0.75,0.80,0.875,0.95 0.65',' --wide 0.705'),(8,'0.40,0.44,0.48,0.56 0.52',''),(10,'0.335,0.37,0.405,0.47 0.44','')): add(f's6_strip_steps_d{d}',f'strip_steps.py {d} {c}{o}')
add('s6_wide_strips_d6',W+'strip_ratio.py 6 0.70,0.95 --irr A2,E --ext')
for d,c in ((8,'0.44,0.56'),(10,'0.37,0.47')): add(f's6_ext_strips2_d{d}',f'strip_ratio.py {d} {c} --kmin 300,3000,30000,300000 --ext')
for d in (6,8,10): add(f's6_ext_ratio_d{d}',f'fit_ratio.py {d} {C[d]} 300,3000,30000 1.2e7 --irr A2,E,T1,T2 --ext')         # common range of all sectors
for d in (6,8,10): add(f's6_ext_extrapolate_d{d}',f'extrapolate.py {d}'); add(f's6_ext_extrapolate_freeb_d{d}',f'extrapolate.py {d} --freeb'); add(f's6_ext_extrapolate_log_d{d}',f'extrapolate.py {d} --log')
for d in (6,8,10): add(f's6_ext_strips_d{d}',f"strip_ratio.py {d} {C[d].split(',')[0]},{C[d].split(',')[2]} --kmin 300,3000,30000,300000 --ext"); add(f's6_ext_selfsim_d{d}',f'selfsim.py {d} {C[d]} --irr A2,E,T1,T2 --ext'); add(f's6_ext_robustness_d{d}',f'robustness.py {d} --irr A2,E,T1,T2 --ext')
for d,i,p,b,w in ((6,'A2','6,1,4','7,1,4',.5),(6,'E','6,1,4','7,1,4',.5),(8,'A2','5,1,4','6,1,4',.5),(8,'E','5,1,4','6,1,4',.5),(10,'A2','5,1,4','6,1,4',.5),(10,'E','5,1,4','6,1,4',.5)): add(f's6_ext_convergence_d{d}_{i}_1.15e+07',f'convergence.py {d} {i} 1.15e7 {p} {b} {w}')
for i in ('A2','T2'): add(f's6_ext_convergence_d6_{i}_4.85e+06',f'convergence.py 6 {i} 4.849e6 5,1,4 6,1,4 .5')
add('s6_ext_audit_edge_d6_T2','test_audit_edge.py 6 T2 4849000.5 4849000.4997,-0.4675 5,1,4')
for k,p in ((1.15e6,'5,1,4'),(2.2e6,'5,1,4'),(4.849e6,'5,1,4'),(4.849e6,'5,1,6')): add(f"s6_shift_sign_{k:.3g}_{p.replace(',','')}",f'shift_sign.py 6 A2 {k:g} {p} 6,1,4 0.3')
add('s6_truncation_effect','truncation_effect.py 1.1e-3 5.9e-3')
add('s6_ext_free_period','tied_period.py --free --np 3')         # period and constant free: no predicted number in the fits
add('s6_ext_tied_period','tied_period.py --np 3')         # period tied to the fitted exponent
add('s6_ext_free_period_tilt','tied_period.py --free --tilt 0.02 --nb 0 --np 3'); add('s6_ext_tied_period_tilt','tied_period.py --tilt 0.02 --nb 0 --np 3')         # how much of a wrong growth do these fits notice?
add('s6_ext_tied_period_test','test_tied_period.py')
for d in (6,8,10):         # do the sectors deviate from the prediction at the same K?
    for i in ('E','T1','T2'): L=','.join(f'{D}{x}.npz' for x in ({'T1':['d6_T1_ext_61_67'],'T2':['d6_T2_ext_61_65','d6_T2_ext_65_67']}.get(i,['d6_E_ext_6_7']) if d==6 else [f'd{d}_{i}_ext_6_7'])); add(f's6_ext_common_excess_d{d}_{i}',f'common_excess.py {d} A2 {D}d{d}_A2_ext_6_7.npz {i} {L} --fit 1.2e6')
for n,x in (('d8_A2_five','8 A2 {L} --from 7e7 --to 1.06e8'),('d8_A2_crest','8 A2 {L} --from 1.3e7 --to 2.4e7'),('d8_A2','8 A2 {L}'),('d10_A2_minimum','10 A2 {L} --from 1.8e7 --to 2.3e7'),('d10_A2_behind','10 A2 {L} --from 2.6e7 --to 4.5e7'),('d10_A2_crest','10 A2 {L} --from 5e7 --to 9e7'),('d10_A2','10 A2 {L}'),
            ('d6_A2_minimum','6 A2 {L} --fit 1.2e6 --from 9e6 --to 1.2e7'),('d6_A2_crest','6 A2 {L} --fit 1.2e6 --from 2e6 --to 3.7e6'),('d6_E_minimum','6 E {L} --fit 1.2e6 --from 9e6 --to 1.2e7'),('d6_E_crest','6 E {L} --fit 1.2e6 --from 2e6 --to 3.7e6')):         # deviations from the fits at the same phase of the modulation in earlier periods
    add(f's6_far_same_phase_{n}','same_phase.py '+x.format(L=f"{D}{'_'.join(n.split('_')[:2])}_{'ext_6_7' if n[:2]=='d6' else 'far_7_8'}.npz"))
add('s6_far_phase_cycle','phase_cycle.py 6 8 10')         # each period against the one before, all phases, no fit
if os.path.exists(f'{D}check/d8_E_far_five_points.npz'): add('s6_far_same_phase_d8_E_five',f'same_phase.py 8 E {D}check/d8_E_far_five_points.npz')
if os.path.exists(f'{D}check/d8_E_far_five_points.npz'): add('s6_far_common_excess_d8',f'common_excess.py 8 A2 {D}d8_A2_far_7_8.npz E {D}check/d8_E_far_five_points.npz')
# one more decade for A2 at d/R = 8 and 10 (K to 1.15e8)
for d,s1,s2,sc,st in ((8,'0.48,0.56','0.44,0.56','0.40,0.44,0.48,0.52,0.56','0.40,0.44,0.48,0.56 0.52'),(10,'0.405,0.47','0.37,0.47','0.335,0.37,0.405,0.44,0.47','0.335,0.37,0.405,0.47 0.44')):
    for n,o in (('',''),('_freeb',' --freeb'),('_nocorr',' --nocorr')): add(f's6_far{n}_d{d}',f"final_exponents.py {d} 1.2e8 --ext{o} --irr A2 --json {D}exponents_far{n}_d{d}.json")
    for n,o in (('one',' --fit 1.2e7'),('two','')): add(f's6_far_extrapolate_{n}_d{d}',f'extrapolate.py {d} --irr A2{o} --new 1.2e7,1.2e8'); add(f's6_far_extrapolate_{n}_freeb_d{d}',f'extrapolate.py {d} --irr A2{o} --new 1.2e7,1.2e8 --freeb'); add(f's6_far_extrapolate_{n}_log_d{d}',f'extrapolate.py {d} --irr A2{o} --new 1.2e7,1.2e8 --log')
    for n,x in (('strips',s1),('strips2',s2)): add(f's6_far_{n}_d{d}',f'strip_ratio.py {d} {x} --irr A2 --kmin 300,3000,30000,300000 --ext --kmax 1.2e8')
    add(f's6_far_strip_scan_d{d}',f'strip_scan.py {d} {sc} 1.2e8 --ext --irr A2'); add(f's6_far_strip_steps_d{d}',f'strip_steps.py {d} {st} --irr A2 --kmax 1.2e8'); add(f's6_far_convergence_d{d}_A2_1.15e+08',f'convergence.py {d} A2 1.15e8 6,1,4 7,1,4 .5')
def run(j):
    n,c=j; f=f'{D}out/{n}.txt'; tmp=f'{f}.{os.getpid()}.tmp'; t=time.time(); env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',NUMBA_NUM_THREADS='1')
    lists,a=(c.split()[0][6:],c.split()[1:]) if c.startswith('LISTS=') else (None,c.split())          # LISTS=folder in front of a command: other lists
    if lists: env['LISTS']=lists
    with open(tmp,'w') as h: h.write('$ '+(f'LISTS={lists} ' if lists else '')+f"python3 {' '.join(a)}\n"); h.flush(); r=subprocess.run([sys.executable]+a,stdout=h,stderr=subprocess.STDOUT,env=env).returncode; h.write(f'# exit code {r}, {time.time()-t:.0f} s\n')
    os.replace(tmp,f); return n,r,time.time()-t
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--np',type=int,default=8); ap.add_argument('--only',default='.'); ap.add_argument('--force',action='store_true'); ap.add_argument('--list',action='store_true'); a=ap.parse_args(); os.makedirs(D+'out',exist_ok=True)
    todo=[j for j in J if re.search(a.only,j[0]) and (a.force or a.list or not os.path.exists(f'{D}out/{j[0]}.txt'))]
    if a.list: print('\n'.join(f'{n}: python3 {c}' for n,c in todo).replace('python3 LISTS=../data/wide/','LISTS=../data/wide/ python3')); sys.exit()
    bad=0
    with mp.Pool(a.np) as p:
        for n,r,t in p.imap_unordered(run,todo): bad+=r!=0; print(f"{n}: exit code {r}, {t:.0f} s",flush=True)
    print(f"{len(todo)} runs, {bad} with an error")
