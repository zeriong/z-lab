"""청킹·임베딩·토큰 세기 공용 함수. 인덱스 빌드, 오프라인 평가, MCP 서버가 같은 코드를 쓴다."""
import json, pathlib, re

EXP = pathlib.Path(__file__).resolve().parent.parent
SPEC = EXP / "spec"
BUILD = EXP / "build"
CORPUS = SPEC / "corpus"
EMBED_MODEL = "BAAI/bge-m3"

FIXED_SIZE, FIXED_OVERLAP = 200, 40


def load_docs():
    docs = {}
    for p in sorted(CORPUS.glob("*.md")):
        text = p.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        docs[p.stem] = {"title": title, "text": text}
    return docs


def chunk_fixed(text):
    """글자 수 기준 고정 길이. 문장·문단 경계를 보지 않는다."""
    out, step = [], FIXED_SIZE - FIXED_OVERLAP
    for start in range(0, len(text), step):
        piece = text[start:start + FIXED_SIZE]
        if piece.strip():
            out.append(piece)
        if start + FIXED_SIZE >= len(text):
            break
    return out


def chunk_section(text):
    """빈 줄로 나눈 블록 단위. 제목만 있는 블록은 다음 블록에 붙인다."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    out, carry = [], ""
    for b in blocks:
        lines = b.splitlines()
        heading_only = all(l.startswith("#") or l.startswith("최종 수정") for l in lines)
        if heading_only:
            carry = (carry + "\n" + b).strip()
            continue
        out.append((carry + "\n" + b).strip() if carry else b)
        carry = ""
    if carry:
        out.append(carry)
    return out


STRATEGIES = {
    # 이름: (경계 함수, 문서 제목 헤더 여부)
    "fixed":         (chunk_fixed, False),
    "fixed_title":   (chunk_fixed, True),
    "section":       (chunk_section, False),
    "section_title": (chunk_section, True),
    "doc":           (lambda t: [t.strip()], False),
}


def make_chunks(strategy, docs):
    fn, header = STRATEGIES[strategy]
    rows = []
    for slug, d in docs.items():
        for i, piece in enumerate(fn(d["text"])):
            text = f"[문서: {d['title']}]\n{piece}" if header else piece
            rows.append({"id": f"{slug}#{i}", "doc": slug, "text": text})
    return rows


_enc = None


def count_tokens(s):
    """tiktoken o200k_base 근사치. Claude 토크나이저가 아니라 arm 사이에 같은 자를 대는 용도다."""
    global _enc
    if _enc is None:
        import tiktoken
        _enc = tiktoken.get_encoding("o200k_base")
    return len(_enc.encode(s))


def load_json(p):
    return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
