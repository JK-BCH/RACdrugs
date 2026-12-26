#!/usr/bin/env python3
"""A10 황달 그림: 대사 경로와 막히는 곳, 38주 아기의 세 문턱."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def pathway():
    f = Fig(860, 600, "bilirubin 대사 경로와 병마다 막히는 곳")
    f.text(170, 30, "정상 경로", 16, GRAY, "middle", True)
    f.text(600, 30, "문제가 생기는 곳", 16, GRAY, "middle", True)
    rows = [
        (50, ["적혈구의 heme", "HO → biliverdin → bilirubin"], LRED, RED,
         ["생산이 는다 (간접형 ↑)", "동종면역 용혈, G6PD 결핍, 두피혈종·멍"]),
        (155, ["혈액: 간접형 bilirubin", "albumin에 결합"], LAMBER, AMBER,
         ["유리 bilirubin이 뇌로 간다", "albumin &lt;3.0, 패혈증, 임상 불안정"]),
        (260, ["간세포: 섭취와 포합", "UGT1A1"], LBLUE, BLUE,
         ["포합이 준다 (간접형 ↑)", "신생아의 미숙, Gilbert, Crigler-Najjar"]),
        (365, ["담즙으로 배설", "MRP2, 담관"], LTEAL, TEAL,
         ["배설이 막힌다 (직접형 ↑)", "담도폐쇄, Dubin-Johnson, 패혈증"]),
        (470, ["장", "대변으로 나간다"], LPURPLE, PURPLE,
         ["장간순환이 는다 (간접형 ↑)", "섭취 부족, 늦은 대변"]),
    ]
    for i, (y, left, fill, stroke, right) in enumerate(rows):
        f.box(50, y, 240, 62, left, fill, stroke)
        f.box(430, y, 370, 62, right, "#ffffff", stroke)
        f.parts.append(f'<path d="M430 {y+31} L300 {y+31}" stroke="{stroke}" stroke-width="2" stroke-dasharray="5 4" fill="none"/>')
        if i < 4:
            f.arrow([(170, y + 62), (170, y + 105)], GRAY)
    f.arrow([(50, 501), (22, 501), (22, 186), (50, 186)], PURPLE, 2)
    f.text(50, 562, "왼쪽 보라색 화살표: 장간순환. β-glucuronidase가 glucuronide를 떼면 다시 흡수된다.", 14, PURPLE)
    f.text(50, 585, "광선치료는 간의 포합을 거치지 않고 나갈 수 있는 이성질체를 만든다.", 14, GRAY)
    f.save("A10_pathway.svg")


H = [24, 48, 72, 96]


def panel(f, x0, title, photo, exch):
    top, bot, w = 90, 440, 300
    X = lambda h: x0 + (h - 24) / 72 * w
    Y = lambda v: bot - (v - 8) / 22 * (bot - top)
    f.text(x0 + w / 2, 66, title, 16, "#1a1a1a", "middle", True)
    for v in (10, 15, 20, 25, 30):
        f.parts.append(f'<path d="M{x0} {Y(v):.1f} H{x0+w}" stroke="#dddddd" stroke-width="1"/>')
        f.text(x0 - 10, round(Y(v) + 5, 1), str(v), 13, GRAY, "end")
    f.parts.append(f'<path d="M{x0} {top} V{bot} H{x0+w}" stroke="{GRAY}" stroke-width="1.5" fill="none"/>')
    for h in H:
        f.text(X(h), bot + 20, f"{h}", 13, GRAY, "middle")
    f.text(x0 + w / 2, bot + 42, "생후 시간", 14, GRAY, "middle")
    for vals, col, dash in ((exch, RED, ""), ([v - 2 for v in exch], AMBER, "7 5"), (photo, BLUE, "")):
        pts = " L".join(f"{X(h):.1f} {Y(v):.1f}" for h, v in zip(H, vals))
        f.parts.append(f'<path d="M{pts}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="{dash}"/>')
        for h, v in zip(H, vals):
            f.parts.append(f'<circle cx="{X(h):.1f}" cy="{Y(v):.1f}" r="4" fill="{col}"/>')
    for vals, col, dy in ((exch, RED, -10), (photo, BLUE, 20)):
        for h, v in zip(H, vals):
            dx = 20 if h == 24 else 0
            f.text(round(X(h) + dx, 1), round(Y(v) + dy - (9 if h == 24 and dy < 0 else 0), 1), f"{v}", 13, col, "middle")


def thresholds():
    f = Fig(860, 600, "38주 아기의 광선치료, 상향치료, 교환수혈 문턱")
    f.text(20, 28, "38주 아기의 문턱 (TSB, mg/dL)", 17, "#1a1a1a", "start", True)
    panel(f, 80, "신경독성 위험인자 없음", [12.3, 16.0, 18.8, 20.8], [21.4, 24.1, 26.0, 27.1])
    panel(f, 500, "신경독성 위험인자 있음", [10.6, 14.0, 16.6, 18.3], [17.7, 20.2, 22.1, 23.5])
    for x, col, dash, t in ((90, BLUE, "", "광선치료"), (290, AMBER, "7 5", "상향치료(교환수혈 − 2)"), (570, RED, "", "교환수혈")):
        f.parts.append(f'<path d="M{x} 512 h44" stroke="{col}" stroke-width="3" stroke-dasharray="{dash}"/>')
        f.text(x + 54, 517, t, 15, col, "start", True)
    f.text(20, 552, "AAP 2022 지침 그림의 선에서 24, 48, 72, 96시간 값을 읽어 직선으로 이은 근사 그림이다.", 14)
    f.text(20, 576, "진료에는 원문의 시간별 표를 쓴다.", 14)
    f.save("A10_thresholds.svg")


if __name__ == "__main__":
    pathway()
    thresholds()
