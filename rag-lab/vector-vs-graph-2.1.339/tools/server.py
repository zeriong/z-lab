"""localhost MCP 검색 서버. arm마다 하나씩 띄운다.

  vector: 질의 임베딩과 코사인 유사도가 높은 청크 top-5를 돌려준다
  graph : vector와 같은 top-5 청크 + 질의·상위 3청크에 나온 개체에서 2단계까지 이어진 그래프 관계(최대 40줄)

도구 이름(search)과 설명은 모든 arm에서 같다. 다른 것은 돌려주는 내용뿐이다.
"""
import argparse, json, threading, time
from collections import deque
import numpy as np
import uvicorn
from mcp.server.mcpserver import MCPServer
from sentence_transformers import SentenceTransformer
from common import BUILD, SPEC, EMBED_MODEL

K, SEED_CHUNKS, MAX_EDGES, MAX_HOPS = 5, 3, 40, 2
DESC = "모아마켓 사내 위키를 검색합니다. 질의와 관련된 위키 내용을 돌려줍니다."

ap = argparse.ArgumentParser()
ap.add_argument("--mode", choices=["vector", "graph"], required=True)
ap.add_argument("--index", required=True)
ap.add_argument("--port", type=int, required=True)
ap.add_argument("--log", required=True)
args = ap.parse_args()

rows = [json.loads(l) for l in open(BUILD / "index" / args.index / "chunks.jsonl", encoding="utf-8")]
emb = np.load(BUILD / "index" / args.index / "emb.npy")
model = SentenceTransformer(EMBED_MODEL, device="mps")
lock = threading.Lock()
onto = json.loads((SPEC / "ontology.json").read_text(encoding="utf-8"))

if args.mode == "graph":
    G = json.loads((BUILD / "graph.json").read_text(encoding="utf-8"))
    NODES = {n["name"]: n for n in G["nodes"]}
    EDGES = G["edges"]
    ADJ = {}
    for i, e in enumerate(EDGES):
        ADJ.setdefault(e["s"], []).append((i, e["o"]))
        ADJ.setdefault(e["o"], []).append((i, e["s"]))
    SURF = []  # (표기, 노드) — 긴 표기부터
    for n in G["nodes"]:
        for s in {n["name"], *n["aliases"]}:
            if len(s) >= 2:
                SURF.append((s.lower(), n["name"]))
    SURF.sort(key=lambda x: -len(x[0]))


def find_nodes(text):
    t, out = text.lower(), []
    for surf, name in SURF:
        if surf in t and name not in out:
            out.append(name)
    return out


def bfs(seeds):
    dist, dq = {s: 0 for s in seeds}, deque(seeds)
    while dq:
        u = dq.popleft()
        if dist[u] >= MAX_HOPS:
            continue
        for _, v in ADJ.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                dq.append(v)
    return dist


def graph_section(query, top_rows):
    sq = find_nodes(query)
    sc = [n for n in find_nodes("\n".join(r["text"] for r in top_rows[:SEED_CHUNKS])) if n not in sq]
    dq_, dc_ = bfs(sq), bfs(sc)
    INF = 99
    scored = []
    for i, e in enumerate(EDGES):
        a, b = e["s"], e["o"]
        hq = min(dq_.get(a, INF), dq_.get(b, INF))
        hc = min(dc_.get(a, INF), dc_.get(b, INF))
        if min(hq, hc) <= MAX_HOPS - 1:  # 한쪽 끝이 시드에서 1단계 이내 → 관계가 2단계까지 닿는다
            scored.append((min(2 * hq, 2 * hc + 1), i))
    scored.sort()
    lines = []
    for _, i in scored[:MAX_EDGES]:
        e = EDGES[i]
        lines.append(f"{e['s']} --{e['r']}({onto['relations'][e['r']]['label']})--> {e['o']}   [{', '.join(d + '.md' for d in e['docs'])}]")
    attr_lines = []
    for n in (sq + sc)[:12]:
        a = NODES.get(n, {}).get("attributes") or {}
        if a:
            attr_lines.append(f"{n}: " + ", ".join(f"{k}={v}" for k, v in a.items()))
    out = [f"[지식 그래프] 질의와 상위 검색 결과에 나온 개체({', '.join((sq + sc)[:12]) or '없음'})에서 2단계까지 이어진 관계 {len(lines)}개"]
    out += lines or ["(관계 없음)"]
    if attr_lines:
        out += ["", "[개체 속성]"] + attr_lines
    return "\n".join(out), len(lines)


server = MCPServer("wiki")


@server.tool(description=DESC)
def search(query: str) -> str:
    t = time.time()
    with lock:
        q = model.encode([query], normalize_embeddings=True)[0]
    scores = emb @ q
    top = np.argsort(-scores)[:K]
    top_rows = [rows[i] for i in top]
    parts = [f"[검색 결과 {K}건]"]
    for rank, i in enumerate(top, 1):
        parts.append(f"[{rank}] {rows[i]['doc']}.md · 유사도 {scores[i]:.3f}\n{rows[i]['text']}")
    n_edges = 0
    if args.mode == "graph":
        g, n_edges = graph_section(query, top_rows)
        parts.append(g)
    text = "\n\n".join(parts)
    with open(args.log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": time.time(), "query": query, "ms": round((time.time() - t) * 1000, 1),
                            "chars": len(text), "edges": n_edges, "top_docs": [rows[i]["doc"] for i in top]},
                           ensure_ascii=False) + "\n")
    return text


if __name__ == "__main__":
    app = server.streamable_http_app(stateless_http=True, host="127.0.0.1")
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")
