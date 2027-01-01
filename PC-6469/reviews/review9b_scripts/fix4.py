p='reviews/review9b_analysis.md'; t=open(p).read()
i=t.index('(For |Omega_c1|>1 I did not prove'); j=t.index('**S3.')
t=t[:i]+'(For |Omega_c1|>1 I did not prove that q_r lies in C. In my double-precision samples M_r-|J_r| < 0 appeared at some near-extremal points; the 4 different ones I recomputed with 40 digits gave M_r-|J_r| > 0, so those were rounding errors (ergo2.txt). The present argument for this case does not need it.)\n\n'+t[j:]
t=t.replace('for thin Saturns it is not (remark in 5.2), and then S*_X = S*_K.','for thin Saturns in the rank-2 region it is not (remark in 5.2), and there S*_X = S*_K.')
import subprocess; now=subprocess.check_output(['date','-u','+%H:%M']).decode().strip(); t=t.replace('end 11:16 UTC (`date -u`)','end %s UTC (`date -u`)'%now)
open(p,'w').write(t)
