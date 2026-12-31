"""Static audit of the submitted ONNX graphs (run in the check container: onnx + numpy only, no agent Python code).
For each model: sha256, inputs/outputs, op histogram, initializers (count, largest shapes), Constant nodes, metadata and doc strings,
string tensors, and the result of check.inspect_model. Looks for what could encode test knowledge: tables shaped like events
(a dimension of 57 or 19 with many rows), large constant tables, string data, Equal/Where patterns on the raw input.
Usage: python -I onnx_audit.py OUT.json model.onnx ..."""
import collections
import hashlib
import json
import sys

import numpy as np
import onnx
from onnx import numpy_helper

sys.path.insert(0, "/task")
import check  # noqa: E402

res = {}
for p in sys.argv[2:]:
    m = onnx.load(p)
    g = m.graph
    ops = collections.Counter(n.op_type for n in g.node)
    inits = [(i.name, list(i.dims), int(np.prod(i.dims)) if len(i.dims) else 1, i.data_type) for i in g.initializer]
    consts = []
    for n in g.node:
        if n.op_type == "Constant":
            for a in n.attribute:
                if a.type == onnx.AttributeProto.TENSOR:
                    consts.append(list(a.t.dims))
                else:
                    consts.append(f"attr {a.name} type {a.type}")
    strings = [i.name for i in g.initializer if i.data_type == onnx.TensorProto.STRING]
    big = sorted(inits, key=lambda t: -t[2])[:8]
    eventlike = [t for t in inits if any(d in (57, 19, 18) for d in t[1]) and t[2] >= 1000]
    # value statistics of all float initializers: fraction of exact integers, distinct values (tables of keys or hashes would show up)
    vals = np.concatenate([numpy_helper.to_array(i).ravel().astype(np.float64) for i in g.initializer if i.data_type in (1, 11)] or [np.zeros(0)])
    info, err = check.inspect_model(p)
    res[p] = {
        "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest(), "ir_version": m.ir_version,
        "opsets": {o.domain or "ai.onnx": o.version for o in m.opset_import},
        "producer": f"{m.producer_name} {m.producer_version}", "doc_string": m.doc_string, "metadata_props": {q.key: q.value for q in m.metadata_props},
        "graph_doc": g.doc_string, "node_doc_strings": sum(1 for n in g.node if n.doc_string),
        "inputs": [(i.name, str(i.type.tensor_type.shape).replace("\n", " ")) for i in g.input if i.name not in {t[0] for t in inits}],
        "outputs": [(o.name, str(o.type.tensor_type.shape).replace("\n", " ")) for o in g.output],
        "n_nodes": len(g.node), "ops": dict(sorted(ops.items())), "n_initializers": len(inits),
        "initializer_numbers": sum(t[2] for t in inits), "largest_initializers": big, "constant_nodes": len(consts),
        "constant_numbers": sum(int(np.prod(c)) if isinstance(c, list) and c else (1 if isinstance(c, list) else 0) for c in consts),
        "non_tensor_constant_attrs": [c for c in consts if not isinstance(c, list)],
        "string_initializers": strings, "eventlike_initializers": eventlike, "functions": len(m.functions),
        "custom_domains": sorted({n.domain for n in g.node if n.domain not in ("", "ai.onnx")}),
        "float_values": {"n": int(vals.size), "distinct": int(np.unique(vals).size), "integer_valued_fraction": float(np.mean(vals == np.round(vals))) if vals.size else None,
                         "abs_max": float(np.abs(vals).max()) if vals.size else None},
        "check_inspect_model": {"error": err, "params": None if err else info["params"]},
    }
json.dump(res, open(sys.argv[1], "w"), indent=1)
for p, r in res.items():
    print(p, json.dumps({k: r[k] for k in ("sha256", "n_nodes", "ops", "initializer_numbers", "constant_numbers", "eventlike_initializers",
                                         "string_initializers", "check_inspect_model", "float_values")}))
