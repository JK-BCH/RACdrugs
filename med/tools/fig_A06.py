#!/usr/bin/env python3
"""A06 그림 2개: ADME 차이 지도, caffeine 부하용량 농도 곡선(계산값)."""
import math

from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def adme():
    f = Fig(860, 560, "신생아의 흡수·분포·대사·배설 차이와 처방에 미치는 영향")
    f.text(135, 32, "단계", 15, GRAY, "middle", True)
    f.text(400, 32, "신생아에서 다른 점", 15, GRAY, "middle", True)
    f.text(710, 32, "처방에 미치는 영향", 15, GRAY, "middle", True)
    rows = [
        ("흡수", ["위 배출이 느리고 위 pH가 높은 시기", "피부가 얇다"], ["경구 최고 농도가 늦다", "바른 약도 전신으로"], LAMBER, AMBER, GRAY),
        ("분포", ["물이 많고 지방이 적다", "albumin 결합이 적다"], ["수용성 약의 Vd ↑", "1회 용량(mg/kg) ↑"], LBLUE, BLUE, BLUE),
        ("대사", ["CYP1A2, UGT가 낮다", "sulfate 포합은 성숙하다"], ["효소마다 다르게 판단", "caffeine 반감기 ↑"], LPURPLE, PURPLE, PURPLE),
        ("배설", ["GFR이 낮고 첫 2주에 빨리 는다", "NSAID, 저체온에서 더 낮아진다"], ["청소율(CL) ↓", "투여 간격 ↑"], LRED, RED, RED),
    ]
    for i, (a, b, c, fill, st, ar) in enumerate(rows):
        y = 50 + i * 92
        f.box(60, y, 150, 68, [a], fill, st, 17)
        f.box(250, y, 300, 68, b, fill, st)
        f.arrow([(550, y + 34), (606, y + 34)], ar, 3)
        f.box(610, y, 200, 68, c, fill, st)
    f.box(60, 440, 750, 88, ["반감기 = 0.693 × Vd ÷ CL", "Vd가 크고 CL이 작으면 반감기가 길어진다", "부하용량은 Vd로, 유지용량은 CL로, 간격은 반감기로 정한다"], LTEAL, TEAL, 17)
    f.save("A06_adme.svg")


def loading():
    # base 기준. Vd 0.85 L/kg, 반감기 84시간. 부하 10 mg/kg, 유지 2.5 mg/kg/24시간
    vd, k = 0.85, 0.693 / 84

    def conc(t, load):
        c = load / vd * math.exp(-k * t)
        n = int(t // 24)
        for j in range(1 if load else 0, n + 1):
            c += 2.5 / vd * math.exp(-k * (t - 24 * j))
        return c

    f = Fig(860, 560, "부하용량 유무에 따른 caffeine 농도: 계산으로 그린 모식도")
    x0, y0, W, H = 90, 460, 700, 380
    X = lambda t: x0 + t / 480 * W
    Y = lambda c: y0 - c / 20 * H
    f.parts.append(f'<rect x="{x0}" y="{Y(20)}" width="{W}" height="{Y(5) - Y(20):.1f}" fill="{LTEAL}"/>')
    f.text(x0 + W - 8, Y(20) + 20, "흔히 쓰는 범위 5–20 mg/L", 14, TEAL, "end")
    for c in (0, 5, 10, 15, 20):
        f.parts.append(f'<path d="M{x0 - 5} {Y(c)} L{x0} {Y(c)}" stroke="{GRAY}" stroke-width="1.5"/>')
        f.text(x0 - 10, Y(c) + 5, str(c), 14, GRAY, "end")
    for d in range(0, 21, 2):
        f.text(X(d * 24), y0 + 22, str(d), 14, GRAY, "middle")
    f.parts.append(f'<path d="M{x0} {Y(20)} L{x0} {y0} L{x0 + W} {y0}" fill="none" stroke="{GRAY}" stroke-width="1.8"/>')
    f.text(x0 + W / 2, y0 + 48, "치료 시작 뒤 날짜(일)", 15, GRAY, "middle")
    f.text(x0 - 60, Y(20) - 18, "caffeine(base) 농도, mg/L", 15, GRAY)
    for load, col in ((10, BLUE), (0, RED)):
        pts = []
        for h in range(0, 480):
            if h % 24 == 0 and h:
                pts.append((h - 0.01, conc(h - 0.01, load)))
            pts.append((h, conc(h, load)))
        d = "M" + " L".join(f"{X(t):.1f} {Y(c):.1f}" for t, c in pts)
        f.parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4"/>')
    f.text(X(12), Y(15.6), "부하 + 유지", 15, BLUE, "start", True)
    f.text(X(100), Y(6.2), "유지용량만", 15, RED, "start", True)
    f.text(X(210), Y(3.2), "정상상태까지 반감기의 4–5배(약 14–18일)", 14, GRAY)
    f.text(x0, y0 + 80, "모식도. 가정: Vd 0.85 L/kg, 반감기 84시간, 부하 base 10 mg/kg, 유지 base 2.5 mg/kg/일. 측정값이 아니다.", 13, GRAY)
    f.save("A06_loading.svg")
    for t in (0, 24, 72, 120, 168, 336, 456):
        print(t, round(conc(t, 10), 1), round(conc(t, 0), 1))


adme()
loading()
