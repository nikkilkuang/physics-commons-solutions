"""Install the verified curvature outputs at the paths used by the transport check."""
from pathlib import Path
import json

from audit_interval_filters import HESS, REF, OUT


def install():
    for name in REF + HESS:
        for method in ('primary', 'independent'):
            record = json.loads((OUT / f'{name}_{method}.json').read_text())
            assert (record['name'], record['method']) == (name, method)
            result = record['result']
            if name in REF:
                folder = OUT.parent / 'reflection_quartic'
                suffix = 'check' if method == 'primary' else 'audit'
                limit = (200, 531, 149, 399)[REF.index(name)]
            else:
                folder = OUT.parent
                suffix = 'checked' if method == 'primary' else 'audit'
                limit = (10, 30, 18.001, 56.001)[HESS.index(name)]
            assert result['upper'] < limit
            path = folder / f'{name}_{suffix}.json'
            path.write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    install()
