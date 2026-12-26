from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def loop():
    f = Fig(860, 560, "반복되는 상피 손상에서 근섬유모세포 활성과 기질 경직으로 이어지는 고리")
    f.text(430, 32, "섬유화가 이어지는 고리 (모식도)", 18, GRAY, "middle", True)
    f.box(30, 60, 230, 74, ["소인", "나이, MUC5B, 텔로미어"], LAMBER, AMBER)
    f.box(315, 60, 230, 74, ["반복되는 상피 손상", "AT2가 회복하지 못함"], LRED, RED)
    f.box(600, 60, 230, 74, ["모집된 대식세포", "단핵구 유래, SPP1 높음"], LPURPLE, PURPLE)
    f.arrow([(260, 97), (311, 97)], GRAY, 2)
    f.arrow([(545, 97), (596, 97)], GRAY, 2)
    f.box(315, 180, 230, 74, ["이행 상태와 노화", "KRT8, KRT17, p53"], LRED, RED)
    f.arrow([(430, 134), (430, 176)], RED, 2)
    f.box(315, 300, 230, 74, ["TGF-β 활성화", "αvβ6가 LAP에 결합"], LBLUE, BLUE)
    f.arrow([(430, 254), (430, 296)], RED, 2)
    f.box(315, 440, 230, 74, ["근섬유모세포", "CTHRC1, 콜라겐"], LTEAL, TEAL)
    f.arrow([(430, 374), (430, 436)], BLUE, 2)
    f.arrow([(715, 134), (715, 477), (549, 477)], PURPLE, 2)
    f.text(727, 300, "성장인자,", 14, PURPLE, "start")
    f.text(727, 320, "기질 신호", 14, PURPLE, "start")
    f.box(30, 440, 200, 74, ["기질 침착과 경직", "구조가 바뀐다"], LTEAL, TEAL)
    f.arrow([(315, 492), (234, 492)], TEAL, 2)
    f.box(30, 300, 200, 74, ["YAP/TAZ 핵 이동", "단단한 기질에서"], LBLUE, BLUE)
    f.arrow([(130, 440), (130, 378)], TEAL, 2)
    f.arrow([(230, 350), (272, 350), (272, 460), (311, 460)], BLUE, 2)
    f.text(130, 268, "손상이 끝나도 도는 부분", 14, BLUE, "middle", True)
    f.text(430, 543, "각 단계의 인과 근거는 대부분 마우스와 배양 세포에서 나왔다", 14, GRAY, "middle")
    f.save("B10_loop.svg")


def dx():
    f = Fig(860, 560, "HRCT 네 범주에서 다학제 논의를 거쳐 IPF 진단에 이르는 흐름")
    f.text(430, 32, "IPF가 의심될 때 (2022 지침을 간추린 그림)", 18, GRAY, "middle", True)
    f.box(230, 54, 400, 70, ["원인 모를 양측 섬유화", "바닥 수포음, 대개 60세 초과"], LAMBER, AMBER)
    f.arrow([(430, 124), (430, 152)], GRAY, 2)
    f.box(230, 156, 400, 70, ["알려진 원인 찾기", "노출, 약물, 결합조직질환"], LAMBER, AMBER)
    xs = [20, 230, 440, 650]
    rows = [(["UIP", "벌집 있음, >90%"], LTEAL, TEAL),
            (["probable UIP", "벌집 없음, 70–89%"], LTEAL, TEAL),
            (["indeterminate", "미만성, 51–69%"], LPURPLE, PURPLE),
            (["다른 진단 시사", "≤50%"], LRED, RED)]
    f.parts.append(f'<path d="M430 226 V250 M115 250 H745" fill="none" stroke="{GRAY}" stroke-width="2"/>')
    for x, (t, fi, st) in zip(xs, rows):
        f.arrow([(x + 95, 250), (x + 95, 280)], GRAY, 2)
        f.box(x, 284, 190, 74, [s.replace(">", "&gt;") for s in t], fi, st)
    for x, c in zip(xs, (TEAL, TEAL, PURPLE, RED)):
        f.arrow([(x + 95, 358), (x + 95, 400)], c, 2)
    f.box(20, 404, 820, 66, ["다학제 논의(MDD)", "probable UIP도 임상이 맞으면 조직검사 없이 IPF로 진단할 수 있다"], LBLUE, BLUE)
    f.arrow([(220, 470), (220, 496)], TEAL, 2)
    f.arrow([(640, 470), (640, 496)], PURPLE, 2)
    f.box(40, 500, 360, 46, ["IPF 진단, 3–6개월마다 추적"], LTEAL, TEAL)
    f.box(460, 500, 360, 46, ["불확실하면 생검을 논의"], LPURPLE, PURPLE)
    f.save("B10_dx.svg")


loop()
dx()
