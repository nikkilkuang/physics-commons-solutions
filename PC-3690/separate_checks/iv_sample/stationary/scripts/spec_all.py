"""Run the separate spectral Bernstein check on all 32 records with 4 workers."""
import json
import multiprocessing as mp
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUT, load, records  # noqa: E402
import spec_bernstein  # noqa: E402


def job(k):
    try:
        return spec_bernstein.check(k, cap=4_000_000)
    except Exception as exc:  # report, never hide
        return dict(key=k, error=repr(exc))


def main():
    keys = [r[4] for r in records()]
    size = {}
    for k in keys:
        S = load(k)[4]
        size[k] = max(t['nodes'] for t in S)
    keys.sort(key=lambda k: -size[k])
    out = []
    with mp.get_context('fork').Pool(4) as pool:
        for r in pool.imap_unordered(job, keys):
            out.append(r)
            print(json.dumps(r), flush=True)
            (OUT / 'spectral_all.json').write_text(json.dumps(out, indent=1) + '\n')


if __name__ == '__main__':
    main()
