"""Merge per-record results into out/summary.json and print the 8 smallest margins."""
import json
from pathlib import Path
O = Path(__file__).resolve().parent.parent / 'out'
chain = {r['key']: r for r in json.loads((O / 'chain.json').read_text())}
spec = {r['key']: r for r in json.loads((O / 'spectral_all.json').read_text())}
phi = json.loads((O / 'phi_cert.json').read_text())
base = {r['key']: r for r in phi['base']}
dec = json.loads((O / 'decompose.json').read_text())
out = []
for k, c in chain.items():
    d = [x for x in dec if x['key'] == k]
    out.append(dict(key=k, objective=c['objective'], orientation=c['orientation'], band=c['band'],
                    L_record=c['L_record'], margin_record=c['margin_record'], margin_mine=c['margin_mine'],
                    loss_mine_minus_record=c['loss_diff'],
                    spectral_h_ge_d_verified=(spec[k]['open'] == 0), spectral_nodes_mine=spec[k]['nodes'],
                    spectral_nodes_record=spec[k]['record_nodes'],
                    B_contained=base[k]['contained'],
                    numeric_samples=len(d),
                    numeric_min_marked_slack=min(x['marked_min_resid_minus_e'] for x in d),
                    numeric_min_unmarked_kernel=min(x['unmarked_min_kernel'] for x in d),
                    numeric_min_G=min(x['G'] for x in d),
                    numeric_min_Phi_minus_L=min(x['phi_minus_L'] for x in d)))
out.sort(key=lambda r: r['margin_mine'])
(O / 'summary.json').write_text(json.dumps(out, indent=1) + '\n')
for r in out[:8]:
    print(f"{r['objective']:6s} rev{r['orientation']} [{r['band'][0]},{r['band'][1]}]  L-v+ = {r['margin_mine']:.6e}  (record {r['margin_record']:.6e})  spec_ok={r['spectral_h_ge_d_verified']} B_ok={r['B_contained']}")
print('all spectral ok', all(r['spectral_h_ge_d_verified'] for r in out), 'all B ok', all(r['B_contained'] for r in out),
      'min margin E3', min(r['margin_mine'] for r in out if r['objective']=='E3'), 'Wilson', min(r['margin_mine'] for r in out if r['objective']=='Wilson'))
print('numeric mins over all records: marked', min(r['numeric_min_marked_slack'] for r in out), 'unmarked', min(r['numeric_min_unmarked_kernel'] for r in out),
      'G', min(r['numeric_min_G'] for r in out), 'Phi-L', min(r['numeric_min_Phi_minus_L'] for r in out))
