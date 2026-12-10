"""runs/ 의 트랜스크립트를 결정적으로 채점하고 지표를 모은다. 모델 자가 채점은 쓰지 않는다.

출력: build/grades.csv (실행별), build/metrics.json (집계), METRICS.md (집계 표)
"""
import csv, json, re, statistics as st, sys
from common import EXP, BUILD, SPEC, count_tokens, load_json

QS = load_json(SPEC / "questions.json")
QMAP = {q["id"]: q for q in QS["questions"]}
ARMS = ["N", "V-fixed", "V-section", "GV"]
RUNS = EXP / sys.argv[1] if len(sys.argv) > 1 else EXP / "runs"

# 전체 별칭을 긴 것부터: 짧은 표기가 긴 표기의 일부를 잘못 잡지 않게 한다 (ledger vs ledger-db)
ALIASES = sorted(((a.lower(), typ, ent) for typ, ents in QS["alias"].items()
                  for ent, al in ents.items() for a in al), key=lambda x: -len(x[0]))


def entities(text):
    t, found = text.lower(), set()
    for a, typ, ent in ALIASES:
        if a in t:
            found.add((typ, ent))
            t = t.replace(a, "\0" * len(a))
    return found


def answer_line(result):
    m = re.findall(r"ANSWER:\s*(.*)", result or "")
    return m[-1].replace("`", "").strip() if m else None


def predicted(q, line):
    at = q["answer_type"]
    if line is None:
        return set()
    if at == "severity":
        return {f"SEV{d}" for d in re.findall(r"SEV\s*-?\s*(\d)", line, re.I)}
    if at == "number":
        nums = re.findall(r"\d+", line)
        return {nums[0]} if nums else set()
    return {ent for typ, ent in entities(line) if typ == at}


def parse(path):
    tool_calls, tool_names, tool_text, result = 0, {}, [], None
    seen, per_call = set(), []
    for l in open(path, encoding="utf-8"):
        try:
            e = json.loads(l)
        except json.JSONDecodeError:
            continue
        if e.get("type") == "assistant":
            mid = e["message"].get("id")
            if mid not in seen:
                seen.add(mid)
                uu = e["message"].get("usage", {})
                per_call.append(uu.get("input_tokens", 0) + uu.get("cache_creation_input_tokens", 0) + uu.get("cache_read_input_tokens", 0))
            for c in e["message"].get("content", []):
                if c.get("type") == "tool_use":
                    tool_calls += 1
                    tool_names[c["name"]] = tool_names.get(c["name"], 0) + 1
        elif e.get("type") == "user":
            content = e["message"].get("content")
            for c in content if isinstance(content, list) else []:
                if c.get("type") == "tool_result":
                    cc = c.get("content")
                    if isinstance(cc, list):
                        tool_text.append("".join(x.get("text", "") for x in cc if isinstance(x, dict)))
                    elif isinstance(cc, str):
                        tool_text.append(cc)
        elif e.get("type") == "result":
            result = e
    return tool_calls, tool_names, "\n".join(tool_text), result, per_call


rows = []
for arm in ARMS:
    for path in sorted((RUNS / arm).glob("*.jsonl")):
        qid, rep = path.stem.split("-r")
        q = QMAP[qid]
        meta = json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8"))
        calls, names, ttext, res, per_call = parse(path)
        first = per_call[0] if per_call else 0
        u = (res or {}).get("usage") or {}
        line = answer_line((res or {}).get("result"))
        pred, gold = predicted(q, line), set(q["answer"])
        tp = len(pred & gold)
        prec = tp / len(pred) if pred else 0.0
        rec = tp / len(gold)
        rows.append({
            "arm": arm, "qid": qid, "group": q["group"], "rep": int(rep),
            "correct": int(pred == gold), "precision": round(prec, 3), "recall": round(rec, 3),
            "f1": round(2 * prec * rec / (prec + rec), 3) if prec + rec else 0.0,
            "answer": line, "predicted": "|".join(sorted(pred)),
            "tool_calls": calls, "tool_result_chars": len(ttext), "tool_result_tokens": count_tokens(ttext),
            "input_tokens": u.get("input_tokens", 0), "cache_creation": u.get("cache_creation_input_tokens", 0),
            "cache_read": u.get("cache_read_input_tokens", 0), "output_tokens": u.get("output_tokens", 0),
            "input_total": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0),
            "num_turns": (res or {}).get("num_turns"), "duration_ms": (res or {}).get("duration_ms"),
            "wall_s": meta["wall_s"], "cost_usd": (res or {}).get("total_cost_usd"),
            "is_error": (res or {}).get("is_error"), "has_result": res is not None,
            "started_at": meta["started_at"],
            # 사후 추가 지표: arm마다 다른 고정 오버헤드(시스템 프롬프트·도구 정의)를 뺀, 검색 결과와 대화가 늘린 입력
            "first_turn_input": first, "api_calls": len(per_call),
            "variable_input": sum(x - first for x in per_call),
        })

