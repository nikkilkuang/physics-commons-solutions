import json,sys
pat=sys.argv[1] if len(sys.argv)>1 else ''
for l in open('/workspace/trials.jsonl'):
    r=json.loads(l)
    if r.get('status') in ('aborted','validation'): continue
    if pat in r['id'] or pat in r.get('suite','v1'):
        print(f"{r.get('suite','v1')} {r['id']:18s} CE {r.get('val_ce') or 0:.4f} LOGO {r['J_LOGO']:.3f}±{r['J_sigma']:.2f} all {r['J_all']:.3f} | eq {r.get('J_LOGO_equal',0):.3f}/{r.get('J_all_equal',0):.3f} ml {r.get('J_LOGO_meanlog',0):.3f}/{r.get('J_all_meanlog',0):.3f} | "+' '.join(f'{k}:{v:.3g}' for k,v in r['tpr_1e-5_percent'].items())+' | logo '+' '.join(f'{k}:{v:.3g}' for k,v in r.get('tpr_logo_1e-5_percent',{}).items())+f" | {r['train_wall_s']:.0f}s")
