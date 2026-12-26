from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def type2():
    f = Fig(860, 560, "기도 상피의 경보 물질에서 Th2와 ILC2를 거쳐 IL-4, IL-5, IL-13에 이르는 경로와 약의 표적")
    f.text(430, 30, "2형 염증의 경로와 약의 표적 (모식도)", 18, GRAY, "middle", True)
    f.box(20, 60, 230, 66, ["기도 상피", "알레르겐, 바이러스"], LAMBER, AMBER)
    f.box(315, 60, 230, 66, ["TSLP, IL-33, IL-25", "상피가 내는 경보 물질"], LAMBER, AMBER)
    f.arrow([(250, 93), (311, 93)], GRAY, 2)
    f.box(610, 60, 230, 66, ["Tezepelumab", "TSLP를 막는다"], LRED, RED)
    f.arrow([(610, 93), (549, 93)], RED, 2)
    f.box(100, 170, 230, 56, ["수지상세포", "림프절로 간다"], LBLUE, BLUE)
    f.box(100, 270, 230, 56, ["Th2", "항원 수용체로 켜진다"], LBLUE, BLUE)
    f.box(530, 220, 230, 66, ["ILC2", "항원 수용체가 없다"], LPURPLE, PURPLE)
    f.arrow([(370, 126), (370, 148), (215, 148), (215, 166)], BLUE, 2)
    f.arrow([(490, 126), (490, 148), (645, 148), (645, 216)], PURPLE, 2)
    f.arrow([(215, 226), (215, 266)], BLUE, 2)
    f.parts.append(f'<path d="M215 326 V350 M645 286 V350 M145 350 H715" fill="none" stroke="{GRAY}" stroke-width="2"/>')
    for x, a, b in ((30, "IL-4", "항체 종류 바꿈, IgE"), (315, "IL-13", "점액 증가, 장벽 약화"), (600, "IL-5", "호산구 분화와 모집")):
        f.box(x, 376, 230, 60, [a, b], LTEAL, TEAL)
    for x in (145, 430, 715):
        f.arrow([(x, 350), (x, 372)], GRAY, 2)
    f.box(140, 474, 300, 50, ["Dupilumab", "IL-4와 IL-13의 공통 수용체를 막는다"], LRED, RED, 14)
    f.box(600, 474, 230, 50, ["Mepolizumab", "IL-5를 막는다"], LRED, RED, 14)
    f.arrow([(200, 474), (200, 440)], RED, 2)
    f.arrow([(380, 474), (380, 440)], RED, 2)
    f.arrow([(715, 474), (715, 440)], RED, 2)
    f.text(430, 548, "ILC2는 주로 IL-5와 IL-13을 만든다. 빨간 상자는 약이다.", 14, GRAY, "middle")
    f.save("B11_type2.svg")


def traj():
    f = Fig(860, 560, "나이에 따른 FEV1의 세 궤적: 정상, 정점이 낮은 길, 빨리 떨어지는 길")
    f.text(430, 32, "FEV1의 일생 궤적 (모식도, 실측 곡선이 아니다)", 18, GRAY, "middle", True)
    f.arrow([(90, 480), (90, 60)], GRAY, 2)
    f.arrow([(90, 480), (790, 480)], GRAY, 2)
    f.text(100, 72, "FEV1", 15, GRAY, "start", True)
    f.text(435, 526, "나이(세)", 15, GRAY, "middle", True)
    for a in (0, 25, 40, 60, 80):
        x = 90 + a * 8
        f.text(x, 502, str(a), 14, GRAY, "middle")
        f.parts.append(f'<path d="M{x} 480 V486" stroke="{GRAY}" stroke-width="1.5"/>')
    for d, c in (("M90 455 C160 400 220 130 290 120 C380 122 560 180 730 235", TEAL),
                 ("M90 455 C160 420 220 235 290 225 C380 227 560 290 730 365", BLUE),
                 ("M290 120 C370 124 520 260 730 430", RED)):
        f.parts.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.5"/>')
    f.text(742, 240, "정상", 15, TEAL, "start", True)
    f.text(290, 104, "20대 정점", 14, GRAY, "middle")
    f.box(560, 60, 280, 62, ["빨리 떨어지는 길 (빨강)", "정상 정점, 1년에 53 mL 감소"], LRED, RED)
    f.box(270, 392, 280, 62, ["정점이 낮은 길 (파랑)", "낮은 정점, 1년에 27 mL 감소"], LBLUE, BLUE)
    f.text(430, 550, "감소량은 COPD가 된 두 집단의 평균이다(Lange 2015).", 14, GRAY, "middle")
    f.save("B11_traj.svg")


type2()
traj()
