import json, sys
from pathlib import Path

def props(node, found):
    if isinstance(node, dict):
        if isinstance(node.get("properties"), dict):
            found.update(node["properties"])
        for v in node.values():
            props(v, found)
    elif isinstance(node, list):
        for v in node:
            props(v, found)

def params(op):
    out = {}
    for p in op.get("parameters") or []:
        if isinstance(p, dict) and "name" in p:
            out[p["name"]] = bool(p.get("required"))
    return out

def ops(doc):
    found = {}
    for path, methods in (doc.get("paths") or {}).items():
        if not isinstance(methods, dict):
            continue
        for method, op in methods.items():
            if isinstance(op, dict):
                found[f"{method.upper()} {path}"] = op
    return found

def main():
    if len(sys.argv) != 3:
        print("usage: python spec-break.py <old.json> <new.json>", file=sys.stderr)
        return 2
    old = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    new = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    hits = []
    old_ops, new_ops = ops(old), ops(new)
    for key in sorted(set(old_ops) | set(new_ops)):
        op_old, op_new = old_ops.get(key, {}), new_ops.get(key, {})
        po, pn = set(), set()
        props(op_old, po)
        props(op_new, pn)
        for name in sorted(po - pn):
            hits.append(f"removed field: {key} {name}")
        a, b = params(op_old), params(op_new)
        for name in sorted(set(a) | set(b)):
            if b.get(name) and not a.get(name):
                hits.append(f"parameter required: {key} {name}")
    if not hits:
        print("spec-break: none")
        return 0
    print("\n".join(hits))
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
