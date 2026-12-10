"""4 arm × 12문항 × 3회를 Claude Code 헤드리스(claude -p)로 실행한다.

상태 인지형(z-lab 제6조): runs/<arm>/<qid>-r<n>.jsonl 에 result 이벤트가 있으면 건너뛴다.
실행 순서는 고정 시드로 섞어, 시간대나 서버 예열 같은 효과가 한 arm에 몰리지 않게 한다.

사용: run_arms.py [--only ARM:QID:REP ...] [--workers N]
"""
import json, os, random, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from common import EXP, SPEC, CORPUS, load_json

RUN_ROOT = os.environ.get("RAG_RUN_CWD", "/private/tmp/claude-501/s/145620327215/scratchpad/rag-run")
REPS, SEED, MODEL = 3, 20261210, "sonnet"
PORTS = {"V-fixed": 8761, "V-section": 8762, "GV": 8763}
ARMS = ["N", "V-fixed", "V-section", "GV"]
QS = load_json(SPEC / "questions.json")
PROMPT = QS["prompt_template"]

COMMON = ["--model", MODEL, "--setting-sources", "project,local", "--strict-mcp-config",
          "--disable-slash-commands", "--no-session-persistence", "--output-format", "stream-json", "--verbose"]


def prepare():
    wiki = os.path.join(RUN_ROOT, "wiki")
    if not os.path.isdir(wiki):
        shutil.copytree(CORPUS, wiki)
    os.makedirs(os.path.join(RUN_ROOT, "mcp"), exist_ok=True)
    with open(os.path.join(RUN_ROOT, "empty-mcp.json"), "w") as f:
        json.dump({"mcpServers": {}}, f)
    for arm, port in PORTS.items():
        with open(os.path.join(RUN_ROOT, f"{arm}.mcp.json"), "w") as f:
            json.dump({"mcpServers": {"wiki": {"type": "http", "url": f"http://127.0.0.1:{port}/mcp"}}}, f)


def argv(arm, prompt):
    if arm == "N":
        return (["claude", "-p", prompt] + COMMON +
                ["--mcp-config", os.path.join(RUN_ROOT, "empty-mcp.json"),
                 "--tools", "Grep,Glob,Read", "--allowedTools", "Grep,Glob,Read"],
                os.path.join(RUN_ROOT, "wiki"))
    return (["claude", "-p", prompt] + COMMON +
            ["--mcp-config", os.path.join(RUN_ROOT, f"{arm}.mcp.json"),
             "--tools", "", "--allowedTools", "mcp__wiki__search"],
            os.path.join(RUN_ROOT, "mcp"))


def done(path):
    if not os.path.exists(path):
        return False
    with open(path, encoding="utf-8") as f:
        return any('"type":"result"' in l.replace(" ", "") for l in f)


def run(job):
    arm, q, rep = job
    out_dir = EXP / os.environ.get("RUNS_DIR", "runs") / arm
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{q['id']}-r{rep}.jsonl"
    if done(path):
        return job, "skip"
    cmd, cwd = argv(arm, PROMPT.format(question=q["question"]))
    t = time.time()
    p = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=900)
    wall = time.time() - t
    path.write_text(p.stdout, encoding="utf-8")
    (out_dir / f"{q['id']}-r{rep}.meta.json").write_text(json.dumps(
        {"arm": arm, "qid": q["id"], "rep": rep, "wall_s": round(wall, 2), "exit": p.returncode,
         "stderr_tail": p.stderr[-500:], "started_at": t}, ensure_ascii=False), encoding="utf-8")
    return job, "ok" if done(path) else f"no-result exit={p.returncode}"


def main():
    prepare()
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 6
    qmap = {q["id"]: q for q in QS["questions"]}
    if "--only" in sys.argv:
        specs = [s for s in sys.argv[sys.argv.index("--only") + 1:] if s.count(":") == 2]
        jobs = [(a, qmap[qid], int(r)) for a, qid, r in (s.split(":") for s in specs)]
    else:
        jobs = [(a, q, r) for a in ARMS for q in QS["questions"] for r in range(1, REPS + 1)]
        random.Random(SEED).shuffle(jobs)
    t0 = time.time()
    with ThreadPoolExecutor(workers) as ex:
        for (arm, q, rep), st in ex.map(run, jobs):
            print(f"{arm:10s} {q['id']} r{rep} {st}", flush=True)
    print("wall_s", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
