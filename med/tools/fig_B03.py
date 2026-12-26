"""B03 그림: 중간엽 세포의 세 축과 근섬유모세포의 일생, 탄성섬유의 조립과 TGF-β의 저장."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

PLAIN = "#f4f6f8"


def cell_map():
    f = Fig(860, 560, "폐 중간엽 세포의 세 축과 폐포 근섬유모세포의 시간표")
    f.text(430, 28, "마우스 폐 중간엽 세포의 세 축", 17, GRAY, "middle", True)
    cols = [(30, "혈관 축", LRED, RED, ["혈관평활근세포", "큰 혈관의 벽"], ["주피세포", "모세혈관의 벽"]),
            (305, "상피 축", LBLUE, BLUE, ["관 근섬유모세포(DMF)", "폐포관, 계속 남는다"],
             ["폐포 근섬유모세포(AMF)", "폐포 입구, 일하고 사라진다"]),
            (580, "간질 축", LTEAL, TEAL, ["다발 섬유모세포", "기도와 혈관 둘레"],
             ["폐포 섬유모세포", "AT2 옆, Wnt2"])]
    for x, name, fill, st, a, b in cols:
        f.text(x + 125, 62, name, 16, st, "middle", True)
        f.box(x, 76, 250, 66, a, fill, st)
        f.box(x, 156, 250, 66, b, fill, st)
    f.text(430, 252, "상피 축에는 기도평활근세포도 있다", 14, GRAY, "middle")

    f.text(430, 296, "폐포 근섬유모세포의 수(마우스, 모식도)", 17, GRAY, "middle", True)
    # 시간축: P0=100, P30=760 -> 22px/일
    x = lambda d: 100 + 22 * d
    base = 480
    f.parts.append(f'<path d="M {x(2)} {base} C {x(4)} {base}, {x(4.5)} 340, {x(7)} 340 '
                   f'C {x(11)} 340, {x(12)} {base - 25}, {x(18)} {base - 12} C {x(22)} {base - 5}, {x(26)} {base - 2}, {x(30)} {base} Z" '
                   f'fill="{LBLUE}" stroke="{BLUE}" stroke-width="2.5"/>')
    f.arrow([(80, base), (800, base)], GRAY, 2)
    for d in (0, 3, 7, 10, 15, 30):
        f.parts.append(f'<path d="M {x(d)} {base} v 7" stroke="{GRAY}" stroke-width="2"/>')
        f.text(x(d), base + 25, f"P{d}", 14, GRAY, "middle")
    f.text(x(7), 330, "가장 많다", 14, BLUE, "middle", True)
    f.text(x(12), 372, "P10–15 세포자멸사 증가", 14, RED, "start", True)
    f.text(x(30), base - 16, "거의 없다", 14, BLUE, "middle", True)
    f.text(430, 540, "P는 출생 뒤 날수다. 높이는 측정값이 아니다.", 14, GRAY, "middle")
    f.save("B03_map.svg")


def elastin():
    f = Fig(860, 560, "탄성섬유의 조립 단계와 잠복 TGF-β의 저장과 활성화")
    f.text(430, 28, "탄성섬유의 조립(모식도)", 17, GRAY, "middle", True)
    y, h = 48, 90
    f.box(20, y, 180, h, ["1. Tropoelastin", "세포가 내보낸다", "아직 녹는다"], PLAIN, GRAY)
    f.box(235, y, 180, h, ["2. Fibrillin", "미세섬유 틀에", "모인다"], LTEAL, TEAL)
    f.box(450, y, 180, h, ["3. Fibulin-4, -5", "틀과 세포에", "이어 준다"], LBLUE, BLUE)
    f.box(665, y, 180, h, ["4. LOX, LOXL1", "교차결합", "(desmosine)"], LPURPLE, PURPLE)
    for a in (200, 415, 630):
        f.arrow([(a + 4, y + 45), (a + 31, y + 45)], GRAY, 2.5)
    f.arrow([(755, 142), (755, 178)], PURPLE, 2.5)
    f.box(595, 182, 250, 66, ["5. 녹지 않는 탄성섬유", "폐포 입구를 두르는 고리"], LPURPLE, PURPLE)
    f.box(235, 182, 290, 66, ["소변 desmosine", "elastin이 부서졌다는 표지"], LRED, RED)
    f.arrow([(591, 215), (530, 215)], RED, 2.5)
    f.text(560, 204, "elastase", 13, RED, "middle")

    f.parts.append(f'<path d="M 20 278 H 840" stroke="{GRAY}" stroke-width="1" stroke-dasharray="5 5"/>')
    f.text(430, 308, "TGF-β: 기질에 저장했다가 켠다(모식도)", 17, GRAY, "middle", True)
    f.box(20, 330, 230, 90, ["잠복 TGF-β", "LAP에 싸여 있다", "LTBP가 기질에 붙인다"], LTEAL, TEAL)
    f.box(315, 330, 230, 90, ["Integrin이 당긴다", "상피 αvβ6", "수축하는 근섬유모세포"], LAMBER, AMBER)
    f.box(610, 330, 230, 90, ["활성 TGF-β", "Smad2/3 인산화", "콜라겐, α-SMA"], LRED, RED)
    f.arrow([(254, 375), (311, 375)], GRAY, 2.5)
    f.arrow([(549, 375), (606, 375)], GRAY, 2.5)
    f.box(90, 458, 310, 66, ["너무 적으면(Smad3 결손)", "폐포화 지연, 폐기종"], PLAIN, GRAY)
    f.box(460, 458, 310, 66, ["너무 많으면(활성 TGF-β1 전달)", "섬유화, 넓은 공기 공간"], PLAIN, GRAY)
    f.text(430, 446, "신호의 양과 결과(마우스, 쥐)", 14, GRAY, "middle", True)
    f.save("B03_elastin.svg")


cell_map()
elastin()
