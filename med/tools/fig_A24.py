"""A24 그림: 같은 아기의 분류, 예방 시험의 상대위험, 급성기와 만성기의 환기."""
import math

from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def defs():
    f = Fig(860, 560, "36주의 상태가 다른 같은 아기를 다섯 정의로 분류한 표")
    f.text(430, 28, "26주 출생, 산소 35일. 36주의 지원만 바꾸면", 17, GRAY, "middle", True)
    cols = ["1979", "1988", "2001", "2018", "2019"]
    for i, c in enumerate(cols):
        f.text(290 + i * 120, 66, c, 16, GRAY, "middle", True)
    NO, MILD, MID, SEV, UNK = ("#f4f6f8", GRAY), (LTEAL, TEAL), (LAMBER, AMBER), (LRED, RED), ("#ffffff", GRAY)
    rows = [
        (["① 지원 없음"], [("BPD", MID), ("아님", NO), ("경증", MILD), ("아님", NO), ("아님", NO)]),
        (["② NC 0.5 L/min", "100%"], [("BPD", MID), ("BPD", MID), ("유효 FiO2로", UNK), ("II", MID), ("1", MILD)]),
        (["③ CPAP 21%"], [("BPD", MID), ("아님", NO), ("중증", SEV), ("I", MILD), ("2", MID)]),
        (["④ HFNC 4 L/min", "25%"], [("BPD", MID), ("BPD", MID), ("중등증/중증", MID), ("II", MID), ("2", MID)]),
        (["⑤ 침습 환기 21%"], [("BPD", MID), ("아님", NO), ("중증", SEV), ("II", MID), ("3", SEV)]),
        (["⑥ NC 1 L/min", "21%"], [("BPD", MID), ("아님", NO), ("불분명", UNK), ("칸 없음", UNK), ("1", MILD)]),
    ]
    for j, (lab, cells) in enumerate(rows):
        y = 82 + j * 70
        f.box(20, y, 200, 58, lab, LBLUE, BLUE)
        for i, (t, (a, b)) in enumerate(cells):
            f.box(235 + i * 120, y, 110, 58, [t], a, b)
    f.text(430, 528, "1979와 1988은 있다/없다만 정한다. 나머지는 등급이다. 2001의 HFNC는 양압으로 보느냐에 따라 갈린다.", 13, GRAY, "middle")
    f.save("A24_defs.svg")


