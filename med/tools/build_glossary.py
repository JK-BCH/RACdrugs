#!/usr/bin/env python3
"""refs/_src/gloss/*.txt(약어|영문|한국어) -> data/glossary.json. _base.txt가 우선이고 겹치면 먼저 읽은 것을 쓴다."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
seen = {}
for p in sorted((ROOT / "refs/_src/gloss").glob("*.txt"), key=lambda p: (p.stem != "_base", p.stem)):
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = [x.strip() for x in line.split("|")]
        if len(r) != 3:
            raise SystemExit(f"{p.name}: 필드 3개가 아니다: {line}")
        old = seen.setdefault(r[0], (r, p.stem))
        if re.sub(r"\W", "", old[0][1].lower()) != re.sub(r"\W", "", r[1].lower()):
            print(f"풀이가 다르다 {r[0]}: {old[1]}={old[0][1]} / {p.stem}={r[1]}")
rows = sorted((v[0] for v in seen.values()), key=lambda r: r[0].lower())
(ROOT / "data/glossary.json").write_text(
    "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", encoding="utf-8")
print("glossary", len(rows))
