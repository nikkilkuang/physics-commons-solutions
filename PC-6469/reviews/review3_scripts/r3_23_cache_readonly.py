"""Read-only access to the project's cache data/rows_rings.json for r3_14 and r3_20.  (tables6.cached rewrites that file when its key is stale; my rerun of thin_own.py did this once at 15:46:00 UTC, see the report.)
The stored rows are used as they are, so the counts refer to the state of the cache at the time of the run: singly spinning rings with eps<=0.1: 112 at 15:48 and 16:14 UTC, 107 after the project's new selection cut (tables6.py, 16:15 UTC)."""
import sys, os, json; sys.path.insert(0,'solution/code'); sys.dont_write_bytecode=True
import tables6
def readonly():
    def stored(name,tags,make): z=json.load(open(os.path.join(tables6.data,'rows_%s.json'%name))); return z['rows'],[tuple(l) for l in z['loops']]
    tables6.cached=stored; return tables6.ring_rows()
