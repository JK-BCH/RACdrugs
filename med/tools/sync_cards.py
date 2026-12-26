#!/usr/bin/env python3
"""anki/<장>.txt를 원본으로 삼아 cards/<장>.md의 '## 플래시카드' 절을 다시 쓴다.

    D:/RAC/.venv/Scripts/python.exe tools/sync_cards.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPE = {"Recall": "R", "Application": "A", "Analysis": "An"}

for txt in sorted((ROOT / "anki").glob("*.txt")):
    md = ROOT / "cards" / f"{txt.stem}.md"
    out = []
    for n, line in enumerate((x for x in txt.read_text(encoding="utf-8").splitlines() if x.strip()), 1):
        front, back, tags = (f.strip() for f in line.split(";"))
        kind = next(TYPE[t] for t in tags.split() if t in TYPE)
        out.append(f"**{n}. [{kind}]**\n\n*Front:* {front}\n\n*Back:* {back}\n")
    body = md.read_text(encoding="utf-8")
    section = f"## 플래시카드 {len(out)}장\n\n" + "\n".join(out) + "\n"
    new, k = re.subn(r"^## 플래시카드.*?(?=^## )", lambda _: section, body, flags=re.M | re.S)
    if k != 1:
        raise SystemExit(f"{md.name}: '## 플래시카드' 절이 {k}개")
    md.write_text(new, encoding="utf-8")
    print(md.name, len(out))
