#!/usr/bin/env python3
"""A16 그림: 망막 구역과 병기, 선별에서 추적까지."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def zones():
    f = Fig(860, 560, "오른눈 망막의 zone I, posterior zone II, zone II, zone III와 병기 목록 모식도")
    f.text(30, 32, "오른눈 망막을 정면에서 본 모식도", 16, GRAY, "start", True)
    cx, cy = 280, 290
    p = f.parts.append
    p(f'<circle cx="245" cy="{cy}" r="215" fill="{LAMBER}" stroke="{AMBER}" stroke-width="2"/>')
    p(f'<circle cx="{cx}" cy="{cy}" r="180" fill="{LBLUE}" stroke="{BLUE}" stroke-width="2"/>')
    p(f'<circle cx="{cx}" cy="{cy}" r="116" fill="{LPURPLE}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="6 4"/>')
    p(f'<circle cx="{cx}" cy="{cy}" r="84" fill="{LRED}" stroke="{RED}" stroke-width="2"/>')
    p(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#ffffff" stroke="{GRAY}" stroke-width="2"/>')
    p(f'<circle cx="238" cy="{cy}" r="5" fill="{GRAY}"/>')
    f.text(cx + 14, cy + 5, "시신경유두", 13)
    f.text(238, cy + 24, "중심와", 13, GRAY, "middle")
    f.text(cx, 246, "Zone I", 16, RED, "middle", True)
    f.text(cx, 196, "posterior II", 13, PURPLE, "middle", True)
    f.text(cx, 148, "Zone II", 16, BLUE, "middle", True)
    f.text(66, cy + 5, "Zone III", 15, AMBER, "middle", True)
    f.text(28, 528, "귀쪽", 15, GRAY)
    f.text(460, 528, "코쪽", 15, GRAY, "end")
    f.text(245, 540, "바깥 원 = 거상연(ora serrata)", 13, GRAY, "middle")
    f.box(490, 50, 350, 84, ["Zone I 반지름 = 유두–중심와 거리 × 2", "posterior zone II = 그 밖 유두지름 2개", "Zone II = 코쪽 거상연까지"], LBLUE, BLUE)
    f.text(490, 166, "병기(stage)", 16, GRAY, "start", True)
    rows = [("1", "경계선(demarcation line)", LTEAL, TEAL), ("2", "융기(ridge)", LTEAL, TEAL),
            ("3", "망막 밖 신생혈관", LPURPLE, PURPLE), ("4", "부분 박리 · A 중심와 보존, B 침범", LRED, RED),
            ("5", "전체 박리 · 5A, 5B, 5C", LRED, RED)]
    for i, (n, t, a, b) in enumerate(rows):
        y = 180 + i * 48
        f.box(490, y, 44, 40, [n], a, b)
        f.box(540, y, 300, 40, [t], a, b)
    f.box(490, 436, 350, 62, ["Plus = zone I 안 혈관의 확장과 구불거림", "정상 → pre-plus → plus의 연속선"], LAMBER, AMBER)
    f.text(490, 528, "정의: ICROP3 2021. 크기 비율은 실측이 아니다.", 13, GRAY)
    f.save("A16_zones.svg")


def flow():
    f = Fig(860, 640, "선별검사에서 치료와 추적까지의 순서도")
    f.box(210, 16, 440, 58, ["출생체중 1,500 g 이하 또는 재태 30주 이하", "그보다 커도 경과가 불안정하면 포함"], LTEAL, TEAL)
    f.box(210, 104, 440, 58, ["첫 검사: 27주 이하는 PMA 31주", "28–30주는 생후 4주"], LTEAL, TEAL)
    f.box(270, 192, 320, 58, ["산동 후 안저검사", "zone · stage · plus를 적는다"], LAMBER, AMBER)
    f.box(20, 296, 250, 84, ["Type 2보다 가벼운 ROP", "또는 미성숙 혈관", "→ 1–3주 간격 검사"], LTEAL, TEAL)
    f.box(305, 296, 250, 84, ["Type 2", "zone I stage 1–2, plus 없음", "zone II stage 3, plus 없음"], LPURPLE, PURPLE)
    f.box(590, 296, 250, 84, ["Type 1", "zone I + plus · zone I stage 3", "zone II stage 2–3 + plus"], LRED, RED)
    f.box(305, 424, 250, 58, ["촘촘히 다시 검사", "Type 1이 되면 치료"], LPURPLE, PURPLE)
    f.box(590, 424, 250, 58, ["72시간 안에 치료", "레이저 또는 항VEGF"], LRED, RED)
    f.box(590, 526, 250, 84, ["3–7일 뒤 다시 본다", "항VEGF는 재활성화를", "PMA 65주 이상까지 확인"], LRED, RED)
    f.box(20, 526, 535, 84, ["급성기 검사를 끝내는 때", "혈관화 완성 · zone III 도달(이전 zone I·II ROP 없음)", "PMA 45주에 zone II stage 3 · zone I ROP 이상 없음"], LTEAL, TEAL)
    f.arrow([(430, 74), (430, 104)])
    f.arrow([(430, 162), (430, 192)])
    f.arrow([(430, 250), (430, 296)])
    f.arrow([(270, 221), (145, 221), (145, 296)])
    f.arrow([(590, 221), (715, 221), (715, 296)])
    f.arrow([(430, 380), (430, 424)], PURPLE)
    f.arrow([(555, 453), (590, 453)], RED)
    f.arrow([(715, 380), (715, 424)], RED)
    f.arrow([(715, 482), (715, 526)], RED)
    f.arrow([(145, 380), (145, 526)], TEAL)
    f.text(20, 632, "근거: AAP 2018, ETROP 2003. 검사를 끝내는 기준은 항VEGF를 쓰지 않은 눈에 적용한다.", 12.5, GRAY)
    f.save("A16_flow.svg")


zones()
flow()