def rr():
    f = Fig(860, 620, "BPD 예방 중재의 상대위험과 95% 신뢰구간")
    f.text(430, 28, "BPD 예방 중재의 상대위험(95% CI)", 17, GRAY, "middle", True)
    x0, x1, lo, hi = 400, 700, 0.5, 1.4

    def X(v):
        return round(x0 + (x1 - x0) * math.log(v / lo) / math.log(hi / lo), 1)

    top, bot = 76, 530
    f.parts.append(f'<path d="M{X(1)} {top} L{X(1)} {bot}" stroke="{GRAY}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    f.parts.append(f'<path d="M{x0} {bot} L{x1} {bot}" stroke="{GRAY}" stroke-width="1.6"/>')
    for v in (0.5, 0.7, 1.0, 1.4):
        f.parts.append(f'<path d="M{X(v)} {bot} L{X(v)} {bot + 6}" stroke="{GRAY}" stroke-width="1.6"/>')
        f.text(X(v), bot + 24, f"{v:.1f}", 14, GRAY, "middle")
    f.text(X(0.69), 62, "중재가 유리", 14, TEAL, "middle")
    f.text(X(1.2), 62, "대조가 유리", 14, RED, "middle")
    rows = [
        ("사망·BPD", None),
        ("CPAP (SUPPORT)", (0.95, 0.85, 1.05)),
        ("LISA (OPTIMIST-A)", (0.87, 0.74, 1.03)),
        ("흡입 budesonide (NEUROSIS)", (0.86, 0.75, 1.00)),
        ("budesonide-surfactant (BiB)", (1.00, 0.90, 1.11)),
        ("산전 스테로이드 (메타분석)", (0.90, 0.83, 0.98)),
        ("비타민 A 근주 (Tyson)", (0.89, 0.80, 0.99)),
        ("BPD만", None),
        ("산전 스테로이드 (메타분석)", (1.04, 0.93, 1.15)),
        ("7일 전 dexamethasone (코크란)", (0.72, 0.63, 0.82)),
        ("7일 전 hydrocortisone (코크란)", (0.92, 0.81, 1.06)),
        ("7일 이후 dexamethasone (코크란)", (0.76, 0.66, 0.87)),
        ("7일 이후 hydrocortisone (코크란)", (1.10, 0.92, 1.31)),
    ]
    y = 90
    for lab, v in rows:
        if v is None:
            f.text(24, y + 5, lab, 15, PURPLE, "start", True)
        else:
            m, a, b = v
            c = BLUE if b < 1 else GRAY
            f.text(40, y + 5, lab, 14)
            f.parts.append(f'<path d="M{X(a)} {y} L{X(b)} {y}" stroke="{c}" stroke-width="2.6"/>')
            f.parts.append(f'<rect x="{X(m) - 5}" y="{y - 5}" width="10" height="10" fill="{c}"/>')
            f.text(720, y + 5, f"{m:.2f} ({a:.2f}–{b:.2f})", 14)
        y += 34
    f.text(430, 582, "파랑은 신뢰구간이 1을 넘지 않는 결과다. 대상과 대조군이 서로 달라 줄끼리 크기를 견주지 않는다.", 13, GRAY, "middle")
    f.text(430, 602, "7일 전 dexamethasone은 BPD를 줄이지만 뇌성마비가 는다.", 13, RED, "middle")
    f.save("A24_rr.svg")


def vent():
    f = Fig(860, 560, "급성기와 만성기의 환기 설정과 중증 BPD의 세 표현형")
    f.text(430, 28, "폐가 바뀌면 설정도 바뀐다 (값은 전문가 의견)", 17, GRAY, "middle", True)
    f.box(30, 50, 350, 60, ["급성기: 비교적 고른 폐", "저항은 정상에 가깝고 τ가 짧다"], LBLUE, BLUE)
    f.box(30, 134, 350, 96, ["Vt 4–6 mL/kg", "짧은 Ti, 빠른 횟수", "목표: 용적손상을 줄인다"], "#ffffff", BLUE)
    f.box(480, 50, 350, 60, ["만성기: 고르지 않은 폐", "저항이 높고 공기가 갇힌다"], LAMBER, AMBER)
    f.box(480, 134, 350, 96, ["Vt 8–12 mL/kg, Ti 0.5–0.8초", "흔히 20회 미만, PEEP 6–8보다 높게", "목표: 고르게 채우고 다 비운다"], "#ffffff", AMBER)
    f.arrow([(384, 80), (474, 80)], GRAY)
    f.text(429, 70, "몇 주", 14, GRAY, "middle")
    f.text(430, 274, "36주에도 중증이면 세 가지를 따로 찾는다", 16, GRAY, "middle", True)
    for x, a, b, ls in ((30, LTEAL, TEAL, ["폐실질", "57명", "CT, 흉부 영상"]),
                        (310, LRED, RED, ["폐고혈압", "48명", "심초음파"]),
                        (590, LPURPLE, PURPLE, ["큰기도", "44명", "기관지내시경"])):
        f.box(x, 296, 240, 96, ls, a, b)
        f.arrow([(x + 120, 396), (x + 120, 432)], GRAY)
    f.box(30, 436, 800, 66, ["셋 다 있는 아기 23명이 가장 많다", "나쁜 결과의 OR: 둘이면 4.9, 셋이면 12.8 (하나일 때와 비교)"], "#f4f6f8", GRAY)
    f.text(430, 532, "한 병원에서 CT와 심초음파를 모두 받은 아기 중 분류할 수 있던 73명(Wu 2020)", 13, GRAY, "middle")
    f.save("A24_vent.svg")


defs()
rr()
vent()
