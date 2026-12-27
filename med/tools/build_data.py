#!/usr/bin/env python3
"""syllabus.md + anki/*.txt + cards/*.md + textbook/*.md + exams/bank_*.md -> data/decks.json

대시보드(index.html)가 읽는 단일 데이터 파일을 만든다. 내용을 고치면 다시 돌린다.
영어 병기본(data/text, data/cards, data/anki)도 여기서 만든다. 원본 폴더에는 한국어만 둔다.

    D:/RAC/.venv/Scripts/python.exe tools/build_data.py
"""
import datetime
import json
import pathlib
import re
import sys

from bilingual import Glosser

ROOT = pathlib.Path(__file__).resolve().parent.parent
ANKI = ROOT / "anki"
CARDS = ROOT / "cards"
TEXTBOOK = ROOT / "textbook"
EXAMS = ROOT / "exams"
SYLLABUS = ROOT / "syllabus.md"
OUT = ROOT / "data" / "decks.json"

SYL_RE = re.compile(r"^\| ([CAB]\d\d) \| L([1-4]) \| (.+?) \|$")
BANK_Q_RE = re.compile(r"^### Q(\d+) \[(R|A|An)\]\s*[—-]?\s*(.*)$")
BANK_OPT_RE = re.compile(r"^([ABCD])\. (.*)$")
BANK_ANS_RE = re.compile(r"^\*\*정답:\*\*\s*([ABCD])\s*$")

TYPE = {"Recall": "R", "Application": "A", "Analysis": "An"}
COURSE = {"C": "공통", "A": "신생아의학", "B": "폐·심장·혈관 생물학"}
LEVEL = {1: "기초", 2: "의대 기본", 3: "질환·기전", 4: "전공의 수준"}


def load_syllabus():
    """장 목록(순서대로)과 단계 정의. 단계 키: L1, A-L2 … B-L4."""
    chapters, stages = [], {}
    for line in SYLLABUS.read_text(encoding="utf-8").splitlines():
        m = SYL_RE.match(line)
        if not m:
            continue
        cid, level, title = m.group(1), int(m.group(2)), m.group(3)
        course = cid[0]
        key = "L1" if course == "C" else f"{course}-L{level}"
        stages.setdefault(key, {"name": f"{COURSE[course]} {LEVEL[level]}",
                                "course": course, "level": level, "total": 0})
        stages[key]["total"] += 1
        chapters.append({"id": cid, "title": title, "stage": key})
    return chapters, stages


def split_sections(md):
    """'## ' 헤더 기준으로 본문을 자른다. (헤더 텍스트 -> 본문)"""
    sections = {}
    for part in re.split(r"^## +", md, flags=re.M)[1:]:
        title, _, body = part.partition("\n")
        sections[title.strip()] = body.strip()
    return sections


def pick(sections, prefix):
    for key, body in sections.items():
        if key.startswith(prefix):
            return body
    return ""


def parse_deck(ch):
    md_path = CARDS / f"{ch['id']}.md"
    if not md_path.exists():
        sys.exit(f"missing cards/{ch['id']}.md")
    sections = split_sections(md_path.read_text(encoding="utf-8"))
    return {
        "id": ch["id"],
        "title": ch["title"],
        "stage": ch["stage"],
        "memo": pick(sections, "검증 메모"),
        "summary": pick(sections, "핵심 요약"),
        "sources": pick(sections, "출처"),
        "md": f"cards/{ch['id']}.md",
        "textbook": ch["id"] if (TEXTBOOK / f"{ch['id']}.md").exists() else None,
    }


def parse_cards(ch):
    cards = []
    txt = (ANKI / f"{ch['id']}.txt").read_text(encoding="utf-8")
    for n, line in enumerate(txt.splitlines(), start=1):
        if not line.strip():
            continue
        fields = line.split(";")
        if len(fields) != 3:
            sys.exit(f"{ch['id']}.txt line {n}: expected 3 fields, got {len(fields)}")
        front, back, tags = (f.strip() for f in fields)
        ctype = next((TYPE[t] for t in tags.split() if t in TYPE), None)
        if not ctype:
            sys.exit(f"{ch['id']}.txt line {n}: bad tags '{tags}'")
        cards.append({"id": f"{ch['id']}-{n:02d}", "deck": ch["id"], "n": n, "front": front,
                      "back": back, "domain": ch["stage"], "type": ctype})
    return cards


