import subprocess,sys
p='reviews/review9d_lastedits.md'
s=open(p).read().split('## Checked')[0].rstrip()+'\n'
extra=open('scratch/r9d/extra.txt').read() if len(sys.argv)>1 else ''
t=subprocess.run(['date','-u'],capture_output=True,text=True).stdout.strip()
s+='\n'+extra+'''
## Checked
1. README "Claim type" bullet 2, both table rows, Sec. 0 items 2 and 3 against Secs. 4.1, 4.2, 5.1, 5.2 (read, dilation argument and dominant-energy argument followed by hand). "Other shapes in AdS5: at least one abs(Omega_i)>1" is supported by "Strings of any shape" in 4.1 (closed C^2 string, rigid rotation, leading order, no hole); "S<S* for any fixed shape in the limit of zero thickness" by the last paragraph of 4.2 (leading order).
2. Sec. 6.4: every number of the named sentences against cold_weak.txt and cold_extrap.txt (14 of 18, 2-20 %, 0.013, the 6 and the 4 lines, 17 lines, 0.709/0.702/0.695, 0.741/0.719/0.696, 16 and 5 back tests, +0.032/-0.0002, the (1.03,0.7) numbers): agree. 18 marks counted in the table of 6.4. K103b recomputed from the jsonl file with Phi=4.6583 at kappa=0.6988 and three interpolations of S(kappa): S/S*=0.6702, 0.6558, 0.6406 at kappa=0.6660, 0.6287, 0.6004 (text: 0.670, 0.656, 0.641), E=172.2, 178.1, 182.0; 0.6758 at 0.6988. Agree.
3. Sec. 6.5: 10 of 14, 6-35 %, 0.010, 5 lines with 0.002-0.008, 4 lines without solutions, (vii): agree with cold_weak.txt and cold_extrap.txt; 13 lines marked ">=" in the table plus the extra line = 14. Extra line (1.1198-1.1200, kappa 1.334-3.000, 0.494, E=9.88, 0.486): agrees with tables6.txt.
4. Lemma 1 (a), (b), (c) and proof with the new definition: correct, also with J_{c,1}=0 on the whole family (T: exchange of energy; Omega_2: exchange of J_2; Omega_1: ring and gas only). The sentences around it need S2 and S3.
5. check_prop6.py read and rerun in a copy with counters: 142654+142611=285265 equilibria, 149500 with r_+<0.7, both signs of J_2r (random), no violation. Agrees with the text except m2.

## Not checked
Accuracy of the stored solutions; cold_weak.py and cold_extrap.py were read or compared with their output, not rerun; the code of review 9c for abs(Omega_c,i)>1; the first two estimates in "The cold ends" (linear continuation, holes with similar charges); Secs. 6.1-6.3, 6.6, 6.7; the references.

Scripts: scratch/r9d (k/k.py, p6/cp6.py, lin.py).
End: '''+t+'\n'
open(p,'w').write(s)
