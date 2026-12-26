"""문제은행 해설·정답 선지의 숫자가 해당 장 교과서+덱에 있는지 대조한다. 없는 숫자는 후보로 출력."""
import io, re, sys, pathlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_data import parse_bank
ROOT = pathlib.Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
for path in sorted((ROOT / "exams").glob("bank_*.md")):
    deck = path.stem[5:]
    src = "".join((ROOT / d / f"{deck}.md").read_text(encoding="utf-8") for d in ("textbook", "cards"))
    known = {n.replace(",", "") for n in NUM.findall(src)}
    hits = []
    for b in parse_bank(path):
        text = b["expl"] + " " + b["options"][b["answer"]]
        text = re.sub(r"\bQ\d+\b|\b[CAB]\d\d\b", " ", text)
        unknown = sorted({n.replace(",", "") for n in NUM.findall(text)} - known)
        if unknown:
            hits.append(f"Q{b['n']:02d}:{','.join(unknown)}")
    print(f"{path.stem}: {len(hits)}문항 — " + " ".join(hits))
