#!/usr/bin/env python3
"""한 장을 만들고 점검한다. 다른 장의 파일은 건드리지 않는다.

    chapter.py X    refs/_src/X/bank_src.py(문항 원본)와 tools/fig_X.py(그림)를 돌리고 형식·품질을 점검한다.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from build_data import load_syllabus, parse_bank, parse_cards  # noqa: E402

X = sys.argv[1]
bad = []


def make_bank(ch):
    ns = {}
    exec((ROOT / f"refs/_src/{X}/bank_src.py").read_text(encoding="utf-8"), ns)
    Q = ns["Q"]
    out = [f"# 문제은행 — {X} {ch['title']} ({len(Q)}문항)", "",
           f"근거는 `textbook/{X}.md`와 `cards/{X}.md`. 선지 글자는 해설 글머리에서만 가리킨다.", ""]
    for n, (k, title, stem, *opts) in enumerate(Q, 1):
        if len(opts) != 4 or k not in ("R", "A", "An"):
            sys.exit(f"Q{n}: 선지 {len(opts)}개, 유형 {k}")
        if len({o[0] for o in opts}) != 4:
            bad.append(f"Q{n}: 같은 선지가 있다")
        out += [f"### Q{n:02d} [{k}] — {title}", stem] + [f"{'ABCD'[i]}. {o[0]}" for i, o in enumerate(opts)]
        out += ["**정답:** A", "**해설**"] + [f"- {'ABCD'[i]}: {o[1]}" for i, o in enumerate(opts)] + ["---"]
    path = ROOT / f"exams/bank_{X}.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools/bank_shuffle.py"), str(path)], check=True)
    return parse_bank(path)


def sync_cards(ch):
    cards = parse_cards(ch)
    out = "".join(f"**{c['n']}. [{c['type']}]**\n\n*Front:* {c['front']}\n\n*Back:* {c['back']}\n\n" for c in cards)
    md = ROOT / f"cards/{X}.md"
    new, k = re.subn(r"^## 플래시카드.*?(?=^## )", lambda _: f"## 플래시카드 {len(cards)}장\n\n{out}",
                     md.read_text(encoding="utf-8"), flags=re.M | re.S)
    if k != 1:
        sys.exit("cards md에 '## 플래시카드' 절이 하나 있어야 하고 그 뒤에 '## 출처'가 와야 한다")
    md.write_text(new, encoding="utf-8")
    return cards


ch = next(c for c in load_syllabus()[0] if c["id"] == X)
fig = ROOT / f"tools/fig_{X}.py"
if fig.exists():
    subprocess.run([sys.executable, str(fig)], check=True)
bank, cards = make_bank(ch), sync_cards(ch)
text = (ROOT / f"textbook/{X}.md").read_text(encoding="utf-8")
card_md = (ROOT / f"cards/{X}.md").read_text(encoding="utf-8")

for h in ("학습 목표", "복습", "숫자", "혼동", "네 연구와의 연결", "카드", "출처"):
    if not re.search(rf"^## .*{h}", text, re.M):
        bad.append(f"교과서에 '{h}' 절이 없다")
if not text.startswith(f"# {X} "):
    bad.append("교과서 첫 줄이 '# X 제목'이 아니다")
if re.search(r"^> ", text[:1500], re.M):
    bad.append("머리말에 '>' 인용을 쓰지 않는다")
n = len(text)
if not 9500 <= n <= 14000:
    bad.append(f"교과서 분량 {n}자(목표 10,000–13,000)")
for f in re.findall(r"\((assets/fig/[^)]+)\)", text):
    if not (ROOT / f).exists():
        bad.append(f"그림 없음 {f}")
if "assets/fig/" not in text:
    bad.append("그림이 없다")
if len(cards) != 20 or len(bank) != 30:
    bad.append(f"카드 {len(cards)}/20, 문항 {len(bank)}/30")
L = [(b, [len(o) for o in b["options"]]) for b in bank]
long_ = [b["n"] for b, w in L if w[b["answer"]] == max(w) and w.count(max(w)) == 1]
short = [b["n"] for b, w in L if w[b["answer"]] == min(w) and w.count(min(w)) == 1]
ratio = sum(w[b["answer"]] / ((sum(w) - w[b["answer"]]) / 3) for b, w in L) / len(L)
if len(long_) > 9:
    bad.append(f"정답이 최장인 문항이 9개를 넘는다: {long_}")
if len(short) > 10:
    bad.append(f"정답이 최단인 문항이 10개를 넘는다: {short}")
if not 0.9 <= ratio <= 1.1:
    bad.append(f"정답/오답 길이비 {ratio:.2f} (0.90–1.10)")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
known = {x.replace(",", "") for x in NUM.findall(text)}
for label, items in (("문항", [(b["n"], b["expl"] + " " + b["options"][b["answer"]]) for b in bank]),
                     ("카드", [(c["n"], c["front"] + " " + c["back"]) for c in cards])):
    for k, t in items:
        t = re.sub(r"\bQ\d+\b|\b[CAB]\d\d\b", " ", t)
        miss = sorted({x.replace(",", "") for x in NUM.findall(t)} - known)
        if miss:
            print(f"  확인: {label} {k}의 숫자 {','.join(miss)}가 교과서에 없다")
if not (ROOT / f"refs/_src/gloss/{X}.txt").exists():
    bad.append(f"refs/_src/gloss/{X}.txt 없음")
if not re.search(r"^## 검증 메모", card_md, re.M):
    bad.append("cards에 검증 메모가 없다")
dois = set(re.findall(r"10[.][0-9]{4,}/[^ )|,]+", text))
print(f"{X}: 교과서 {n}자, 최장 {len(long_)}/30, 최단 {len(short)}/30, 길이비 {ratio:.2f}, DOI {len(dois)}개")
print("문제:\n- " + "\n- ".join(bad) if bad else "통과")
