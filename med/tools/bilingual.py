#!/usr/bin/env python3
"""한국어 용어 앞에 영어를 붙인다: 폐포대식세포가 -> alveolar macrophage(폐포대식세포)가

사전은 tools/terms_ko_en.txt. 원본(textbook, cards, anki, exams)은 고치지 않고,
build_data.py가 이 모듈로 병기본(data/text, data/cards, data/anki, decks.json)을 만든다.
절마다, 카드마다, 문항마다 처음 나올 때 한 번 붙이고 그 뒤로는 한국어만 둔다.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TERMS = ROOT / "tools" / "terms_ko_en.txt"
PARTICLE = re.compile(
    r"(?:에서의|에서는|에서도|에서만|에서|에게서|에게는|에게|에는|에도|에만|에|으로의|으로는|으로도|으로만|으로|로는|로도|로만|로|"
    r"까지는|까지|부터는|부터|보다는|보다|마다|처럼|만큼|조차|만이|만은|만을|만으로|만|이라는|라는|이라고|라고|이라도|이라면|이라|라|"
    r"이면서|이면|이며|이고|이거나|이나|이었다|였다|이다|이든|이란|이자|이지만|이어도|이어서|이|다|나|란|과의|과는|과도|과|와의|와는|와도|와|"
    r"의|은|는|가|을|를|도|인지|인데|일|인|들은|들이|들을|들의|들에서|들에게|들에|들)?(?![가-힣])")
# 너무 자주 나오는 쉬운 말: 교과서는 장마다 한 번, 카드와 문항은 다른 말과 붙을 때만
BASIC = set("""환자 세포 산소 출생 분만 체중 혈압 심장 폐 뇌 혈액 혈관 압력 공기 가스 검사 사망 치료 증상 진단 예방 성장 발달 감염
약물 동물 임상 근거 평균 급성 만성 중증 임신 신생아 미숙아 성인 소아 태아 산모 수술 조직 농도 용량 피부 근육 호흡 저항 단백 단백질 효소
마우스 출혈 손상 염증 수축 이완 퇴원 입원 회복 수면 지방 소변 칼슘 생존 추적 권고 지침 기전 신호 발현 유전자 경로 통로 수용체 만삭
용적 심방 심실 우심실 좌심실 동맥 정맥 폐포 기도 투여 노출 표지 자료 억제제 양측 전신 국소 표본 신경 무작위 배양 영상 심박수 수액 수유""".split())
# 'X 감소'는 'X reduction'보다 'reduction in X'가 자연스럽다
OF = {"감소": "in", "증가": "in", "상승": "in", "저하": "in", "변화": "in", "위험": "of", "억제": "of"}
# 꾸밈말로만 쓰는 영어: 조사가 붙은 자리(전신이, 국소에)에는 붙이지 않는다
MODIFIER = set("전신 국소 무작위 비침습 침습 전향 후향 비열등 말초 원위 근위".split())
# 조사와 모양이 같은 말: 앞이 띄어쓰기일 때만 찾는다(**AM**인지)
LIKE_PARTICLE = ("인지", "인과")

PAIR = re.compile(r"(\*\*)?\(([^()]*)\)")
BOLDPAIR = re.compile(r"\*\*([가-힣][가-힣0-9· -]*)\*\*\(([A-Za-z][A-Za-z0-9 ,'/-]*)\)")
SKIP = re.compile(r"!\[[^\]]*\]\([^)]*\)|\[[^\]]*\]\([^)]*\)|`[^`]*`|https?://\S+|<[^>]+>"
                  r"|\([^()]*(?:\([^()]*\)[^()]*)*\)")


def is_hangul(c):
    return "가" <= c <= "힣"


def english_paren(p):
    """괄호 안이 영어 용어인가. 연도가 든 인용과 장 번호(B04)는 아니다."""
    return (re.fullmatch(r"[A-Za-z][A-Za-z0-9 ,'/-]*", p) and not re.search(r"\b(19|20)\d\d\b", p)
            and not re.fullmatch(r"[ABC]\d\d(, ?[ABC]\d\d)*", p))


def last_word(en):
    return en.split(",")[0].split()[-1].lower().rstrip("s")


class Glosser:
    def __init__(self):
        self.local = {}  # (장, 한국어) -> 그 장에서만 다른 영어. 사전에는 ':=' 로 적는다
        self.terms = {}  # 한국어 -> (영어, 꾸미는 꼴, 붙을 때만, 쓰는 장)
        for line in TERMS.read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                continue
            for item in line.split("|"):
                ko, _, en = item.strip().partition("=")
                if not en:
                    continue
                en, _, only = en.partition("@")
                en, _, adj = en.partition("~")
                bound = ko.startswith("+")
                ko = ko.lstrip("+")
                if ko.endswith(":"):
                    for c in only.split(","):
                        self.local[c, ko[:-1]] = (en, adj or en, bound, None)
                    continue
                if ko in self.terms and self.terms[ko][0] != en:
                    raise SystemExit(f"terms_ko_en.txt: '{ko}'가 두 번 나온다")
                self.terms[ko] = (en, adj or en, bound, set(only.split(",")) if only else None)
        rows = json.loads((ROOT / "data" / "glossary.json").read_text(encoding="utf-8"))
        if isinstance(rows, dict):
            rows = next(v for v in rows.values() if isinstance(v, list))
        self.abbr = {r[0] for r in rows}
        self.used = {}

    def run(self, s, i, cid):
        """s[i:]에서 시작하는 가장 긴 용어 묶음 -> (끝, [용어들]) 또는 None"""
        best = None

        def walk(pos, got):
            nonlocal best
            for n in range(min(16, len(s) - pos), 0, -1):
                t = self.local.get((cid, s[pos:pos + n])) or self.terms.get(s[pos:pos + n])
                if not t or (t[3] and cid not in t[3]) or (not got and t[2]):
                    continue
                if got and s[pos - 1] != " " and s.startswith(LIKE_PARTICLE, pos):
                    continue
                end, now = pos + n, got + [s[pos:pos + n]]
                if PARTICLE.match(s, end):
                    if best is None or end > best[0] or (end == best[0] and len(now) < len(best[1])):
                        best = (end, now)
                    whole = True
                else:
                    whole = False
                if len(now) < 4 and end < len(s):
                    if s[end] == " ":
                        walk(end + 1, now)
                    elif is_hangul(s[end]) and not whole:
                        walk(end, now)
                if whole:  # '폐포화+도'를 찾았으면 '폐+포화도'로 다시 쪼개지 않는다
                    break
        walk(i, [])
        return best

    def english(self, kos, cid):
        t = [self.local.get((cid, k)) or self.terms[k] for k in kos]
        if len(kos) > 1 and kos[-1] in OF:
            return f"{t[-1][0]} {OF[kos[-1]]} {self.english(kos[:-1], cid)}"
        en = " ".join([x[1] for x in t[:-1]] + [t[-1][0]])
        return en.replace(" derived", "-derived").replace(" induced", "-induced")

    def is_abbr(self, p):
        return p in self.abbr or bool(re.fullmatch(r"[A-Za-z0-9-]*[A-Z][A-Za-z0-9-]*[A-Z][A-Za-z0-9-]*", p))

    def line(self, s, seen, cid="", basic=None):
        """seen: 이미 붙인 용어. basic: 쉬운 말용(None이면 쉬운 말은 단독으로 붙이지 않는다)."""
        out, i = [], 0
        while i < len(s):
            m = BOLDPAIR.match(s, i)
            if m and english_paren(m.group(2)):
                ko, p = m.groups()
                en = p
                if self.is_abbr(p):
                    r = self.run(ko, 0, cid)
                    en = f"{self.english(r[1], cid)}, {p}" if r and r[0] == len(ko) else None
                if en:
                    out.append(f"**{en}**({ko})")
                    seen.add(ko)
                    i = m.end()
                    continue
            m = SKIP.match(s, i)
            if m:
                out.append(m.group())
                i = m.end()
                continue
            r = None
            if is_hangul(s[i]) or s[i].isdigit():
                if not i or not (s[i - 1].isalnum() or s[i - 1] == "-" or s[i - 1] != " " and s.startswith(LIKE_PARTICLE, i)):
                    r = self.run(s, i, cid)
            if not r:
                out.append(s[i])
                i += 1
                continue
            end, kos = r
            ko, en = s[i:end], self.english(kos, cid)
            store = basic if len(kos) == 1 and ko in BASIC else seen
            m = PAIR.match(s, end)
            if m and english_paren(m.group(2)):
                star, p = m.group(1) or "", m.group(2)
                new = None
                if self.is_abbr(p):
                    new = en if p in en else f"{en}, {p}"
                elif last_word(p) == last_word(en):
                    new = p
                    if len(p.split(",")[0].split()) > len(en.split()):
                        # 원시 대식세포(primitive macrophage): 앞말까지 한 용어다
                        pre = re.search(r"(?:^|(?<= ))[가-힣]+ $", "".join(out))
                        if pre and not star and "novo" not in p:
                            head = "".join(out)[:pre.start()]
                            out = [head]
                            ko = pre.group() + ko
                        else:
                            new = None
                seen.add(s[i:end])
                out.append(f"{new}{star}({ko})" if new else s[i:m.end()])
                i = m.end()
                continue
            before = "".join(out[-60:]).rstrip("* ").lower()
            if (store is None or ko in store or (ko in MODIFIER and end < len(s) and is_hangul(s[end])) or before.endswith(en.lower())
                    or (s[end] == "(" if end < len(s) else False) and ko in s[end:]):
                out.append(ko)
            else:
                store.add(ko)
                self.used[ko] = en
                out.append(f"{en}({ko})")
            i = end
        return "".join(out)

    def text(self, s, cid="", seen=None):
        """카드 앞뒤, 지문, 선지처럼 짧은 글"""
        seen = set() if seen is None else seen
        return "\n".join(self.line(x, seen, cid) for x in s.split("\n"))

    def title(self, s, cid=""):
        """제목: 쉬운 말도 붙인다"""
        return self.line(s, set(), cid, set())

    def markdown(self, md, cid=""):
        """교과서와 덱: 제목마다 새로 센다. 출처와 검증 메모, 머리말 표시는 그대로 둔다."""
        out, seen, basic, off, code = [], set(), set(), False, False
        for x in md.split("\n"):
            fence = x.startswith("```")
            code ^= fence
            h = None if code or fence else re.match(r"(#{1,4}) (.*)", x)
            if h:
                if len(h.group(1)) <= 2:
                    off = bool(re.search(r"출처|참고문헌|검증 메모|더 읽을", x))
                seen = set()
                out.append(x if off else f"{h.group(1)} {self.title(h.group(2), cid)}")
            elif re.match(r"\*\*\d+\. \[(R|A|An)\]", x):  # 덱 문서의 카드 번호: 카드마다 새로 센다
                seen, basic = set(), None
                out.append(x)
            elif code or fence or off or re.match(r"- (단계 L|검증 표시|공부용 자료)", x):
                out.append(x)
            else:
                out.append(self.line(x, seen, cid, basic))
        return "\n".join(out)
