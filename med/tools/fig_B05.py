#!/usr/bin/env python3
"""B05 그림: 활동전위 단계, 칼슘 순환."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def ap():
    f = Fig(860, 520, "심실근 활동전위의 다섯 단계와 주된 이온 전류 모식도")
    f.text(30, 34, "심실근 활동전위 (모식도, 시간축은 실제 비율이 아니다)", 16, GRAY, "start", True)
    f.parts.append(f'<path d="M90 60 L90 400 L820 400" fill="none" stroke="{GRAY}" stroke-width="1.6"/>')
    f.text(80, 354, "−85", 14, GRAY, "end")
    f.text(80, 164, "0", 14, GRAY, "end")
    f.text(24, 60, "막전위", 14)
    f.text(24, 78, "(mV)", 13)
    f.text(815, 422, "시간", 14, GRAY, "end")
    f.parts.append(f'<path d="M90 160 L810 160" stroke="#bbbbbb" stroke-width="1" stroke-dasharray="5 5"/>')
    f.parts.append(f'<path d="M100 350 L200 350 L212 90 C218 118 224 132 236 136 C300 122 400 134 450 168 C500 205 520 330 580 350 L800 350" fill="none" stroke="{PURPLE}" stroke-width="4"/>')
    for x, y, t in ((190, 230, "0"), (232, 108, "1"), (440, 124, "2"), (530, 240, "3"), (690, 340, "4"), (145, 340, "4")):
        f.text(x, y, t, 20, PURPLE, "middle", True)
    f.box(236, 190, 170, 50, ["0: Na⁺ 유입", "Nav1.5"], LRED, RED)
    f.box(320, 48, 230, 50, ["2: Ca²⁺ 유입 ↔ K⁺ 유출", "Cav1.2"], LBLUE, BLUE)
    f.box(100, 48, 100, 50, ["1: K⁺ 유출", "Ito"], LAMBER, AMBER)
    f.box(570, 200, 180, 50, ["3: K⁺ 유출", "IKr, IKs, IK1"], LAMBER, AMBER)
    f.box(610, 270, 180, 50, ["4: 안정기", "IK1이 유지"], "#f4f6f8", GRAY)
    f.parts.append(f'<rect x="205" y="440" width="290" height="16" fill="{LRED}" stroke="{RED}"/>')
    f.text(350, 476, "불응기: 새 자극에 반응하지 않는다", 14, RED, "middle")
    f.save("B05_ap.svg")


def ec():
    f = Fig(860, 600, "심근세포의 칼슘 순환 모식도: 유입, 방출, 결합, 회수")
    f.text(30, 30, "세포 밖", 15, GRAY, "start", True)
    f.parts.append(f'<rect x="30" y="80" width="800" height="12" fill="#d9d9d9" stroke="{GRAY}"/>')
    f.text(30, 116, "세포막과 T세관", 13)
    f.box(170, 56, 190, 58, ["L형 통로 (Cav1.2)", "Rad가 억제"], LBLUE, BLUE)
    f.box(600, 56, 200, 58, ["NCX", "Na⁺ 3 유입, Ca²⁺ 1 유출"], LTEAL, TEAL)
    f.arrow([(265, 20), (265, 56)], BLUE)
    f.text(277, 42, "① Ca²⁺ 유입(소량)", 14, BLUE, "start", True)
    f.arrow([(265, 114), (265, 200)], BLUE)
    f.text(277, 162, "약 15 nm", 13, BLUE)
    f.box(170, 200, 190, 54, ["RyR2", "SR의 방출 통로"], LRED, RED)
    f.box(170, 254, 440, 96, ["근소포체(SR)", "이완기 말 자유 Ca²⁺ 1–1.5 mmol/L"], LAMBER, AMBER)
    f.box(610, 254, 200, 96, ["SERCA2a", "ATP 1개로 Ca²⁺ 2개", "PLN이 억제"], LPURPLE, PURPLE)
    f.arrow([(170, 227), (90, 227), (90, 480), (170, 480)], RED, 4)
    f.text(100, 400, "② CICR(대량)", 14, RED, "start", True)
    f.box(170, 440, 330, 80, ["③ 트로포닌 C에 결합", "액틴-미오신이 미끄러져 수축", "자유 Ca²⁺ 약 1 µmol/L"])
    f.arrow([(500, 480), (710, 480), (710, 350)], PURPLE, 4)
    f.text(590, 504, "④ SR로 회수 → 이완", 14, PURPLE, "middle", True)
    f.arrow([(500, 455), (838, 455), (838, 85), (800, 85)], TEAL, 2)
    f.text(828, 440, "⑤ 세포 밖으로", 14, TEAL, "end", True)
    f.arrow([(700, 56), (700, 20)], TEAL)
    f.text(430, 552, "정상 상태: 한 박동에 ①로 들어온 양 = ⑤로 나간 양", 15, GRAY, "middle", True)
    f.text(430, 578, "PKA: Rad와 PLN을 인산화해 억제를 풀고, 트로포닌 I를 인산화해 Ca²⁺ 친화도를 낮춘다", 14, GRAY, "middle")
    f.save("B05_ec.svg")


if __name__ == "__main__":
    ap()
    ec()
