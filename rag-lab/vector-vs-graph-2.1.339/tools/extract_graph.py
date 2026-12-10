"""온톨로지를 준 Claude(Sonnet, claude -p)가 문서마다 트리플을 추출하고, 결과를 하나의 그래프로 합친다.

상태 인지형: build/extraction/<doc>.json 이 있으면 그 문서는 건너뛴다(z-lab 제6조).
출력: build/extraction/*.json (원문 응답 + usage), build/graph.json, build/extraction_eval.json
"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from common import BUILD, SPEC, load_docs, load_json

RUN_CWD = os.environ.get("RAG_RUN_CWD", "/private/tmp/claude-501/s/145620327215/scratchpad/rag-run")
EMPTY_MCP = os.path.join(RUN_CWD, "empty-mcp.json")
OUT = BUILD / "extraction"
ONTO = (SPEC / "ontology.json").read_text(encoding="utf-8")

PROMPT = """아래 온톨로지에 맞춰 문서에서 개체와 관계를 추출하세요.

규칙:
- 온톨로지에 있는 클래스와 관계 이름만 쓰세요. 없는 관계는 만들지 마세요.
- 문서에 적힌 사실만 추출하고, 추측해서 채우지 마세요.
- 서비스와 데이터스토어는 문서에 적힌 영문 ID를 name으로 쓰고, 한국어 이름은 aliases에 넣으세요.
- 사람은 성명, 팀은 팀 이름, 장애는 INC 번호, 결정은 ADR 번호를 name으로 쓰세요.
- 속성(severity, date, status)은 attributes에 넣으세요.
- JSON 하나만 출력하세요. 코드 블록이나 설명을 붙이지 마세요.

출력 형식:
{{"entities": [{{"name": "...", "type": "Service", "aliases": ["..."]}}],
 "relations": [{{"subject": "...", "relation": "dependsOn", "object": "..."}}],
 "attributes": [{{"entity": "...", "key": "severity", "value": "..."}}]}}

온톨로지:
{onto}

