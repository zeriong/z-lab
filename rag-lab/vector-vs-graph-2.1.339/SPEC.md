# SPEC — 벡터 RAG vs 그래프+벡터 RAG vs Claude Code 기본 검색, 그리고 청킹 전략

이 문서는 본 실행(144회) 직전에 고정했다. 실행 시작 후에는 고치지 않는다(z-lab 제3조). 고정 대상 파일의 sha256은 `SPEC.sha256`에 있다.

- 고정 시각: 2026-12-10 21:27:51 +0900
- 하네스: Claude Code 2.1.339, 헤드리스 `claude -p`, 모델 별칭 `sonnet` → `claude-sonnet-5-5` (카나리 init 이벤트로 확인)
- 장비: Apple M5 Pro, 48GB, macOS (Darwin 27.0.0)

## 무엇을 비교하는가

가상 회사 "모아마켓"의 사내 위키 46문서(`spec/corpus/`)에 대해, 같은 질문 12개를 네 가지 검색 방식을 붙인 Claude Code에 던지고 정답률·토큰·시간·도구 호출을 잰다.

| arm | 검색 수단 | 청크 |
|---|---|---|
| N | Claude Code 기본 도구 `Glob, Grep, Read` (위키 폴더가 cwd) | 없음, 파일을 직접 읽음 |
| V-fixed | localhost MCP `search` 하나: 벡터 top-5 | 고정 200자, 겹침 40자, 헤더 없음 |
| V-section | localhost MCP `search` 하나: 벡터 top-5 | 빈 줄 단위 문단 + `[문서: 제목]` 헤더 |
| GV | localhost MCP `search` 하나: 벡터 top-5 + 지식 그래프 2단계 관계 최대 40줄 | V-section과 같음 |

- 임베딩: `BAAI/bge-m3`, 정규화 후 코사인 유사도, 전수 탐색(ANN 아님). 서버는 `tools/server.py`.
- 그래프: `spec/ontology.json`을 준 Sonnet 5.5가 문서마다 트리플을 추출(`tools/extract_graph.py`), 이름 정규화 후 병합한 `build/graph.json`. 추출 오류는 고치지 않았다.
- GV의 그래프 확장: 질의 문자열과 상위 3청크에 나타난 노드 이름·별칭을 시드로, 무방향 BFS 2단계. 질의 시드 쪽 관계를 먼저, 가까운 관계를 먼저 정렬해 최대 40줄. 시드 노드의 속성(severity, date, status)도 붙인다.
- 도구 이름·설명은 MCP arm 셋이 같다. 다른 것은 돌려주는 내용뿐이다. 반환 개수 k=5는 고정이고 도구 인자로 바꿀 수 없다. 여러 번 호출하는 것은 막지 않는다.

## 공통 실행 조건

- 프롬프트: `spec/questions.json`의 `prompt_template`. 모든 arm에 같다.
- 플래그: `--model sonnet --setting-sources project,local --strict-mcp-config --disable-slash-commands --no-session-persistence --output-format stream-json --verbose`, stdin `/dev/null`
  - N: `--mcp-config empty --tools "Grep,Glob,Read" --allowedTools "Grep,Glob,Read"`, cwd = 위키 사본 폴더
  - MCP arm: `--mcp-config <arm> --tools "" --allowedTools mcp__wiki__search`, cwd = 빈 폴더
  - user 설정 소스를 빼서 사용자 플러그인·훅·전역 CLAUDE.md를 제외했다(실측: 영어 질문 응답이 "파랑"→"Blue"). 조직 관리형 플러그인 8개는 모든 arm에 똑같이 남는다.
  - 작업 폴더는 저장소 밖(`/private/tmp/.../rag-run`)이라 z-lab CLAUDE.md가 올라가지 않는다.
- 반복: arm × 문항마다 3회, 총 144회. 순서는 시드 20261210으로 섞고 6개 병렬.

## 질문과 정답

`spec/questions.json`. 정답은 `spec/world.json`에서 계산했고(`make_questions.py`가 손 계산과 assert로 대조), 코퍼스가 세계 모델의 관계 129건을 모두 담고 있음을 `check_corpus.py`로 확인했다.

| 그룹 | 문항 | 성격 |
|---|---|---|
| single | S1~S4 | 문서 하나에 답이 있다. S4는 낡은 문서(800ms)와 최신 ADR(300ms)이 함께 있다 |
| multi | M1~M4 | 문서 2~3개를 이어야 답이 나온다. M3은 대체된 ADR-003이 함정이다 |
| global | G1~G4 | 전이 의존, 역방향 영향 범위, 조건 집계. 정답이 4~7개인 목록이다 |

## 지표

- 정답: 최종 응답의 마지막 `ANSWER:` 줄에서 문항의 답 유형(사람·팀·서비스·데이터스토어·장애·등급·숫자) 개체를 별칭 표로 인식해 정답 집합과 비교한다. 집합이 같으면 정답. 목록 문항은 정밀도·재현율·F1도 낸다. 모델 자가 채점은 쓰지 않는다.
- 토큰: result 이벤트의 `usage` (input, cache_creation, cache_read, output). "처리한 입력 토큰" = 세 입력의 합.
- 시간: 프로세스 벽시계(`wall_s`), result의 `duration_ms`.
- 도구: 호출 횟수, 도구 결과로 들어온 글자 수와 o200k 근사 토큰.
- 인덱스 구축 비용: 임베딩 시간(`build/offline_eval.json`), 그래프 추출 토큰·시간(`build/extraction_eval.json`).
- 청킹 오프라인 평가: LLM 없이 질문 원문으로 top-5를 뽑아 근거 문서 recall (`build/offline_eval.md`). 5개 전략: fixed, fixed_title, section, section_title, doc.

## 측정하지 않는 것

- 다른 임베딩 모델, 다른 k, 리랭커, 하이브리드(BM25+벡터) 검색
- 대규모 코퍼스. 46문서·24KB는 grep이 파일 전체를 읽어도 싼 규모다. 규모가 커질 때의 결과는 이 실험으로 말할 수 없다
- 그래프 DB(Neo4j 등)와 Cypher 질의. 그래프는 메모리 안 BFS다
- 다른 모델(Opus, Haiku), 다른 effort
- 실제 사내 문서. 코퍼스는 사람이 쓴 가상 문서이고, 문서 구조(서비스마다 한 문서, 장애 회고 상단 메타데이터)가 실제보다 정돈돼 있다
- 비용(달러). result의 `total_cost_usd`는 기록만 한다
