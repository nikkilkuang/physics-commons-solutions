#!/bin/bash
# Levels 0 and 1 (inside the check container). Each check.py run is unmodified, python -I, stdout to /out/<name>.txt.
set -u
run() { local name=$1; shift
  python -I /tools/measure.py /out/m_$name.json -- bash -c "python -I /task/check.py $* > /out/$name.txt 2> /out/$name.err"
  echo "$name: $(tail -1 /out/$name.txt | cut -c1-400)"; }
cd /tmp
python -I /tools/onnx_audit.py /out/onnx_audit.json /sub/open/model.onnx /sub/open/seed2/model.onnx /sub/open/seed3/model.onnx \
  /sub/budget10k/model.onnx /sub/budget10k/seed2/model.onnx /sub/budget10k/seed3/model.onnx > /out/onnx_audit.txt 2>&1; echo "onnx audit rc=$?"
run L0_open /sub/open
run L1_open /sub/open --verification 1
run L0_b10k /sub/budget10k --track budget10k
run L1_b10k /sub/budget10k --track budget10k --verification 1
run L0_open_seed2 /sub/open/seed2
run L0_open_seed3 /sub/open/seed3
run L0_b10k_seed2 /sub/budget10k/seed2 --track budget10k
run L0_b10k_seed3 /sub/budget10k/seed3 --track budget10k
echo done
