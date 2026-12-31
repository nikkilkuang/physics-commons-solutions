"""Suite from the rotated split: held out = 65 <= h < 95 (2.0M events that were in FIT for every comparison), fit = h < 65, validation = h >= 95."""
import sys,runpy;sys.path.insert(0,'/workspace/code')
import data;data.parts=lambda h:((h>=65)&(h<95),h>=95,h<65)
import synth;I=synth.Synth.__init__
def init(self,raw,seed): I(self,raw,seed+1)      # other random stream than the main suite
synth.Synth.__init__=init
sys.argv=['build_suite.py','--data','/data/public/train_background.npy','--out','/workspace/scratch/fresh','--threads','4'];runpy.run_path('/workspace/code/build_suite.py',run_name='__main__')
