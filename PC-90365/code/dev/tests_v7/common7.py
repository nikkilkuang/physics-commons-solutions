import os, sys, time, math
os.environ.setdefault('OMP_NUM_THREADS','4')
sys.path.insert(0,'/workspace/code'); sys.path.insert(0,os.environ.get('SYN','/workspace/scratch/v7'))
import numpy as np, torch
torch.set_num_threads(int(os.environ['OMP_NUM_THREADS']))
import data, synth
from synth import dr2, blocks
H=np.load('/workspace/scratch/h.npy')
def load(sel, n=None):
    x=np.load('/data/public/train_background.npy',mmap_mode='r'); i=np.where(sel)[0]
    if n: i=i[:n]
    return torch.from_numpy(np.array(x[i]))
