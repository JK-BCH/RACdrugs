"""삽화를 본문에 넣는다. 이미 들어 있으면 건너뛴다.
swap(장, 옛 그림, 새 그림, 설명): 옛 그림 줄을 바꾼다.
add(장, 제목 앞부분, 새 그림, 설명): 그 제목 아래 첫 문단 뒤에 넣는다."""
import pathlib, re
T = pathlib.Path(__file__).resolve().parent.parent / "textbook"


def _w(p, s):
    n = len(s)
    print(p.stem, n, "!! 14,000자 초과" if n > 14000 else "")
    p.write_text(s, encoding="utf8", newline="\n")


def swap(ch, old, new, alt):
    p = T / f"{ch}.md"
    s = p.read_text(encoding="utf8")
    if f"/{new}.svg" in s:
        return
    s, k = re.subn(r"!\[[^\]]*\]\(assets/fig/%s\.svg\)" % old, f"![{alt}](assets/fig/{new}.svg)", s)
    assert k == 1, (ch, old, k)
    _w(p, s)


def add(ch, head, new, alt):
    p = T / f"{ch}.md"
    s = p.read_text(encoding="utf8")
    if f"/{new}.svg" in s:
        return
    b = s.split("\n\n")
    i = [k for k, x in enumerate(b) if re.match(r"#+ " + re.escape(head), x)]
    assert len(i) == 1, (ch, head, i)
    i = i[0]
    plain = b[i + 1][:1] not in "#|-<!>" and not b[i + 1].rstrip().endswith((":", "다음과 같다.")) and "\n" not in b[i]
    j = i + 2 if plain else i + 1
    b.insert(j, f"![{alt}](assets/fig/{new}.svg)")
    print("   앞:", b[j - 1][-60:].replace("\n", " / "), "|| 뒤:", b[j + 1][:50].replace("\n", " / "))
    _w(p, "\n\n".join(b))