문서 ({slug}.md):
{text}
"""


def call(slug, text):
    dst = OUT / f"{slug}.json"
    if dst.exists():
        return slug, "skip"
    t = time.time()
    p = subprocess.run(
        ["claude", "-p", PROMPT.format(onto=ONTO, slug=slug, text=text),
         "--model", "sonnet", "--setting-sources", "project,local",
         "--strict-mcp-config", "--mcp-config", EMPTY_MCP, "--tools", "",
         "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"],
        cwd=RUN_CWD, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=600)
    wall = time.time() - t
    try:
        res = json.loads(p.stdout)
    except json.JSONDecodeError:
        return slug, f"bad stdout: {p.stdout[:200]} {p.stderr[:200]}"
    raw = res.get("result", "")
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        parsed = json.loads(m.group(0)) if m else None
    except json.JSONDecodeError:
        parsed = None
    dst.write_text(json.dumps({"doc": slug, "wall_s": round(wall, 2), "parsed": parsed, "raw": raw,
                               "usage": res.get("usage"), "duration_ms": res.get("duration_ms"),
                               "model": list((res.get("modelUsage") or {}).keys()),
                               "is_error": res.get("is_error")}, ensure_ascii=False, indent=1), encoding="utf-8")
    return slug, "ok" if parsed else "parse-fail"


def norm(name):
    s = str(name).strip().strip("`").strip()
    return s.lower() if re.fullmatch(r"[A-Za-z0-9\-_.]+", s) else s.replace(" ", "")


def merge():
    onto = json.loads(ONTO)
    nodes, edges, attrs = {}, {}, {}
    for f in sorted(OUT.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        g = d["parsed"] or {}
        for e in g.get("entities", []):
            k = norm(e.get("name", ""))
            if not k:
                continue
            n = nodes.setdefault(k, {"name": k, "types": {}, "aliases": set(), "docs": set()})
            n["types"][e.get("type")] = n["types"].get(e.get("type"), 0) + 1
            n["aliases"].update(a for a in e.get("aliases", []) or [] if a)
            n["docs"].add(d["doc"])
        for r in g.get("relations", []):
            s, rel, o = norm(r.get("subject", "")), r.get("relation"), norm(r.get("object", ""))
            if not s or not o or rel not in onto["relations"]:
                continue
            for k in (s, o):
                nodes.setdefault(k, {"name": k, "types": {}, "aliases": set(), "docs": set()})
            edges.setdefault((s, rel, o), set()).add(d["doc"])
        for a in g.get("attributes", []):
            k = norm(a.get("entity", ""))
            if k:
                attrs.setdefault(k, {})[a.get("key")] = a.get("value")
    graph = {
        "nodes": [{"name": n["name"], "type": max(n["types"], key=n["types"].get) if n["types"] else None,
                   "aliases": sorted(n["aliases"]), "docs": sorted(n["docs"]), "attributes": attrs.get(k, {})}
                  for k, n in sorted(nodes.items())],
        "edges": [{"s": s, "r": r, "o": o, "docs": sorted(docs)} for (s, r, o), docs in sorted(edges.items())],
    }
    (BUILD / "graph.json").write_text(json.dumps(graph, ensure_ascii=False, indent=1), encoding="utf-8")
    return graph


def truth():
    W = load_json(SPEC / "world.json")
    t = set()
    for team, v in W["teams"].items():
        for p in v["members"]:
            t.add((p, "memberOf", team))
        t.add((v["lead"], "leads", team))
    for s, v in W["services"].items():
        t.add((s, "ownedBy", v["owner"]))
        t |= {(s, "dependsOn", d) for d in v["dependsOn"]}
        t |= {(s, "usesStore", d) for d in v["stores"]}
    for d, v in W["datastores"].items():
        t.add((d, "operatedBy", v["operator"]))
    for i, v in W["incidents"].items():
        i2 = i.lower()
        t |= {(i2, "affected", s) for s in v["affected"]}
        t.add((i2, "rootCause", v["rootCause"]))
        t.add((i2, "resolvedBy", v["resolvedBy"]))
    for a, v in W["decisions"].items():
        a2 = a.lower()
        t.add((a2, "decidedBy", v["decidedBy"]))
        t |= {(a2, "appliesTo", x) for x in v["appliesTo"]}
        if v["supersedes"]:
            t.add((a2, "supersedes", v["supersedes"].lower()))
        if v["motivatedBy"]:
            t.add((a2, "motivatedBy", v["motivatedBy"].lower()))
    return t


def evaluate(graph):
    got = {(e["s"], e["r"], e["o"]) for e in graph["edges"]}
    # 리드는 그 팀 소속이기도 하다: leads 를 뽑았으면 memberOf 도 뽑은 것으로 센다
    got_inf = got | {(s, "memberOf", o) for s, r, o in got if r == "leads"}
    T = truth()
    tp = got_inf & T
    by_rel = {}
    for r in sorted({x[1] for x in T}):
        tr = {x for x in T if x[1] == r}
        gr = {x for x in got if x[1] == r}
        by_rel[r] = {"truth": len(tr), "extracted": len(gr), "recall": round(len(tr & got_inf) / len(tr), 3),
                     "precision": round(len(gr & T) / len(gr), 3) if gr else None}
    usage = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(OUT.glob("*.json"))]
    tok = lambda k: sum((u["usage"] or {}).get(k, 0) or 0 for u in usage)
    rep = {
        "docs": len(usage), "parse_fail": [u["doc"] for u in usage if not u["parsed"]],
        "models": sorted({m for u in usage for m in u["model"]}),
        "nodes": len(graph["nodes"]), "edges": len(graph["edges"]),
        "truth_triples": len(T), "extracted_triples": len(got),
        "precision": round(len(got & T) / len(got), 3), "recall": round(len(tp) / len(T), 3),
        "false_positives": sorted(list(x) for x in got - T),
        "missed": sorted(list(x) for x in T - got_inf),
        "by_relation": by_rel,
        "tokens": {"input": tok("input_tokens"), "cache_creation": tok("cache_creation_input_tokens"),
                   "cache_read": tok("cache_read_input_tokens"), "output": tok("output_tokens")},
        "sum_duration_s": round(sum(u["duration_ms"] or 0 for u in usage) / 1000, 1),
    }
    (BUILD / "extraction_eval.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    return rep


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    docs = load_docs()
    if "--merge-only" not in sys.argv:
        t0 = time.time()
        with ThreadPoolExecutor(6) as ex:
            for slug, st in ex.map(lambda kv: call(kv[0], kv[1]["text"]), docs.items()):
                print(slug, st, flush=True)
        print("wall_s", round(time.time() - t0, 1))
    rep = evaluate(merge())
    print(json.dumps({k: rep[k] for k in ("docs", "parse_fail", "models", "nodes", "edges", "truth_triples",
                                          "extracted_triples", "precision", "recall", "tokens", "sum_duration_s")},
                     ensure_ascii=False))