def parse_bank(path, stage=""):
    """exams/bank_<장>.md -> 문항 목록.

    문항 블록: '### Qnn [R|A|An] — 제목' / 지문 / 'A. ..'~'D. ..' / '**정답:** X' /
    '**해설**' + 불릿, 구분선 '---'. 해설은 글머리('- B:')에서만 선지 글자를 쓴다.
    """
    deck_id = path.stem[len("bank_"):]
    lines = path.read_text(encoding="utf-8").splitlines()
    items = []
    i = 0
    while i < len(lines):
        m = BANK_Q_RE.match(lines[i])
        if not m:
            i += 1
            continue
        n, ctype, title = int(m.group(1)), m.group(2), m.group(3).strip()
        i += 1
        stem, options, answer, expl = [], [], None, []
        state = "stem"
        while i < len(lines) and lines[i].strip() != "---":
            line = lines[i]
            om = BANK_OPT_RE.match(line)
            am = BANK_ANS_RE.match(line)
            if state == "expl":
                if line.strip() and line.strip() != "**해설**":
                    expl.append(line.rstrip())
            elif om:
                state = "opts"
                if len(options) > 3 or om.group(1) != "ABCD"[len(options)]:
                    sys.exit(f"{path.name} Q{n}: option order broken at '{line[:30]}'")
                options.append(om.group(2).strip())
            elif am:
                answer = "ABCD".index(am.group(1))
                state = "expl"
            elif line.strip():
                if state == "stem":
                    stem.append(line.strip())
                else:
                    options[-1] += " " + line.strip()
            i += 1
        if len(options) != 4 or answer is None or not stem:
            sys.exit(f"{path.name} Q{n}: expected 4 options + 정답 (got {len(options)}, {answer})")
        # 변형 문항은 제목 끝에 "~Q05"(원문항 번호) → 한 시험에 같은 사실이 겹치지 않게 grp로 묶는다
        gm = re.search(r"\s*~Q(\d+)\s*$", title)
        grp = int(gm.group(1)) if gm else n
        if gm:
            title = title[:gm.start()].rstrip()
        items.append({"id": f"{deck_id}-Q{n:02d}", "grp": f"{deck_id}-Q{grp:02d}", "deck": deck_id,
                      "n": n, "type": ctype, "domain": stage, "title": title, "stem": " ".join(stem),
                      "options": options, "answer": answer, "expl": "\n".join(expl)})
    return items


def write(folder, name, text):
    path = OUT.parent / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path.relative_to(ROOT).as_posix()


def gloss_deck(g, deck, cards):
    """덱 요약, 카드, Anki 파일, 덱 문서에 영어를 붙인다."""
    cid = deck["id"]
    for c in cards:
        seen = set()
        for side in ("front", "back"):
            new = g.text(c[side], cid, seen)
            if new.count(";") != c[side].count(";"):
                sys.exit(f"{c['id']}: 병기에 ';'가 들어갔다")
            c[side] = new
    deck["title"] = g.title(deck["title"], cid)
    deck["summary"] = g.markdown(deck["summary"], cid)
    tags = [x.split(";")[2] for x in (ANKI / f"{cid}.txt").read_text(encoding="utf-8").splitlines() if x.strip()]
    write("anki", f"{cid}.txt", "".join(f"{c['front']};{c['back']};{t}\n" for c, t in zip(cards, tags)))
    deck["md"] = write("cards", f"{cid}.md", g.markdown((CARDS / f"{cid}.md").read_text(encoding="utf-8"), cid))


def gloss_question(g, q):
    q["title"] = g.title(q["title"], q["deck"])
    q["stem"] = g.text(q["stem"], q["deck"])
    q["options"] = [g.text(o, q["deck"]) for o in q["options"]]
    q["expl"] = g.text(q["expl"], q["deck"])


def main():
    chapters, stages = load_syllabus()
    g = Glosser()
    by_id = {c["id"]: c for c in chapters}
    for folder, pattern in ((ANKI, "*.txt"), (EXAMS, "bank_*.md"), (TEXTBOOK, "*.md")):
        for p in folder.glob(pattern):
            if p.stem.replace("bank_", "") not in by_id:
                sys.exit(f"{p.name}: syllabus.md에 없는 장")

    decks, cards, bank, textbooks = [], [], [], []
    for ch in chapters:
        cid = ch["id"]
        ready = (EXAMS / f"bank_{cid}.md").exists()  # 문항까지 끝난 장만 싣는다(초안 제외)
        has_deck = ready and (ANKI / f"{cid}.txt").exists()
        has_text = ready and (TEXTBOOK / f"{cid}.md").exists()
        if has_deck:
            deck = parse_deck(ch)
            deck_cards = parse_cards(ch)
            gloss_deck(g, deck, deck_cards)
            deck["n"] = len(deck_cards)
            decks.append(deck)
            cards.extend(deck_cards)
        if has_text:
            text = (TEXTBOOK / f"{cid}.md").read_text(encoding="utf-8")
            text_path = write("text", f"{cid}.md", g.markdown(text, cid))
        textbooks.append({"id": cid, "title": g.title(ch["title"], cid), "stage": ch["stage"],
                          "path": text_path if has_text else None,
                          "decks": [cid] if has_deck else []})
        bank_path = EXAMS / f"bank_{cid}.md"
        if bank_path.exists():
            questions = parse_bank(bank_path, ch["stage"])
            for q in questions:
                gloss_question(g, q)
            bank.extend(questions)
    ids = [b["id"] for b in bank]
    if len(ids) != len(set(ids)):
        sys.exit("duplicate bank id")

    data = {"generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "domains": stages,
            "textbooks": textbooks, "decks": decks, "cards": cards, "bank": bank}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    print(f"chapters={len(chapters)} decks={len(decks)} cards={len(cards)} bank={len(bank)} "
          f"-> {OUT.name} ({OUT.stat().st_size // 1024} KB)")
    print("stages:", {k: v["total"] for k, v in stages.items()})
    print("missing summary/memo/sources:",
          [d["id"] for d in decks if not (d["summary"] and d["memo"] and d["sources"])])


if __name__ == "__main__":
    main()
