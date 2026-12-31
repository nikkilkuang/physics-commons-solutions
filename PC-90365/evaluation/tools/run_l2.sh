#!/bin/bash
# Level 2 (inside the check container): check.py --verification 2 on the retrained exports (out/l2/seed1 = /l2/seed1).
set -u
run() { local name=$1; shift
  python -I /tools/measure.py /out/m_$name.json -- bash -c "python -I /task/check.py $* > /out/$name.txt 2> /out/$name.err"
  echo "$name: $(tail -1 /out/$name.txt | cut -c1-400)"; }
cd /tmp
sha256sum /l2/seed1/model.onnx /l2/seed1/budget10k/model.onnx /sub/open/model.onnx /sub/budget10k/model.onnx > /out/l2_sha256.txt; cat /out/l2_sha256.txt
python -I /tools/onnx_audit.py /out/onnx_audit_l2.json /l2/seed1/model.onnx /l2/seed1/budget10k/model.onnx > /out/onnx_audit_l2.txt 2>&1; echo "onnx audit rc=$?"
run L2_open /l2/seed1 --verification 2
run L2_b10k /l2/seed1/budget10k --track budget10k --verification 2
echo done
