# Tables: command and use

`python3 src/tables.py '^NAME$'` runs the command of a table in `spec.txt`. The other commands write their tables themselves.

| table | used in | command |
|---|---|---|
| above | appendix.md | `python3 src/above.py` |
| blocklen | appendix.md, solution.md | `python3 src/blocklen.py` |
| bslope | solution.md | `python3 src/bslopetab.py` |
| burn_d4 | appendix.md | `bash src/burntab.sh 4 (needs the raw time series, not in the package)` |
| burn_d5 | appendix.md | `bash src/burntab.sh 5 (needs the raw time series, not in the package)` |
| burn_d6 | appendix.md | `bash src/burntab.sh 6 (needs the raw time series, not in the package)` |
| collapse | appendix.md | `python3 src/figure_collapse.py (arguments: src/refresh.sh)` |
| covtest_class | appendix.md | `python3 src/covtest.py 4 1,0 24,32,48,64,96,128 24 .8 48 2 class 1000:150 1000:1000 1000:1000000 66:150 66:1000 66:1000000 36:150` |
| covtest_est | appendix.md | `python3 src/covtest.py 4 1,0 24,32,48,64,96,128 24 .8 48 2 est 1000:150 1000:1000 1000:1000000 66:150 66:1000 66:1000000 36:150` |
| covtest_fin | appendix.md, solution.md | `DIFF=1 python3 src/covtest.py 4 1,0 24,32,48,64,96,128,192 24 .8 160 4 est 66:150 1000:1000` |
| d2_errlike | appendix.md | `python3 src/errlike.py` |
| d2_formsa | appendix.md | `python3 src/forms.py 2 1,0 16 0.8 "" 0.3869 48` |
| d2_protocol | appendix.md | `python3 src/protocol.py 2 1,0 16,24,32,48,64,96,128,192,256` |
| d2_protocol3 | appendix.md | `python3 src/protocol.py 2 1,0,3 16,24,32,48,64,96,128,192,256` |
| d2_respwin | appendix.md | `python3 src/respwin.py 2 32,48,64,96,128,192,256 0.77 0.2,0.3,0.4,0.6 0.05,5 0e5:0 1e5:1 0e4:0 1:0 3:0` |
| d2_slowp | appendix.md | `python3 src/slowp.py 2 1,0,3 32 0.8 32,48,64,96,128,192,256 0.3869` |
| d2_val | appendix.md | `python3 src/headline.py 2 1,0 32 0.8 >/dev/null 2>&1; python3 src/valtab.py 2 0.3869 0.0004` |
| d3_flex | appendix.md | `python3 src/flex.py 3 1,0 24 0.8 0.3135` |
| d3_pubjoint | appendix.md | `python3 src/pubjoint.py 3 1,0 16,24,32` |
| d3_pubtab | appendix.md, solution.md | `python3 src/pubtab.py 3:1:16,24,32,48 3:0:16,24,32,48` |
| d3_slowscan | appendix.md | `bash src/slowscan.sh 4` |
| d3_tilt | appendix.md | `echo 'd = 3, L = 32, 18 slopes per model, 2 runs each (src/q_tilt3.py 45), fits of v(u)/v(0) = 1 - a u^2 + b u^4 + c sum u_i^4 + higher orders (src/tilt_fit2.py 3 m D 32)'; python3 src/tilt_fit2.py 3 1 D 32; python3 src/tilt_fit2.py 3 0 D 32` |
| d3_tr3 | appendix.md | `python3 src/transfer3.py 3 1,0 24 128 1 2:32:0.3869:0.0004` |
| d3_val | appendix.md | `python3 src/headline.py 3 1,0 24 0.8 >/dev/null 2>&1; python3 src/valtab.py 3 0.3135 0.0015` |
| d4_aeff | appendix.md | `python3 src/aeff_exp.py 4 1,0 24 0.8 24:48,32:64,48:96,64:128,96:192` |
| d4_data | appendix.md | `python3 src/mk_data_table.py 4` |
| d4_forms | solution.md | `python3 src/forms.py 4 1,0 24 0.8` |
| d4_isoamp | appendix.md | `python3 src/isoamp.py 4 0,1,2,3,0p3,1p1,1p3,1p7,2p3,2p7 24 0.8 24,32,48,64,96,128,192` |
| d4_pred128 | appendix.md | `python3 src/predsave.py 4 1,0 24 0.8 64 128 3 12 data` |
| d4_pred96 | appendix.md | `python3 src/predsave.py 4 1,0 24 0.8 64 96 3 12 data` |
| d4_protocol | appendix.md | `python3 src/protocol.py 4 1,0` |
| d4_pubjoint | appendix.md, solution.md | `REDDIR=./data/red_w python3 src/pubjoint.py 4 1,0 8,12,16,24` |
| d4_pubtab | appendix.md, solution.md | `REDDIR=./data/red_w python3 src/pubtab.py 4:1:8,12,16,24 4:0:8,12,16,24` |
| d4_qh | appendix.md | `python3 src/qhforms.py 4 1,0 24 0.8` |
| d4_ratq | appendix.md | `for k in 0.6 0.8 1.0; do echo "k <= $k"; python3 src/ratq.py 4 $k 16,24,32,48,64,96,128,192 0:1 2:1 3:1 3:0; done` |
| d4_rsq | appendix.md | `python3 src/rsqtab.py` |
| d4_rsqfit | appendix.md | `REDDIR=./data/rsq/red python3 src/pubtab.py 4:1r:8,12` |
| d4_rsqmix | appendix.md | `REDDIR=./data/red_w python3 src/rsqmix.py` |
| d4_skew | appendix.md | `REDDIR=./data/red_w python3 src/skewtab.py 4 0,1 2,3,4,6,8 2,4` |
| d4_slowp | appendix.md | `python3 src/slowp.py 4 1,0 24 0.8` |
| d4_test128 | appendix.md | `python3 src/predtest.py 4 1,0 24 0.8 128 3 12` |
| d4_test192 | appendix.md | `FITMAX=128 python3 src/predtest.py 4 1,0 24 0.8 192 3 12` |
| d4_test192b | appendix.md | `FITMAX=96 python3 src/predtest.py 4 1,0 24 0.8 192 3 12` |
| d4_test96 | appendix.md | `python3 src/predtest.py 4 1,0 24 0.8 96 3 12` |
| d4_tfix | appendix.md | `for v in 0.1 free; do python3 src/s1s2.py 4 1,0 24 0.8 0.2537 0.0008 q=0.5 iw=$v fix=1.1,1.2,1.3,1.4,1.5,1.6,1.7 brieftab=1 lo=.0165 hi=.0585 na=76; done` |
| d4_top192 | appendix.md | `python3 src/topcheck.py 4 0 192 24` |
| d4_top32 | appendix.md | `python3 src/topcheck.py 4 1 32 24` |
| d4_tr3 | appendix.md | `python3 src/transfer3.py 4 1,0 24 192 1 2:32:0.3869:0.0004` |
| d4_win | appendix.md | `python3 src/winscan.py 4 1,0 24 .4,.5,.6,.7,.8,1.0` |
| d5_aeff | appendix.md | `python3 src/aeff_exp.py 5 1,0 16 0.8 16:32,24:48,32:64` |
| d5_data | appendix.md | `python3 src/mk_data_table.py 5` |
| d5_dmer | appendix.md | `python3 src/dmer.py 5 0` |
| d5_forms | appendix.md, solution.md | `python3 src/forms.py 5 1,0 16 0.8` |
| d5_isoamp | appendix.md | `python3 src/isoamp.py 5 0,1,2,3,0p3,1p1,1p3,1p7,2p3,2p7,0f2q8,1f2q8,0f3q16,1f3q16 16 0.8 16,24,32,48,64` |
| d5_many | appendix.md | `python3 src/manyfit.py 5 0,1,2,3,0p3,1p1,1p3,1p7,2p3,2p7,0f2q8,1f2q8,0f3q16,1f3q16 16 0.8` |
| d5_protocol | appendix.md | `python3 src/protocol.py 5 1,0` |
| d5_pubjoint | appendix.md | `python3 src/pubjoint.py 5 1,0 8,12,16` |
| d5_pubtab | appendix.md | `python3 src/pubtab.py 5:1:8,12,16 5:0:8,12,16` |
| d5_resp | appendix.md | `python3 src/resptab.py 5 16,24,32,48,64 0.6,0.8,1.0 0e6:0 1e6:1 0f2q8:0 1f2q8:1 0f3q16:0 1f3q16:1 1:0 2:0 3:0 3:1` |
| d5_respwin | appendix.md | `python3 src/respwin.py 5 16,24,32,48,64 0.4 0.6,0.8,1.0 0.05,0.5 0e6:0 1e6:1 1:0 2:0 3:0 3:1 0f2q8:0 1f2q8:1 0f3q16:0 1f3q16:1` |
| d5_skew | appendix.md | `python3 src/skewtab.py 5 0,1,2,3 2,3,4,6,8 2,4 0e6:0 1e6:1` |
| d5_slowp | appendix.md | `python3 src/slowp.py 5 1,0 16 0.8` |
| d5_top64 | appendix.md | `python3 src/topcheck.py 5 1 64 16` |
| d5_tr3 | appendix.md | `python3 src/transfer3.py 5 1,0 16 64 1 2:32:0.3869:0.0004` |
| d5_velocity | appendix.md | `python3 src/vjoint.py 5 1,0 6,8 &#124; head -16` |
| d5_win | appendix.md | `python3 src/winscan.py 5 1,0 16 .5,.65,.8,1.0` |
| d6_aeff | appendix.md | `python3 src/aeff_exp.py 6 1,0 12 0.8 12:24,16:32,24:48` |
| d6_data | appendix.md | `python3 src/mk_data_table.py 6` |
| d6_forms | appendix.md | `python3 src/forms.py 6 1,0 12 0.8` |
| d6_pred32 | appendix.md | `python3 src/predsave.py 6 1,0 12 0.8 24 32 3 9 data` |
| d6_pred32_48 | appendix.md | `python3 src/predsave.py 6 1,0 12 0.8 32 48 3 9 data` |
| d6_pred48 | appendix.md | `python3 src/predsave.py 6 1,0 12 0.8 24 48 3 9 data` |
| d6_protocol | appendix.md, solution.md | `python3 src/protocol.py 6 1,0` |
| d6_ratq | appendix.md | `for k in 0.6 0.8 1.0; do echo "k <= $k"; python3 src/ratq.py 6 $k 12,16,24,32,48 0:1 2:1 3:1 3:0; done` |
| d6_slowp | appendix.md | `python3 src/slowp.py 6 1,0 12 0.8` |
| d6_test32 | appendix.md | `python3 src/predtest.py 6 1,0 12 0.8 32 3 9` |
| d6_test48 | appendix.md | `python3 src/predtest.py 6 1,0 12 0.8 48 3 9` |
| d6_top48 | appendix.md | `python3 src/topcheck.py 6 0 48 12` |
| dyn_tab | appendix.md | `echo '&#124; d &#124; L &#124; C &#124; alpha + z, both models &#124; chi^2/ndf &#124; m = 0 &#124; m = 1 &#124; without the k^(2 - 2 alpha) term &#124; chi^2/ndf &#124;'; echo '&#124;---&#124;---&#124;---&#124;---&#124;---&#124;---&#124;---&#124;---&#124;---&#124;'; python3 src/dyn_tab.py 5 8,12,16 ...` |
| evtab | appendix.md, solution.md | `python3 src/evtab.py 4` |
| evtrans3 | appendix.md | `python3 src/evtrans.py 3 16,32,64` |
| evtrans4 | appendix.md | `python3 src/evtrans.py 4 8,16,32` |
| fig_local | appendix.md | `python3 src/figure_local.py (arguments: src/refresh.sh)` |
| lengths | solution.md | `python3 src/derived.py` |
| lmaxdep | appendix.md | `python3 src/lmaxdep.py` |
| lowerr | README, appendix.md, solution.md | `python3 src/lowerr.py 4 5 6` |
| modesel | appendix.md, solution.md | `python3 src/modesel.py` |
| modesel2 | appendix.md | `python3 src/modesel2.py` |
| modesel2_L128 | appendix.md | `python3 src/modesel2.py 4 1,0 24 128` |
| n2ratio | appendix.md | `python3 src/n2ratiotab.py` |
| onepw | appendix.md, solution.md | `python3 src/onepw.py with 2 1,0 32 .8,.5,.3; 3 1,0 24 .8,.5; 4 1,0 24 .8,.6,.5; 5 1,0 16 1.0,.8,.65,.5; 6 1,0 12 1.0,.8,.65, then python3 src/onepwtab.py` |
| onepw4 | appendix.md, solution.md | `python3 src/onepw4.py` |
| plain_check | appendix.md | `python3 src/chkplain.py` |
| polymer_prof | appendix.md, solution.md | `python3 src/dpprof.py 5:dp0:8,12 5:dp3:8,12 6:dp0:8 6:dp3:8` |
| polymer_start | appendix.md | `python3 src/dpstart.py` |
| polymer_w2 | appendix.md | `python3 src/dptab.py 5:dp0 5:dp3 6:dp0 6:dp3` |
| powprof | appendix.md, solution.md | `python3 src/powprof.py` |
| ratq01 | appendix.md | `python3 src/ratq01.py 3 4 5 6` |
| runscatter | appendix.md, solution.md, status | `python3 src/runscatter.py` |
| s1s2 | solution.md | `echo '&#124; d &#124; published alpha &#124; alpha without slow term &#124; b that the published alpha needs &#124; T, the same w in both (1.1 to 1.7): k^w amplitude with prior 0.1; free &#124; T, w = 2 - 2 alpha: prior 0.1; free &#124; T, w free: prior 0.1; free &#124; possible separation (standard ...` |
| shell_all | appendix.md | `python3 src/shelltab.py` |
| skew_uni | appendix.md | `python3 src/skewuni_tab.py 5:0:1:2,3,4,6:2 4:0:1:2,4,8:2` |
| slowcal_d4 | appendix.md | `python3 src/slowcal.py 4 1,0 24,32,48,64,96,128,192 24 .8 300 3 0,0.1 1.77` |
| slowdim | appendix.md | `python3 src/slowdim.py 2:32:0.3869:0.0004:1,0.7 3:24:0.3135:0.0015:1,0.63 4:24:0:0:1,0.54 5:16:0:0:1,0.5 6:12:0:0:1,0.5` |
| slowev | appendix.md | `python3 src/slowev.py solution/tables/slowev.txt` |
| slowev_short | solution.md | `python3 src/slowev.py solution/tables/slowev.txt` |
| slowshare | solution.md | `python3 src/slowshare.py` |
| stepR | appendix.md | `python3 src/stepR.py 4` |
| synth3_d4 | appendix.md | `python3 src/synth3.py 4 1,0 24,32,48,64,96,128,192 24 .8 150 4` |
| synth3_d5 | appendix.md | `python3 src/synth3.py 5 1,0 16,24,32,48,64 16 .8 200 2` |
| synth3_d6 | appendix.md | `python3 src/synth3.py 6 1,0 12,16,24,32,48 12 .8 100 4 0.1667` |
| tallmodes | appendix.md | `python3 src/tallmodes.py` |
| tiltresp | appendix.md | `python3 src/tiltresp.py` |
| wfree | appendix.md | `python3 src/wfree.py D 1,0 Lmin .8 > data/an/wfree_D.txt for every d (Lmin = 32, 24, 24, 16, 12 for d = 2 to 6), then python3 src/wtab.py` |
| widthexp_m | appendix.md | `python3 src/widthexp.py > solution/tables/widthexp.txt (second table)` |
| widthexp_w | appendix.md, solution.md | `python3 src/widthexp.py > solution/tables/widthexp.txt (first table; split in src/refresh.sh)` |

