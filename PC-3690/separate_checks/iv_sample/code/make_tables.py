import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import iv2
t = iv2.Tangents(sys.argv[1]); print({k: len(v) for k, v in t.g.items()})
