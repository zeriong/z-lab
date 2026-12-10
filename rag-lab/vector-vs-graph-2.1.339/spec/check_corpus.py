"""세계 모델의 모든 관계가 코퍼스 어딘가에 표현됐는지 확인한다.

관계 (주어, 관계, 목적어) 마다 "그 관계를 말해야 하는 문서" 를 정하고, 그 문서에 목적어 표기가 있는지 본다.
문자열 존재만 보는 하한 검사다. 문장이 그 관계를 말하는지까지는 사람이 corpus 작성 때 확인했다.
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).parent
W = json.loads((HERE / "world.json").read_text(encoding="utf-8"))
C = {p.stem: p.read_text(encoding="utf-8") for p in (HERE / "corpus").glob("*.md")}
TEAM_DOC = {"결제플랫폼팀": "team-payments", "주문경험팀": "team-order", "검색추천팀": "team-search",
            "인프라운영팀": "team-infra", "데이터플랫폼팀": "team-data", "회원인증팀": "team-identity"}

checks = []
for t, v in W["teams"].items():
    for p in v["members"]:
        checks.append(("memberOf", p, t, TEAM_DOC[t], p))
    checks.append(("leads", v["lead"], t, TEAM_DOC[t], "리드는 " + v["lead"]))
for s, v in W["services"].items():
    doc = "svc-" + s
    checks.append(("ownedBy", s, v["owner"], doc, v["owner"]))
    for d in v["dependsOn"]:
        checks.append(("dependsOn", s, d, doc, d))
    for st in v["stores"]:
        checks.append(("usesStore", s, st, doc, st))
for d, v in W["datastores"].items():
    checks.append(("operatedBy", d, v["operator"], "ds-" + d, v["operator"]))
for i, v in W["incidents"].items():
    doc = i.lower()
    for s in v["affected"]:
        checks.append(("affected", i, s, doc, s))
    checks.append(("rootCause", i, v["rootCause"], doc, v["rootCause"]))
    checks.append(("resolvedBy", i, v["resolvedBy"], doc, "해결 담당: " + v["resolvedBy"]))
    checks.append(("severity", i, v["severity"], doc, v["severity"]))
for a, v in W["decisions"].items():
    doc = a.lower()
    checks.append(("decidedBy", a, v["decidedBy"], doc, "결정자: " + v["decidedBy"]))
    for t in v["appliesTo"]:
        checks.append(("appliesTo", a, t, doc, t))
    if v["supersedes"]:
        checks.append(("supersedes", a, v["supersedes"], doc, "대체: " + v["supersedes"]))
    if v["motivatedBy"]:
        checks.append(("motivatedBy", a, v["motivatedBy"], doc, v["motivatedBy"]))

missing = [c for c in checks if c[3] not in C or c[4] not in C[c[3]]]
print(f"관계 {len(checks)}건 검사, 누락 {len(missing)}건, 문서 {len(C)}개")
for m in missing:
    print("  누락:", m)
sys.exit(1 if missing else 0)
