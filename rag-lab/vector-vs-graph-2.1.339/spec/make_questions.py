"""world.json 에서 정답을 계산해 questions.json 을 만든다.

정답은 손으로 적지 않고 세계 모델에서 계산한다. 그리고 설계 단계에서 손으로 센 값과 assert 로 대조한다.
두 값이 다르면 코퍼스나 질문 설계가 틀린 것이므로 실행을 멈춘다.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
W = json.loads((HERE / "world.json").read_text(encoding="utf-8"))
T, S, DS, INC, ADR = W["teams"], W["services"], W["datastores"], W["incidents"], W["decisions"]


def lead(team):
    return T[team]["lead"]


def deps_closure(svc):
    seen, stack = set(), list(S[svc]["dependsOn"])
    while stack:
        s = stack.pop()
        if s not in seen:
            seen.add(s)
            stack.extend(S[s]["dependsOn"])
    return seen


def dependents_closure(target):
    seen, frontier = set(), {target}
    while frontier:
        nxt = {s for s, v in S.items() if set(v["dependsOn"]) & frontier} - seen
        seen |= nxt
        frontier = nxt
    return seen


def current_decision_for(svc):
    cands = {k for k, v in ADR.items() if svc in v["appliesTo"]}
    superseded = {v["supersedes"] for v in ADR.values() if v["supersedes"]}
    alive = cands - superseded
    assert len(alive) == 1, alive
    return alive.pop()


inc_by_title = {v["title"]: k for k, v in INC.items()}

answers = {
    "S1": {lead("검색추천팀")},
    "S2": set(S["cart"]["stores"]),
    "S3": {INC["INC-2026-0520"]["severity"]},
    "S4": {str(ADR["ADR-006"]["detail"]["fraudCheckTimeoutMs"]["after"])},
    "M1": {DS[INC[inc_by_title["결제 승인 지연"]]["rootCause"]]["operator"]},
    "M2": {lead(DS[INC[inc_by_title["로그인 실패 급증"]]["rootCause"]]["operator"])},
    "M3": {ADR[current_decision_for("search-index")]["decidedBy"]},
    "M4": {st for d in S["recommend"]["dependsOn"] if S[d]["owner"] == "데이터플랫폼팀" for st in S[d]["stores"]},
    "G1": deps_closure("pay-gateway"),
    "G2": {k for k, v in INC.items() if v["rootCause"] in DS and DS[v["rootCause"]]["operator"] == "인프라운영팀"},
    "G3": dependents_closure("event-bus"),
    "G4": {S[s]["owner"] for v in INC.values() if v["severity"] == "SEV1" for s in v["affected"]},
}

# 설계 단계에서 손으로 센 값 (HANDOFF.md)
hand = {
    "S1": {"윤가람"}, "S2": {"session-cache"}, "S3": {"SEV3"}, "S4": {"300"},
    "M1": {"인프라운영팀"}, "M2": {"김도윤"}, "M3": {"윤가람"}, "M4": {"warehouse"},
    "G1": {"fraud-check", "ledger", "feature-store", "event-bus"},
    "G2": {"INC-2026-0312", "INC-2026-0405", "INC-2026-0611", "INC-2026-0815"},
    "G3": {"notify", "inventory", "ledger", "search-index", "order-api", "cart", "pay-gateway"},
    "G4": {"회원인증팀", "주문경험팀", "인프라운영팀", "검색추천팀"},
}
for q in hand:
    assert answers[q] == hand[q], (q, answers[q], hand[q])

Q = [
    ("S1", "single", "person",    "검색추천팀의 팀 리드는 누구인가요?",
     ["team-search"]),
    ("S2", "single", "datastore", "장바구니 서비스는 어떤 데이터스토어에 데이터를 저장하나요?",
     ["svc-cart"]),
    ("S3", "single", "severity",  "2026년 5월 20일 검색 결과 누락 장애의 심각도 등급은 무엇인가요?",
     ["inc-2026-0520"]),
    ("S4", "single", "number",    "결제 게이트웨이가 이상거래 탐지를 호출할 때 현재 적용되는 타임아웃은 몇 ms인가요?",
     ["adr-006"]),
    ("M1", "multi",  "team",      "2026년 3월 결제 승인 지연 장애의 근본 원인이 된 데이터스토어는 어느 팀이 운영하나요?",
     ["inc-2026-0312", "ds-pay-db"]),
    ("M2", "multi",  "person",    "4월 로그인 실패 급증 장애의 근본 원인 데이터스토어를 운영하는 팀의 리드는 누구인가요?",
     ["inc-2026-0405", "ds-session-cache", "team-infra"]),
    ("M3", "multi",  "person",    "검색 색인 방식에 대해 현재 유효한 결정을 내린 사람은 누구인가요?",
     ["adr-004"]),
    ("M4", "multi",  "datastore", "추천 서비스가 의존하는 서비스 중 데이터플랫폼팀이 소유한 서비스는 어떤 데이터스토어를 쓰나요?",
     ["svc-recommend", "svc-feature-store"]),
    ("G1", "global", "service",   "결제 게이트웨이가 직접 또는 간접으로 의존하는 서비스를 모두 나열해 주세요.",
     ["svc-pay-gateway", "svc-fraud-check", "svc-ledger", "svc-feature-store", "svc-event-bus"]),
    ("G2", "global", "incident",  "인프라운영팀이 운영하는 데이터스토어가 근본 원인이었던 장애를 모두 나열해 주세요.",
     ["inc-2026-0312", "inc-2026-0405", "inc-2026-0611", "inc-2026-0815", "inc-2026-0903",
      "ds-pay-db", "ds-session-cache", "ds-order-db", "ds-kafka-main", "ds-member-db"]),
    ("G3", "global", "service",   "이벤트 버스(event-bus)에 장애가 나면 직접 또는 간접으로 영향을 받는 서비스를 모두 나열해 주세요.",
     ["svc-notify", "svc-inventory", "svc-ledger", "svc-search-index", "svc-order-api", "svc-cart", "svc-pay-gateway"]),
    ("G4", "global", "team",      "심각도 SEV1 장애에서 영향을 받은 서비스를 소유한 팀을 모두 나열해 주세요.",
     ["inc-2026-0405", "inc-2026-1010", "svc-member-auth", "svc-cart", "svc-order-api", "svc-api-edge", "svc-search-api"]),
]

# 채점용 별칭: 답변의 ANSWER 줄에서 이 표기를 찾아 개체를 인식한다
alias = {"team": {}, "person": {}, "service": {}, "datastore": {}, "incident": {}}
for t in T:
    base = t[:-1]  # "인프라운영팀" -> "인프라운영"
    alias["team"][t] = [t, base + " 팀", base]
    for p in T[t]["members"]:
        alias["person"][p] = [p]
for s, v in S.items():
    alias["service"][s] = [s, v["ko"]]
for d in DS:
    alias["datastore"][d] = [d]
for i in INC:
    alias["incident"][i] = [i, i.replace("INC-", "")]

out = {
    "prompt_template": (
        "모아마켓 사내 위키에서 근거를 찾아 아래 질문에 답하세요. 위키에서 확인한 내용만 답하고, 추측하지 마세요.\n\n"
        "질문: {question}\n\n"
        "답변의 마지막 줄은 반드시 `ANSWER: `로 시작하고, 답이 여러 개면 쉼표로 구분해 적으세요. "
        "서비스와 데이터스토어는 위키에 적힌 영문 ID로, 사람과 팀은 이름으로, 장애는 INC 번호로 적으세요."
    ),
    "questions": [
        {"id": q, "group": g, "answer_type": at, "question": text,
         "answer": sorted(answers[q]), "evidence_docs": ev}
        for q, g, at, text, ev in Q
    ],
    "alias": alias,
}
(HERE / "questions.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("questions.json:", len(out["questions"]), "문항, 손 계산과 일치")
