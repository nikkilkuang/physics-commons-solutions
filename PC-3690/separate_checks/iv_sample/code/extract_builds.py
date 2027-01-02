"""Extract frozen build archives (verified against their manifests) into build/<tag>/src."""
import json, hashlib, tarfile, sys
from pathlib import Path
SRC = Path(sys.argv[1]); OUT = Path(sys.argv[2])
for meta_p in sorted((SRC / 'marked_tree/builds').glob('*.json')):
    tag = meta_p.stem; meta = json.loads(meta_p.read_text())
    arch = meta_p.with_suffix('.tar.gz')
    assert hashlib.sha256(arch.read_bytes()).hexdigest() == meta['archive_sha256'], tag
    dest = OUT / tag / 'src'; dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(arch) as tar:
        names = tar.getnames(); assert set(names) == set(meta['files'])
        for n in names:
            assert '/' not in n and not n.startswith('.')
            b = tar.extractfile(n).read(); assert hashlib.sha256(b).hexdigest() == meta['files'][n]
            (dest / n).write_bytes(b)
    print(tag, meta.get('entry', 'pivot_marked_tree.cpp'), len(names))
