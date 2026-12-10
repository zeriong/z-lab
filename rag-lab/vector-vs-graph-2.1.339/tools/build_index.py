"""청킹 전략별 벡터 인덱스를 만들고, LLM 없이 검색 품질만 재는 오프라인 평가를 한다.

출력:
  build/index/<strategy>/chunks.jsonl, emb.npy
  build/offline_eval.json, build/offline_eval.md
"""
import json, time
import numpy as np
from sentence_transformers import SentenceTransformer
from common import BUILD, SPEC, EMBED_MODEL, STRATEGIES, load_docs, make_chunks, count_tokens, load_json

K = 5
docs = load_docs()
Q = load_json(SPEC / "questions.json")["questions"]

t0 = time.time()
model = SentenceTransformer(EMBED_MODEL, device="mps")
load_s = time.time() - t0

qemb = model.encode([q["question"] for q in Q], normalize_embeddings=True)

report = {"embed_model": EMBED_MODEL, "model_load_s": round(load_s, 2), "k": K, "strategies": {}}
for name in STRATEGIES:
    rows = make_chunks(name, docs)
    out = BUILD / "index" / name
    out.mkdir(parents=True, exist_ok=True)
    t = time.time()
    emb = model.encode([r["text"] for r in rows], normalize_embeddings=True, batch_size=16)
    embed_s = time.time() - t
    np.save(out / "emb.npy", emb)
    with open(out / "chunks.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    lens = [len(r["text"]) for r in rows]
    per_q = {}
    for qi, q in enumerate(Q):
        scores = emb @ qemb[qi]
        top = np.argsort(-scores)[:K]
        got_docs = [rows[i]["doc"] for i in top]
        ev = set(q["evidence_docs"])
        hit = ev & set(got_docs)
        returned = "\n\n".join(rows[i]["text"] for i in top)
        first = next((rank + 1 for rank, d in enumerate(got_docs) if d in ev), None)
        per_q[q["id"]] = {
            "recall": round(len(hit) / len(ev), 3),
            "all_evidence": hit == ev,
            "first_evidence_rank": first,
            "returned_tokens": count_tokens(returned),
            "top_docs": got_docs,
        }
    groups = {}
    for q in Q:
        groups.setdefault(q["group"], []).append(per_q[q["id"]])
    report["strategies"][name] = {
        "chunks": len(rows),
        "chunk_chars_mean": round(sum(lens) / len(lens), 1),
        "embed_s": round(embed_s, 2),
        "recall_mean": round(sum(v["recall"] for v in per_q.values()) / len(Q), 3),
        "hit_rate": round(sum(1 for v in per_q.values() if v["first_evidence_rank"]) / len(Q), 3),
        "all_evidence_count": sum(1 for v in per_q.values() if v["all_evidence"]),
        "returned_tokens_mean": round(sum(v["returned_tokens"] for v in per_q.values()) / len(Q), 1),
        "by_group": {g: {"recall_mean": round(sum(v["recall"] for v in vs) / len(vs), 3),
                         "all_evidence": sum(1 for v in vs if v["all_evidence"])}
                     for g, vs in groups.items()},
        "per_question": per_q,
    }

(BUILD / "offline_eval.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

lines = [f"# 오프라인 검색 평가 (LLM 없음, {EMBED_MODEL}, top-{K})", "",
         "recall = 근거 문서 중 top-5 청크가 가리키는 문서에 들어온 비율. 토큰은 o200k_base 근사치.", "",
         "| 전략 | 청크 수 | 평균 길이(자) | recall 평균 | 근거 하나라도 | 근거 전부 | 단일 recall | 멀티 recall | 전역 recall | 반환 토큰 평균 |",
         "|---|---|---|---|---|---|---|---|---|---|"]
for name, r in report["strategies"].items():
    g = r["by_group"]
    lines.append(f"| {name} | {r['chunks']} | {r['chunk_chars_mean']} | {r['recall_mean']} | {r['hit_rate']} | "
                 f"{r['all_evidence_count']}/12 | {g['single']['recall_mean']} | {g['multi']['recall_mean']} | "
                 f"{g['global']['recall_mean']} | {r['returned_tokens_mean']} |")
lines += ["", "## 문항별 recall", "", "| 문항 | " + " | ".join(report["strategies"]) + " |",
          "|---|" + "---|" * len(report["strategies"])]
for q in Q:
    lines.append(f"| {q['id']} | " + " | ".join(str(report['strategies'][n]['per_question'][q['id']]['recall'])
                                               for n in report["strategies"]) + " |")
(BUILD / "offline_eval.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines[:12]))
