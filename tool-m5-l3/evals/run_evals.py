import re, json, statistics

def match_arg(expected, actual, rule):
    if actual is None:
        return False
    if rule == "exact":   return expected == actual
    if rule == "norm":    return str(expected).strip().lower() == str(actual).strip().lower()
    if rule == "num":     return abs(float(expected) - float(actual)) <= 0.01
    if rule == "present": return True
    raise ValueError(rule)

def score_case(case, out):
    called = [c["name"] for c in out["calls"]]
    exp = case["expected_tools"]
    selection = (called_dedup(called) == exp) if case.get("ordered") else (set(called) == set(exp))

    total = hits = 0
    for tool, args in case["expected_args"].items():
        call = next((c for c in out["calls"] if c["name"] == tool), None)
        for k, (val, rule) in args.items():
            total += 1
            hits += bool(call) and match_arg(val, call["args"].get(k), rule)
    args_score = hits / total if total else None

    final = out["final"] or ""
    chk = case["success"]
    success = (
        out.get("stopped") != "max_turns"
        and not set(called) & set(case["forbidden_tools"])
        and all(s.lower() in final.lower() for s in chk.get("contains", []))
        and not any(s.lower() in final.lower() for s in chk.get("not_contains", []))
        and (re.search(chk["regex"], final, re.I) if "regex" in chk else True)
    )
    return {"id": case["id"], "category": case["category"], "selection": selection,
            "args": args_score, "success": bool(success), "trace_id": out["trace_id"],
            "n_calls": len(called)}

def called_dedup(seq):
    return [x for i, x in enumerate(seq) if i == 0 or seq[i - 1] != x]
