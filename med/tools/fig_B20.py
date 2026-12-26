#!/usr/bin/env python3
"""B20 우심실-폐동맥 결합 그림."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def loops():
    f = Fig(860, 560, "우심실 압력-용적 고리 모식도: 정상, 적응, 결합이 풀린 상태")
    f.text(430, 30, "빨간 선 = Ees, 파란 선 = Ea (모식도, 실측 아님)", 16, GRAY, "middle", True)
    # 이름, ESP, EDV, ESV, V0, Pdia, Ees, Ea, 비율, 색
    P = [("정상", 25, 140, 60, 20, 4, "0.62", "0.31", "2.0", LTEAL, TEAL, "여유가 크다"),
         ("적응: 비후", 75, 150, 75, 12.5, 8, "1.2", "1.0", "1.2", LAMBER, AMBER, "용적은 거의 그대로"),
         ("풀림: 확장", 76, 230, 185, 76.4, 16, "0.70", "1.69", "0.41", LRED, RED, "늘어나고 SV가 준다")]
    for i, (name, pes, edv, esv, v0, dia, ees, ea, ratio, fill, col, note) in enumerate(P):
        ox = 62 + i * 278
        X = lambda v: round(ox + v * 215 / 250, 1)
        Y = lambda p: round(400 - p * 3.0, 1)
        f.box(ox - 10, 48, 235, 34, [name], fill, col, 16)
        f.parts.append(f'<path d="M{ox} {Y(100)} V400 H{ox + 222}" fill="none" stroke="{GRAY}" stroke-width="2"/>')
        for p in (25, 50, 75, 100):
            f.text(ox - 6, Y(p) + 5, str(p), 12, GRAY, "end")
        for v in (100, 200):
            f.text(X(v), 418, str(v), 12, GRAY, "middle")
        k = pes / (esv - v0)
        top = min(98, pes + 22)
        f.parts.append(f'<path d="M{X(v0)} 400 L{X(v0 + top / k)} {Y(top)}" stroke="{RED}" stroke-width="2.5" fill="none"/>')
        f.parts.append(f'<path d="M{X(edv)} 400 L{X(esv)} {Y(pes)}" stroke="{BLUE}" stroke-width="2.5" fill="none" stroke-dasharray="7 4"/>')
        ej = pes * 0.72
        f.parts.append(f'<path d="M{X(esv)} {Y(2)} C{X(esv + (edv - esv) * .5)} {Y(2)} {X(edv - 8)} {Y(dia * .6)} {X(edv)} {Y(dia)} '
                       f'V{Y(ej)} C{X(edv - (edv - esv) * .3)} {Y(pes * 1.12)} {X(esv + (edv - esv) * .3)} {Y(pes * 1.1)} {X(esv)} {Y(pes)} Z" '
                       f'fill="{fill}" fill-opacity="0.6" stroke="{GRAY}" stroke-width="2.5"/>')
        f.parts.append(f'<circle cx="{X(esv)}" cy="{Y(pes)}" r="5" fill="{PURPLE}"/>')
        f.box(ox - 10, 450, 235, 88, [f"Ees/Ea = {ratio}", f"Ees {ees}, Ea {ea} mmHg/mL", f"SV {edv - esv} mL, EDV {edv} mL", note], "#ffffff", col, 15)
    f.text(430, 438, "가로축: 용적(mL)   세로축: 압력(mmHg)   보라 점: 수축기말점", 14, GRAY, "middle")
    f.save("B20_loops.svg")


def threshold():
    f = Fig(860, 560, "연구마다 다른 Ees/Ea 값: 정상 범위와 문턱")
    X = lambda v: round(300 + v * 225, 1)
    f.text(430, 32, "Ees/Ea: 정상 범위와 연구별 문턱", 18, GRAY, "middle", True)
    for v in (0, 0.5, 1.0, 1.5, 2.0):
        f.parts.append(f'<path d="M{X(v)} 60 V462" stroke="#d5d8dc" stroke-width="1"/>')
        f.text(X(v), 484, f"{v:.1f}", 14, GRAY, "middle")
    f.parts.append(f'<path d="M{X(0)} 462 H{X(2.4)}" stroke="{GRAY}" stroke-width="2"/>')
    rng = [("효율이 가장 좋은 범위", "종설", 1.5, 2.0, None, LTEAL, TEAL, "1.5–2.0"),
           ("대조군(6명)", "평균 ± SD", 1.5, 2.3, 1.9, LTEAL, TEAL, "1.9 ± 0.4"),
           ("쉴 때 보존되는 범위", "종설, PH", 0.7, 1.5, None, LAMBER, AMBER, "0.7–1.5")]
    y = 72
    for name, sub, a, b, m, fill, col, lab in rng:
        f.text(24, y + 16, name, 15, "#1a1a1a", "start", True)
        f.text(24, y + 34, sub, 13)
        f.parts.append(f'<rect x="{X(a)}" y="{y + 4}" width="{X(b) - X(a):.1f}" height="28" rx="6" fill="{fill}" stroke="{col}" stroke-width="1.8"/>')
        f.text((X(a) + X(b)) / 2, y + 24, lab, 14, col, "middle", True)
        y += 54
    pts = [("우심실 확장 + EF &lt; 35%", "PH 42명, 침습 고리", 0.805, RED, "0.805"),
           ("임상 악화", "코호트, 종설 인용", 0.70, RED, "0.70"),
           ("우심실 기능 저하", "동물 모델, 종설 인용", 0.68, PURPLE, "0.68"),
           ("임상 악화", "PAH 26명, 다중박동", 0.65, RED, "0.65")]
    for name, sub, v, col, lab in pts:
        f.text(24, y + 16, name, 15, "#1a1a1a", "start", True)
        f.text(24, y + 34, sub, 13)
        f.parts.append(f'<path d="M{X(0)} {y + 18} H{X(v)}" stroke="{col}" stroke-width="3"/><circle cx="{X(v)}" cy="{y + 18}" r="8" fill="{col}"/>')
        f.text(X(v) + 18, y + 23, lab + " 미만", 15, col, "start", True)
        y += 54
    f.box(24, 504, 812, 40, ["대상, 측정법, 결과변수가 서로 다르다. 하나의 문턱으로 합치지 않는다."], LAMBER, AMBER, 15)
    f.save("B20_threshold.svg")


loops()
threshold()
