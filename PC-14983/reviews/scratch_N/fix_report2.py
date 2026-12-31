import subprocess,re
p='reviews/R15_complete_v11.md'
s=open(p,encoding='utf-8').read()
now=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
R=[
("For a non-integrable field I checked only that the nine gaps have rank 9 at one point of T' (`m_run1.py`).",
 "At three points of T' of non-integrable fields (products of the three exponents over the triangles between 0.992 and 1.008 instead of 1) the nine gaps also have rank 9 (`m_run6.py`; smallest singular value 0.08 to 0.13 when the columns are scaled to maximum 1)."),
("at the three roots n_p' G_p > 0, so with c' = -d x n_p(c) and x' = d² x² G_p(c) the angular and the radial rate have opposite signs. At q the same follows from n_q' G_q < 0.",
 "at the three roots of n_p one has n_p' G_p > 0. To lowest order dc/dt = -d x n_p(c) and dx/dt = d² x² G_p(c), so the angular and the radial rate have opposite signs and all six points of the blow-up are saddles. At q the same follows from n_q' G_q < 0."),
("For l = (3,1,4) w' keeps its walk for two turns and w for one; for l = (2.4,1,1.9) it is the other way round (`m_run2b.py`). In both cases the walk is lost directly after a section where the computed distance to E is 3e-15 to 6e-15, i.e. by rounding.",
 "For l = (3,1,4), eta = 14 and 18, w' keeps its walk for two turns and w for one. For l = (2.4,1,1.9) both keep it for two turns at eta = 10; at eta = 14 w does and w' keeps it for one (`m_run2b.py`). At eta = 14 and 18 the walk is lost directly after a section where the computed distance to E is 3e-15 to 6e-15, i.e. by rounding."),
("for eps>0 both leave, after a number of turns that grows as eps -> 0 (w: 0 to 2, w': 1 to 3 for eps from 1e-2 to 1e-9). For eps<0 both keep their walks for the four turns computed if 1e-6 <= |eps| <= 3e-4. Outside this range they do not, for two reasons that do not touch the proposition. For |eps| <= 1e-7 a walk is lost at a decision with a computed distance below 1e-14 (rounding). For eps = -1e-3 w' changes its walk after one turn: this happens as soon as |eps| exceeds about 0.15 to 0.25 of the distance at which E passes I (same ratio for eta = 8, 11, 14), and the text chooses N_0 small compared with exactly this distance (end of (1)).",
 "for eps from 1e-3 down to 1e-9 both leave, w after 1 to 2 turns and w' after 1 to 3, the number growing as eps -> 0. For eps = -3e-4, -1e-4, -1e-5, -1e-6 both keep their walks for the four turns computed. At the other three negative values tested they do not both do so, for reasons that do not touch the proposition. For eps = -1e-7 (w') and -1e-9 (w and w') the walk is lost at a decision with a computed distance below 1e-14, i.e. by rounding. For eps = -1e-3 w' changes its walk after one turn, because the gap is too large: the change occurs when |eps| exceeds a bound between 0.15 and 0.25 of the distance at which E passes I (tested for eta = 8, 11, 14), and the text chooses N_0 small compared with exactly this distance (end of (1))."),
("and up to four for Proposition 6 (one l, one eta).","and up to four for Proposition 6 (one l)."),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:70])
    s=s.replace(a,b)
s,k=re.subn(r'04:27-\d\d:\d\d UTC',f'04:27-{now} UTC',s); assert k==1
open(p,'w',encoding='utf-8').write(s); print('ok',now,len(s.encode()))
