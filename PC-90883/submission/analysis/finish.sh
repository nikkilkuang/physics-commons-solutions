#!/bin/bash
# finish.sh: after assemble.py. Figures, section-9 test on the validation file, README, copy into the submission folder, commit there. Every step stops the script if it fails.
set -e; export PYTHONDONTWRITEBYTECODE=1
cd /workspace/code; O=${O:-/workspace/submission};          # another folder for a rehearsal: O=... finish.sh --sub ... --out ...
 V=/data/TFlaT_validation_samples.parquet; mkdir -p /workspace/figures "$O/figures"
S=$(ls "$O"/validation/predictions_seed*.parquet | sort -V); R=$(ls "$O"/reference/validation/predictions_seed*.parquet | sort -V)
python valcheck.py --submission $S --reference $R --report /workspace/runs/final_report.json
cp /workspace/runs/final_report.json "$O/validation/section9_report.json"
python figures.py calibration --truth $V --submission $S --reference $R --out /workspace/figures/calibration.png > "$O/validation/calibration_bins.txt"
python figures.py curves --submission $(ls "$O"/networks/seed*/curves.csv | sort -V) --reference $(ls "$O"/reference/networks/seed*/curves.csv | sort -V) --out /workspace/figures/curves.png
M=$(python -c "import json; r = json.load(open('$O/validation/all_metrics.json')); e = [m['eps'] for k, m in r.items() if k.startswith('reference')]; print(sum(e) / len(e))")
python figures.py ablation --folder /workspace/runs/ablation --tflat "$M" --out /workspace/figures/ablation.png
python figures.py seeds --metrics "$O/validation/all_metrics.json" --out /workspace/figures/seeds.png
python groups.py --submission $S --reference $R --report "$O/validation/groups.json" > /dev/null
python averages.py --submission $S --reference $R --report "$O/validation/averages.json" > /dev/null
python mass_peaks.py --submission $S --reference $R --out /workspace/figures/mass_peaks.png --report "$O/validation/mass_peaks.json" > /dev/null
for d in $(ls -d "$O"/networks/seed* "$O"/networks_without_identification/seed* | sort -V); do echo "== ${d#$O/}"; python -W ignore "$O/code/tests.py" --data $V --network "$d/net.pt" --events 2000; done > "$O/validation/artefact_tests.txt"
python -W ignore votes.py --network "$(ls -d "$O"/networks/seed* | sort -V | head -1)/net.pt" --out /workspace/figures/votes.png --report "$O/validation/votes.json"
python learning_final.py --metrics "$O/validation/all_metrics.json" --out /workspace/figures/learning.png --report "$O/validation/learning.json"
cp /workspace/runs/robust/final/robust.json "$O/validation/robust.json"          # robust.py, run beforehand (about an hour on 10 CPU threads)
cp /workspace/runs/fingerprint/seed1.json "$O/validation/fingerprint.json"; cp /workspace/runs/cpu_check/result.json "$O/validation/cpu_against_gpu.json"          # fingerprint_final.py and cpu_check.py, run beforehand
O="$O" bash finish_text.sh "$@"
