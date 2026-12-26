#!/usr/bin/env python3
"""A17 혈액 질환 그림: 미숙아 빈혈의 원인, 혈소판감소의 시기별 감별."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def anemia():
    f = Fig(860, 560, "미숙아 빈혈의 네 원인과 줄이는 방법")
    f.text(140, 32, "원인", 16, GRAY, "middle", True)
    f.text(430, 32, "결과", 16, GRAY, "middle", True)
    f.text(720, 32, "줄이는 방법", 16, GRAY, "middle", True)
    rows = [
        (["EPO 반응이 약하다", "간이 만들고 빈혈에 둔감"], ["ESA", "수혈은 준다. 신경 이득은 엇갈림"]),
        (["채혈 손실", "4주에 24.2 mL/kg"], ["검사 줄이기, 덜 뽑기", "필요한 양만"]),
        (["빠른 성장", "혈액량이 함께 늘어야 한다"], ["제대 결찰 지연", "시작할 때의 적혈구를 늘린다"]),
        (["철 부족", "임신 3분기를 놓쳤다"], ["철분 2–3 mg/kg/일", "수혈이 많으면 철 과잉 주의"]),
    ]
    for i, (a, b) in enumerate(rows):
        y = 55 + i * 105
        f.box(20, y, 240, 70, a, LRED, RED)
        f.box(590, y, 255, 70, b, LTEAL, TEAL)
        f.arrow([(260, y + 35), (330, 245 if i in (1, 2) else (190 if i == 0 else 300))], RED, 2)
    f.box(335, 165, 200, 160, ["미숙아 빈혈", "최저점 4–6주", "Hb 약 7–8 g/dL", "", "만삭아: 10–12주,", "10 아래는 드물다"], LAMBER, AMBER)
    f.arrow([(435, 325), (435, 470)], PURPLE)
    f.box(150, 475, 570, 65, ["문턱 아래로 내려가면 적혈구 수혈", "문턱은 생후 주수와 호흡 보조로 정한다"], LPURPLE, PURPLE)
    f.save("A17_anemia.svg")


def platelet():
    f = Fig(860, 560, "혈소판감소의 시기별 감별")
    f.box(270, 20, 320, 55, ["혈소판 &lt;150,000/µL", "언제 시작했는가?"], "#f4f6f8", GRAY)
    f.arrow([(270, 48), (210, 48), (210, 105)], BLUE)
    f.arrow([(590, 48), (650, 48), (650, 105)], RED)
    f.box(60, 110, 300, 45, ["생후 72시간 이전"], LBLUE, BLUE)
    f.box(500, 110, 300, 45, ["생후 72시간 이후"], LRED, RED)
    f.arrow([(135, 155), (135, 200)], BLUE)
    f.arrow([(320, 155), (320, 200)], BLUE)
    f.arrow([(650, 155), (650, 200)], RED)
    f.box(20, 205, 215, 110, ["미숙아", "태반 기능 부전,", "태아 성장 제한", "대개 저절로 회복"], LTEAL, TEAL)
    f.box(250, 205, 225, 110, ["건강해 보이는 만삭아", "산모 혈소판 정상", "→ NAIT를 의심한다"], LPURPLE, PURPLE)
    f.box(500, 205, 300, 110, ["세균 감염 또는 NEC", "50,000 아래로 빨리 떨어진다", "배 진찰, 혈액배양, 항생제"], LRED, RED)
    f.arrow([(362, 315), (362, 355)], PURPLE)
    f.box(210, 360, 305, 75, ["HPA를 맞춘 혈소판", "바로 없으면 맞추지 않은 혈소판"], LPURPLE, PURPLE)
    f.arrow([(127, 315), (127, 465)], TEAL)
    f.arrow([(650, 315), (650, 465)], RED)
    f.box(20, 470, 780, 65, ["주요 출혈이 없는 소비성 감소: 25,000/µL 미만에서 예방 수혈", "출혈, 수술, NAIT에는 이 문턱을 그대로 쓰지 않는다"], LAMBER, AMBER)
    f.save("A17_platelet.svg")


if __name__ == "__main__":
    anemia()
    platelet()