BUILD.mkdir(exist_ok=True)
with open(BUILD / "grades.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)


def agg(rs):
    m = lambda k: round(st.mean(r[k] for r in rs), 1)
    md = lambda k: round(st.median(r[k] for r in rs), 1)
    return {"n": len(rs), "correct": sum(r["correct"] for r in rs), "accuracy": round(sum(r["correct"] for r in rs) / len(rs), 3),
            "f1_mean": round(st.mean(r["f1"] for r in rs), 3),
            "tool_calls_mean": m("tool_calls"), "tool_result_tokens_mean": m("tool_result_tokens"),
            "input_total_mean": m("input_total"), "input_total_median": md("input_total"),
            "output_tokens_mean": m("output_tokens"), "duration_s_mean": round(st.mean(r["duration_ms"] for r in rs) / 1000, 2),
            "duration_s_median": round(st.median(r["duration_ms"] for r in rs) / 1000, 2),
            "turns_mean": m("num_turns"), "first_turn_input_median": md("first_turn_input"),
            "variable_input_mean": m("variable_input")}


M = {"runs": len(rows), "missing_result": [f"{r['arm']}:{r['qid']}:{r['rep']}" for r in rows if not r["has_result"]],
     "arms": {}, "groups": {}, "questions": {}}
for arm in ARMS:
    ra = [r for r in rows if r["arm"] == arm]
    if not ra:
        continue
    M["arms"][arm] = agg(ra)
    M["groups"][arm] = {g: agg([r for r in ra if r["group"] == g]) for g in ("single", "multi", "global")
                        if any(r["group"] == g for r in ra)}
    M["questions"][arm] = {qid: {"correct": sum(r["correct"] for r in ra if r["qid"] == qid),
                                 "f1_mean": round(st.mean(r["f1"] for r in ra if r["qid"] == qid), 3),
                                 "answers": [r["predicted"] for r in ra if r["qid"] == qid]}
                           for qid in QMAP if any(r["qid"] == qid for r in ra)}

# 서버 호출 로그: 검색 한 번에 걸린 시간
calls = {}
for arm in ("V-fixed", "V-section", "GV"):
    p = EXP / "logs" / f"{arm}.calls.jsonl"
    if p.exists():
        t0 = min(r["started_at"] for r in rows)  # 카나리 호출은 빼고 이번 실행분만 센다
        L = [x for x in (json.loads(l) for l in open(p, encoding="utf-8")) if x["ts"] >= t0]
        calls[arm] = {"calls": len(L), "ms_mean": round(st.mean(x["ms"] for x in L), 1),
                      "chars_mean": round(st.mean(x["chars"] for x in L), 1)}
M["server_calls"] = calls
(BUILD / "metrics.json").write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")


def pct(a, b):
    return f"{(a - b) / b * 100:+.1f}%" if b else "n/a"


base = M["arms"].get("N")
L = ["# METRICS", "", f"실행 {M['runs']}회, result 없는 실행 {len(M['missing_result'])}건. 토큰은 result 이벤트 usage, 도구 결과 토큰은 o200k 근사치.",
     "델타는 N(Claude Code 기본 검색) 대비. 계산식: (arm - N) / N × 100.",
     "고정분 제외 입력(사후 추가 지표) = 실행 안의 API 호출마다 (그 호출의 입력 - 첫 호출의 입력)을 더한 값. N은 기본 도구 정의 때문에 매 호출 입력이 약 2,100토큰 커서, 처리한 입력 토큰만으로 비교하면 N이 실제보다 비싸게 보인다.", "",
     "## arm 전체 (각 36회)", "",
     "| arm | 정답 | 정답률 | F1 평균 | 도구 호출 | 도구 결과 토큰 | 처리한 입력 토큰 | Δ입력 | 출력 토큰 | 소요(초, 평균) | Δ시간 | 턴 | 첫 턴 입력(중앙값) | 고정분 제외 입력 | Δ고정분 제외 |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for arm, a in M["arms"].items():
    L.append(f"| {arm} | {a['correct']}/{a['n']} | {a['accuracy']} | {a['f1_mean']} | {a['tool_calls_mean']} | {a['tool_result_tokens_mean']} | "
             f"{a['input_total_mean']} | {pct(a['input_total_mean'], base['input_total_mean'])} | {a['output_tokens_mean']} | "
             f"{a['duration_s_mean']} | {pct(a['duration_s_mean'], base['duration_s_mean'])} | {a['turns_mean']} | "
             f"{a['first_turn_input_median']} | {a['variable_input_mean']} | {pct(a['variable_input_mean'], base['variable_input_mean'])} |")
L += ["", "## 질문 그룹별 (arm × 그룹, 각 12회)", "",
      "| arm | 그룹 | 정답 | F1 평균 | 도구 호출 | 도구 결과 토큰 | 처리한 입력 토큰 | 고정분 제외 입력 | 소요(초) |", "|---|---|---|---|---|---|---|---|---|"]
for arm, gs in M["groups"].items():
    for g, a in gs.items():
        L.append(f"| {arm} | {g} | {a['correct']}/{a['n']} | {a['f1_mean']} | {a['tool_calls_mean']} | {a['tool_result_tokens_mean']} | {a['input_total_mean']} | {a['variable_input_mean']} | {a['duration_s_mean']} |")
L += ["", "## 문항별 정답 수 (3회 중)", "", "| 문항 | " + " | ".join(M["questions"]) + " |", "|---|" + "---|" * len(M["questions"])]
for qid in QMAP:
    L.append(f"| {qid} | " + " | ".join(f"{M['questions'][a][qid]['correct']}/3 (F1 {M['questions'][a][qid]['f1_mean']})"
                                       for a in M["questions"] if qid in M["questions"][a]) + " |")
L += ["", "## 검색 서버 호출", "", "| arm | 호출 수 | 1회 평균(ms) | 1회 평균 응답 글자 |", "|---|---|---|---|"]
for arm, c in calls.items():
    L.append(f"| {arm} | {c['calls']} | {c['ms_mean']} | {c['chars_mean']} |")
(EXP / ("METRICS.md" if RUNS.name == "runs" else f"METRICS.{RUNS.name}.md")).write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