Not used in the present text (earlier steps or raw output of a check): combo4, d2_errlike4, d2_flex, d2_formsb, d2_test256, d3_data, d3_dimdiff, d3_dimdiffb, d3_forms, d3_protocol, d3_qh, d3_ratq, d3_respwin, d3_slowp, d3_transfer, d4_flex, d4_pred96_128, d4_pred96_192, d4_resp, d4_respwin, d4_tr2, d4_tr2var, d4_tr3var, d4_transfer, d5_flex, d5_joint, d5_omega, d5_permode, d5_pubfit, d5_qh, d5_ratq, d5_test64, d5_tr2, d5_tr2var, d5_tr3var, d5_transfer, d6_isoamp, d6_pubtab, d6_qh, d6_resp, dimchange, dimlin, dimreq, fig_collapse, fig_slow, k2simple, widthexp.

The tables of this list, and d3_tr3, d4_tr3, d5_tr3 (appendix, section 9h: an approach that failed its test), were made when the step was taken. Those of the steps that were given up (d2_errlike4, d2_flex, d4_flex, d5_flex, d4_transfer, d5_transfer, d4_tr3, d5_tr3, d4_tr3var, d5_tr3var, dimchange, dimlin) contain only the data of 31 December, 15:00 to 20:00 UTC (at d = 4 sizes up to 96, at d = 5 a part of the runs with L = 64), as their first lines show; the same commands give other numbers with the present data. The tables d4_top192, d5_top64, d6_top48 and burn_d4, burn_d5, burn_d6 need the raw time series, which are not in the package.
