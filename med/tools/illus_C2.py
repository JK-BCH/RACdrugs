"""C부 삽화(C01–C07). 도구는 illus.py."""
from illus import *  # noqa: F403
from illus_A2 import BP, RP, PP
from illus_B2 import cell, nuc, dot, fibres, rbcs, septum, ENDO, PST

MST = "#7a2d22"


def ends(f, *pts):
    """갈래 끝의 둥근 폐포."""
    for x, y in pts:
        f.raw(f'<circle cx="{x}" cy="{y}" r="7" fill="#dff1fb" stroke="{PST}" stroke-width="1.6"/>')


def c01():
    f = Il(860, 640, "백혈구가 혈관에서 조직으로 나가는 순서")
    f.lab(20, 32, "호중구가 혈관에서 조직으로 나가는 다섯 단계", 18)
    f.raw('<rect x="20" y="48" width="820" height="212" fill="#fbd9d4"/><rect x="20" y="260" width="820" height="200" fill="#fdf3e4"/><rect x="20" y="284" width="820" height="6" fill="#c9a15a"/>')
    fibres(f, 30, 330, 780, 116, 30, 6)
    for i in range(10):
        x = 20 + i * 82
        w = 80 if i != 8 else 66
        if i == 9:
            x, w = 774, 66
        cell(f, f"M{x} 262Q{x + w / 2} 250 {x + w} 262V280H{x}Z", ENDO, MST, 1.3)
        nuc(f, x + w / 2, 268, 15, 5)
    rbcs(f, [(60, 86), (150, 70), (246, 92), (330, 72), (446, 90), (560, 72), (660, 96), (760, 74)], 28)
    f.arrow([(40, 122), (120, 122)], RED, 4)
    f.lab(130, 127, "혈류", 14, RED, halo="#fbd9d4")
    # selectin
    for x in range(40, 330, 24):
        f.raw(f'<path d="M{x} 258v-13" stroke="{BLUE}" stroke-width="3"/><circle cx="{x}" cy="243" r="4" fill="{BLUE}"/>')
    # integrin 결합
    for x in range(404, 600, 18):
        f.raw(f'<path d="M{x} 258v-10m-5 -7l5 7l5 -7" fill="none" stroke="{PURPLE}" stroke-width="3"/>')
    for x, y, r in ((86, 202, 0), (170, 206, 60), (262, 208, 120)):
        f.art("neutrophil-granulocyte", x - 34, y - 34, 68, 68, 1, r)
    f.flow("M112 172Q128 160 146 172", BLUE, 3)
    f.flow("M196 174Q214 162 234 174", BLUE, 3)
    f.art("neutrophil-granulocyte", 398, 176, 72, 72)
    f.art("neutrophil-granulocyte", 520, 190, 104, 58, stretch=True)
    f.flow("M628 226H662", PURPLE, 3)
    # 통과 중
    f.raw('<path d="M752 218C776 218 790 234 776 250C768 260 772 276 780 292C792 314 776 334 752 332C730 330 720 312 736 292C746 278 746 262 738 250C726 234 732 218 752 218Z" fill="#f6d3dd" stroke="#a7607a" stroke-width="2"/>')
    for x, y in ((752, 236), (757, 268), (750, 304), (764, 314)):
        f.raw(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="8" fill="#7b2347"/>')
    f.flow("M730 340C700 366 664 376 628 380", TEAL, 4)
    f.art("neutrophil-granulocyte", 552, 350, 68, 68)
    for i, (x, y) in enumerate(((470, 392), (446, 372), (430, 410), (408, 384), (380, 402), (494, 368), (396, 424), (352, 380))):
        dot(f, x, y, 5, AMBER)
    for x, y, r in ((300, 392, 0), (268, 416, 40), (322, 424, 80), (256, 380, 20)):
        f.art("bacterium", x - 26, y - 14, 52, 28, 1, r)
    f.lab(290, 356, "세균", 14, GRAY, "middle")
    f.lab(420, 352, "화학유인물질", 14, AMBER, "middle")
    f.lab(34, 316, "내피", 14, MST)
    f.lead(60, 302, 70, 272)
    f.lab(100, 316, "기저막", 14, AMBER)
    f.lead(124, 302, 134, 288)
    for x, y, n, c in ((170, 152, 1, BLUE), (340, 170, 2, AMBER), (434, 156, 3, PURPLE), (572, 166, 4, PURPLE), (806, 226, 5, TEAL)):
        f.badge(x, y, n, c)
    for i, (n, t, s, c) in enumerate(((1, "구르기", "selectin이 잠깐씩 붙잡는다", BLUE), (2, "활성화", "chemokine이 신호를 준다", AMBER), (3, "단단한 부착", "integrin이 맡는다", PURPLE), (4, "기어가기", "나갈 자리로 간다", PURPLE), (5, "통과", "세포 사이 또는 세포 속", TEAL))):
        x = 20 + i * 165
        f.raw(f'<rect x="{x}" y="476" width="158" height="62" rx="9" fill="#fff" stroke="{c}" stroke-width="2"/>')
        f.lab(x + 79, 500, f"{n}. {t}", 15, c, "middle")
        f.lab(x + 79, 523, s, 12, INK, "middle", False)
    f.lab(430, 568, "혈관이 넓어지면 붉고 뜨겁다. 단백질이 든 액체가 새면 붓는다.", 14.5, INK, "middle")
    foot(f, 598, "모식도. 파란 막대는 내피의 selectin, 보라색은 부착에 쓰이는 짝이다. 크기 비율은 실제와 다르다.", "혈관벽과 통과하는 세포는 직접 그렸다.")
    f.out("C01_illus.svg")


def c02_lobes():
    f = Il(860, 560, "폐의 엽과 기도, 동맥, 정맥의 자리")
    f.lab(20, 32, "A. 엽: 오른쪽 셋, 왼쪽 둘", 18)
    # 앞에서 본 폐. 화면 왼쪽이 몸의 오른쪽
    R = "M176 84C130 90 84 160 62 250C44 326 40 396 52 424C92 414 150 402 196 414C204 360 206 300 202 240C200 180 204 110 176 84Z"
    L = "M284 84C330 90 376 160 398 250C416 326 420 396 408 424C370 414 330 404 290 414C300 384 288 366 270 350C254 334 262 300 262 262C260 180 256 110 284 84Z"
    f.raw(f'<clipPath id="cr"><path d="{R}"/></clipPath><clipPath id="cl"><path d="{L}"/></clipPath>')
    f.raw(f'<g clip-path="url(#cr)"><rect x="30" y="70" width="190" height="370" fill="#f4b8b4"/><path d="M30 250C90 262 150 256 220 240V440H30Z" fill="#f7d9a0"/><path d="M52 240C80 300 108 372 128 440H30V240Z" fill="#a9cfe8"/>'
          f'<path d="M60 257C110 260 180 250 220 240M52 240C80 300 108 372 128 440" fill="none" stroke="#7a3b42" stroke-width="3"/></g><path d="{R}" fill="none" stroke="#7a3b42" stroke-width="3"/>')
    f.raw(f'<g clip-path="url(#cl)"><rect x="240" y="70" width="190" height="370" fill="#f4b8b4"/><path d="M430 210C400 290 350 370 316 440H430Z" fill="#a9cfe8"/><path d="M430 210C400 290 350 370 316 440" fill="none" stroke="#7a3b42" stroke-width="3"/></g><path d="{L}" fill="none" stroke="#7a3b42" stroke-width="3"/>')
    air = (("M230 60V170M230 170C214 190 190 200 164 214M230 170C250 192 276 204 300 216", 15), ("M178 206C160 180 146 160 138 140M176 212C160 240 160 300 164 330M168 222C140 270 116 320 96 370M288 210C310 180 322 160 326 136M296 214C330 260 350 310 368 370", 8))
    for c, e in (("#5f7480", 2.4), ("#e6f1f6", 0)):
        for d, w in air:
            f.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w + e}" stroke-linecap="round" stroke-linejoin="round"/>')
    for x, y, t, c in ((112, 176, "상엽", RED), (180, 372, "중엽", AMBER), (78, 340, "하엽", BLUE), (344, 188, "상엽", RED), (384, 392, "하엽", BLUE)):
        f.lab(x, y, t, 15, c, "middle")
    f.lab(110, 452, "오른쪽 폐", 15, INK, "middle")
    f.lab(350, 452, "왼쪽 폐", 15, INK, "middle")
    f.sub(230, 476, "화면 왼쪽이 몸의 오른쪽이다. 구역은 한쪽에 10개씩으로 센다", "middle", 13)
    f.lab(246, 74, "기관", 14, "#5f7480")
    f.raw('<path d="M446 44V500" stroke="#bbb"/>')
    f.lab(464, 32, "B. 동맥은 기도 옆, 정맥은 경계", 18)
    for x in (470, 658):
        f.raw(f'<rect x="{x}" y="60" width="180" height="340" rx="14" fill="#fdf1ef" stroke="#d9aab3" stroke-width="2"/>')
        m = x + 84
        f.tube(f"M{m} 74V150", "#e6f1f6", "#fff", 24)
        for s in (-1, 1):
            f.tube(f"M{m} 156C{m} 196 {m + s * 28} 214 {m + s * 38} 270", "#e6f1f6", "#fff", 14)
            f.tube(f"M{m + s * 38} 270C{m + s * 40} 296 {m + s * 34} 312 {m + s * 36} 330", "#e6f1f6", "#fff", 8)
            f.tube(f"M{m + 25} 160C{m + 25} 196 {m + s * 28 + 15} 214 {m + s * 38 + 15} 270", BP, "#c4dcee", 9)
            f.tube(f"M{m + s * 38 + 15} 270C{m + s * 40 + 14} 296 {m + s * 34 + 14} 312 {m + s * 36 + 12} 326", BP, "#c4dcee", 5)
            c, e = m + s * 36, 346
            ends(f, *((c + 13 * math.cos(k * P / 3), e + 13 * math.sin(k * P / 3)) for k in range(6)), (c, e))
        f.tube(f"M{m + 25} 74V160", BP, "#c4dcee", 15)
    f.tube("M654 392V68", RP, "#f7a99b", 13)
    f.tube("M476 392V68", RP, "#f7a99b", 9)
    f.tube("M834 392V68", RP, "#f7a99b", 9)
    for a, b in ((604, 1), (704, -1)):
        f.tube(f"M{a} 374Q{a + b * 24} 392 654 {388}", RP, "#f7a99b", 5)
    f.lab(526, 120, "기도", 14, "#5f7480", "end")
    f.lab(598, 120, "폐동맥", 14, BLUE)
    f.lab(664, 248, "폐정맥", 14, RED)
    f.lab(654, 424, "정맥은 이웃한 두 단위 사이를 달린다", 14.5, RED, "middle")
    f.box(464, 440, 376, 60, ["조직 사진에서", "기도 옆 혈관은 대개 동맥, 떨어진 혈관은 대개 정맥"], LBLUE, BLUE, 13.5)
    foot(f, 526, "모식도. 파랑은 산소가 적은 피, 빨강은 산소가 많은 피다. 기도 옆에는 가는 기관지동맥도 있다(그리지 않았다).")
    f.out("C02_lobes_illus.svg")


def c02():
    f = Il(860, 560, "폐포벽의 층과 산소가 지나는 길")
    f.lab(20, 32, "산소는 다섯 층을 지나 적혈구에 닿는다", 18)
    septum(f, 46)
    f.flow("M390 62V170", BLUE, 5)
    f.lab(376, 80, "O2", 16, BLUE, "end")
    f.lab(34, 72, "폐포 공기", 15, BLUE)
    f.lab(34, 412, "이웃 폐포", 15, BLUE)
    for i, (y, t, c, x2, y2) in enumerate(((66, "액체층과 surfactant", BLUE, 566, 103), (92, "AT1의 얇은 세포질", PST, 556, 114), (118, "기저막", AMBER, 566, 123), (144, "모세혈관 내피", "#a63a2a", 516, 143), (170, "혈장", GRAY, 516, 170), (196, "적혈구", RED, 498, 206))):
        f.lead(596, y - 5, x2, y2)
        f.badge(612, y - 5, i + 1, c)
        f.lab(630, y, t, 15, c)
    f.lab(596, 236, "위: 얇은 쪽", 15.5, RED)
    f.sub(596, 256, "두 기저막이 하나로 합쳐졌다")
    f.sub(596, 275, "장벽의 약 절반")
    f.lab(596, 310, "아래: 두꺼운 쪽", 15.5, TEAL)
    f.sub(596, 330, "섬유와 섬유모세포가 든 간질")
    f.lead(594, 325, 470, 318)
    f.art("macrophage", 120, 372, 48, 48)
    f.lead(596, 392, 146, 398)
    f.lab(600, 397, "폐포대식세포", 14.5, "#4a7338")
    f.sub(600, 416, "벽 속이 아니라 폐포 표면에 있다")
    f.box(20, 440, 400, 62, ["조직 장벽 약 0.6 µm", "혈장을 지나 적혈구까지 약 1.1 µm(조화평균)"], LBLUE, BLUE, 14)
    f.box(440, 440, 400, 62, ["간질이 두꺼워지면", "산소가 가는 길이 길어지고 폐가 뻣뻣해진다"], LTEAL, TEAL, 14)
    foot(f, 528, "모식도. 층을 구분하려고 벽을 실제보다 훨씬 두껍게 그렸다. 조직 사진이 아니다.", "적혈구와 대식세포만 가져왔고 나머지는 직접 그렸다.")
    f.out("C02_illus.svg")


def c03():
    f = Il(860, 640, "심장의 방과 피의 길, 그리고 전도계")
    f.lab(20, 32, "A. 피의 길", 18)
    f.lab(450, 32, "B. 전도계", 18)
    f.raw('<path d="M436 44V560" stroke="#bbb"/>')
    g = put(f, "heart-chambers-visible", 60, 56, 316)
    p = lambda a, b: "%.0f %.0f" % g(a, b)
    f.flow(f"M{p(20, 6)}V{g(0, 40)[1]:.0f}", BLUE, 5)
    f.flow(f"M{p(20, 97)}V{g(0, 66)[1]:.0f}", BLUE, 5)
    f.flow(f"M{p(26, 57)}Q{p(33, 60)} {p(37, 69)}", BLUE, 5)
    f.flow(f"M{p(44, 62)}C{p(47, 50)} {p(50, 38)} {p(60, 25)}", BLUE, 5)
    f.flow(f"M{p(97, 39)}H{g(80, 0)[0]:.0f}", RED, 5)
    f.flow(f"M{p(71, 49)}V{g(0, 62)[1]:.0f}", RED, 5)
    f.flow(f"M{p(66, 68)}C{p(58, 54)} {p(46, 40)} {p(37, 16)}", RED, 5)
    for a, b, t in ((13, 52, "RA"), (43, 76, "RV"), (62, 42, "LA"), (76, 73, "LV")):
        x, y = g(a, b)
        f.lab(round(x), round(y), t, 16, INK, "middle")
    for a, b, n, c in ((8, 28, 1, BLUE), (31, 51, 2, BLUE), (62, 16, 3, BLUE), (95, 32, 4, RED), (80, 54, 5, RED), (30, 12, 6, RED)):
        x, y = g(a, b)
        f.badge(round(x), round(y), n, c)
    for i, (n, t, c) in enumerate(((1, "상·하대정맥 → 우심방(RA)", BLUE), (2, "삼첨판 → 우심실(RV)", BLUE), (3, "폐동맥판 → 폐동맥 → 폐", BLUE), (4, "폐정맥 4개 → 좌심방(LA)", RED), (5, "승모판 → 좌심실(LV)", RED), (6, "대동맥판 → 대동맥 → 온몸", RED))):
        x, y = 34 + (i // 3) * 206, 500 + (i % 3) * 28
        f.badge(x, y - 5, n, c)
        f.lab(x + 18, y, t, 13.5, INK)
    h = put(f, "heart-conduction-2", 470, 56, 316)
    for a, b, n, tx, ty in ((20, 46, 1, 462, 232), (32, 55, 2, 462, 306), (45, 63, 3, 500, 440), (87, 70, 4, 838, 440)):
        x, y = h(a, b)
        f.lead(tx, ty, round(x), round(y))
        f.badge(tx, ty, n, AMBER)
    for i, (t, s) in enumerate((("1 동결절", "정상 박동원"), ("2 방실결절", "2–10 cm/s로 느리다(토끼)"), ("3 히스다발, 두 갈래", "약 150 cm/s"), ("4 Purkinje 섬유", "심실을 거의 함께 켠다"))):
        y = 486 + i * 24
        f.lab(462, y, t, 14.5, AMBER)
        f.lab(630, y, s, 13.5, INK, "start", False)
    f.lab(462, 582, "심방근은 약 80 cm/s. PR 간격은 사람에서 120–200 ms다", 13.5, INK, "start", False)
    foot(f, 608, "모식도. 화면 왼쪽이 몸의 오른쪽이다. 정상에서 심방과 심실을 잇는 전기 통로는 히스다발뿐이다. 속도에는 동물 자료가 섞였다.", "번호와 화살표는 직접 얹었다.")
    f.out("C03_illus.svg")


def c04():
    f = Il(860, 600, "들숨과 날숨에서 횡격막과 압력의 변화")
    f.lab(20, 32, "조용한 호흡: 들숨은 근육이, 날숨은 탄성반동이 한다", 18)
    for x, t, c, dia, w, s in ((20, "들숨", BLUE, 432, 1.07, 1), (440, "날숨", TEAL, 396, 1.0, 0)):
        m = x + 200
        f.raw(f'<rect x="{x}" y="48" width="400" height="430" rx="12" fill="#fff" stroke="{c}" stroke-width="2"/>')
        f.lab(x + 20, 78, t, 19, c)
        q = 128 * w
        low = dia + 26
        f.raw(f'<path d="M{m - 30} 122C{m - 90} 130 {m - q:.0f} 190 {m - q:.0f} 280V{low}C{m - 84} {dia - 34 + s * 14} {m - 34} {dia - 22 + s * 14} {m} {dia - 6}C{m + 34} {dia - 22 + s * 14} {m + 84} {dia - 34 + s * 14} {m + q:.0f} {low}V280C{m + q:.0f} 190 {m + 90} 130 {m + 30} 122Z" fill="#fbe3dc" stroke="#c98f80" stroke-width="7"/>')
        for i in range(6):   # 갈비뼈 단면
            y = 168 + i * 40
            e = q * math.sqrt(max(0, 1 - ((280 - y) / 162) ** 2)) if y < 280 else q
            for k in (-1, 1):
                f.raw(f'<ellipse cx="{m + k * (e + 13):.0f}" cy="{y}" rx="11" ry="8" fill="#f3ead2" stroke="#8a7a55" stroke-width="1.6"/>')
        f.raw(f'<path d="M{m - q:.0f} {low}C{m - 84} {dia - 34 + s * 14} {m - 34} {dia - 22 + s * 14} {m} {dia - 6}C{m + 34} {dia - 22 + s * 14} {m + 84} {dia - 34 + s * 14} {m + q:.0f} {low}" fill="none" stroke="#b5483c" stroke-width="10" stroke-linecap="round"/>')
        b = dia - 34 + s * 6
        for k in (-1, 1):
            a = q - 16
            f.raw(f'<path d="M{m + k * 26} 150C{m + k * 70} 142 {m + k * a:.0f} 200 {m + k * a:.0f} 286V{b + 18}C{m + k * 90} {b - 14} {m + k * 50} {b - 12} {m + k * 22} {b}C{m + k * 16} 300 {m + k * 20} 200 {m + k * 26} 150Z" fill="#f3b3b0" stroke="#8a4a4e" stroke-width="2.4"/>')
        d = f"M{m} 66V176M{m} 176C{m - 16} 196 {m - 40} 204 {m - 58} 232M{m} 176C{m + 16} 196 {m + 40} 204 {m + 58} 232"
        f.raw(f'<path d="{d}" fill="none" stroke="#5f7480" stroke-width="18" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#e6f1f6" stroke-width="14" stroke-linecap="round"/>')
        for k in (-1, 1):
            f.raw(f'<circle cx="{m + k * 70}" cy="270" r="{30 if s else 23}" fill="#eaf5fc" stroke="{PST}" stroke-width="4"/>')
        f.flow(f"M{m} 88V152" if s else f"M{m} 152V88", c, 5)
        for k in (-1, 1):
            if s:
                f.flow(f"M{m + k * 66} 384V424", "#a63a2a" if False else RED, 5)
                f.flow(f"M{m + k * 104} 330H{m + k * 126}", BLUE, 4)
            else:
                f.flow(f"M{m + k * 66} 424V388", GRAY, 5)
                f.flow(f"M{m + k * 108} 330H{m + k * 84}", TEAL, 4)
        f.lab(m, 462, "횡격막이 수축해 내려간다" if s else "횡격막이 이완해 올라간다", 15, RED if s else GRAY, "middle")
        f.lab(x + 382, 78, "공기가 들어온다" if s else "공기가 나간다", 15, c, "end")
        f.lab(m, 346, "폐가 펴진다" if s else "폐가 줄어든다", 15, INK, "middle")
        f.lab(m - 70, 275, "−" if s else "+", 20, c, "middle", halo="#eaf5fc")
        f.lab(m + 70, 275, "−" if s else "+", 20, c, "middle", halo="#eaf5fc")
    f.box(20, 490, 400, 60, ["폐포압이 대기압보다 낮다", "흉막압이 더 내려가 폐를 편다"], LBLUE, BLUE, 14)
    f.box(440, 490, 400, 60, ["폐포압이 대기압보다 높다", "늘어난 폐와 흉벽이 제자리로 돌아간다"], LTEAL, TEAL, 14)
    foot(f, 568, "모식도. 둥근 것은 크게 그린 폐포이고 −와 +는 대기압과 견준 폐포압이다. 움직임을 과장했다. 심장은 뺐다.")
    f.out("C04_illus.svg")


def c05():
    f = Il(860, 520, "환기와 관류의 짝: 네 폐포")
    f.lab(20, 32, "폐포 네 개로 보는 V/Q", 18)
    for i, (t, v, c, s, u) in enumerate((("단락", "V/Q = 0", RED, "공기가 없다", "산소를 줘도 거의 안 오른다"), ("낮은 V/Q", "0과 정상 사이", AMBER, "공기가 덜 온다", "산소로 좋아진다"), ("정상", "약 0.8", TEAL, "공기와 피가 맞는다", ""), ("사강", "V/Q = ∞", BLUE, "피가 없다", "그 환기는 버려진다"))):
        x = 20 + i * 207
        m = x + 99
        f.raw(f'<rect x="{x}" y="48" width="199" height="380" rx="12" fill="#fff" stroke="{c}" stroke-width="2"/>')
        f.lab(m, 76, t, 18, c, "middle")
        f.lab(m, 98, v, 14.5, INK, "middle", False)
        r = (36, 52, 56, 56)[i]
        air = ("#d6cbbf", "#eef3f2", "#dff1fb", "#dff1fb")[i]
        y = 226
        f.raw(f'<path d="M{m} 116V{y - r + 8}" stroke="{PST}" stroke-width="30"/><circle cx="{m}" cy="{y}" r="{r}" fill="{air}" stroke="{PST}" stroke-width="9"/><circle cx="{m}" cy="{y}" r="{r}" fill="none" stroke="#f3b7c3" stroke-width="6"/>'
              f'<path d="M{m} 116V{y - r + 8}" stroke="#f3b7c3" stroke-width="27"/><path d="M{m} 114V{y - r + 14}" stroke="{air if i else "#eaf5fc"}" stroke-width="19"/>')
        if i == 0:
            f.raw(f'<rect x="{m - 10}" y="140" width="20" height="30" rx="5" fill="#8d7a4a"/>')
        if i == 1:
            f.raw(f'<path d="M{m - 11} 134q12 12 0 26zM{m + 11} 134q-12 12 0 26z" fill="#8d7a4a"/>')
        if i:
            f.flow(f"M{m} 116V{(0, 176, 204, 204)[i]}", BLUE, (0, 2.5, 5, 5)[i])
        # 모세혈관: 정맥피에서 동맥피로
        k = r + 17
        y0 = y + 4
        yb = y + k * 1.32
        a = f"M{x + 12} {y0}C{x + 18} {y0 + k * .8:.0f} {m - 40} {yb:.0f} {m} {yb:.0f}"
        b = f"M{m} {yb:.0f}C{m + 40} {yb:.0f} {x + 180} {y0 + k * .8:.0f} {x + 187} {y0}"
        c2 = (BP, PP, RP, "#e3e3e3")[i]
        c1 = BP if i < 3 else "#e3e3e3"
        for d, q in ((a, c1), (b, c2)):
            f.raw(f'<path d="{d}" fill="none" stroke="#333" stroke-width="20.4"/>')
        for d, q in ((a, c1), (b, c2)):
            f.raw(f'<path d="{d}" fill="none" stroke="{q}" stroke-width="18"/>')
        if i == 3:
            f.raw(f'<ellipse cx="{x + 22}" cy="{y0 + 26}" rx="10" ry="15" fill="#8f2420" stroke="#4d0f0d" stroke-width="1.5"/>')
        else:
            f.arrow([(m - 14, round(yb)), (m + 16, round(yb))], "#fff" if False else GRAY, 3)
        f.lab(m, 368, s, 15, c, "middle")
        if u:
            f.lab(m, 392, u, 13.5, INK, "middle", False)
    f.lab(434 + 99, 392, "산소가 헤모글로빈에 찬다", 13.5, INK, "middle", False)
    f.box(20, 440, 820, 34, ["저산소성 폐혈관수축(HPV): 환기가 나쁜 곳의 혈류를 줄여 좋은 곳으로 보낸다"], LPURPLE, PURPLE, 14.5)
    foot(f, 492, "모식도. 파랑은 산소가 적은 피, 빨강은 산소가 많은 피, 보라는 그 사이다. 갈색은 기도를 막은 것이다.")
    f.out("C05_illus.svg")


def tree(f, x, y, L, a, n, w, tips, spread=.52):
    """둘로 갈라지는 상피 관. tips에 끝점을 모은다."""
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    seg = [(x, y, x2, y2, w)]
    if n == 0:
        tips.append((x2, y2, a))
        return seg
    for s in (-1, 1):
        seg += tree(f, x2, y2, L * .74, a + s * spread, n - 1, w * .8, tips, spread)
    return seg


def c07():
    f = Il(860, 660, "폐 발생 다섯 단계의 모양")
    f.lab(20, 32, "관이 갈라지고, 끝이 넓어지고, 벽이 솟아 나뉜다", 18)
    names = (("배아기", "4–7주", RED), ("거짓샘기", "5–17주", AMBER), ("세관기", "16–26주", TEAL), ("낭포기", "24–38주", BLUE), ("폐포기", "36주–청년기", PURPLE))
    notes = (("좌우 폐싹", "큰 기도의 틀"), ("가지치기", "첫 약 20세대"), ("첫 공기-혈액 장벽", "AT1, AT2가 나뉜다"), ("소낭과 일차 중격", "모세혈관 두 겹"), ("이차 중격과 폐포", "모세혈관이 한 겹으로"))
    for i, ((t, w, c), nt) in enumerate(zip(names, notes)):
        x = 20 + i * 165
        f.raw(f'<rect x="{x}" y="48" width="158" height="344" rx="12" fill="#fdf3e4" stroke="{c}" stroke-width="2"/>')
        f.raw(f'<path d="M{x + 1} 108V60Q{x + 1} 49 {x + 12} 49H{x + 146}Q{x + 157} 49 {x + 157} 60V108Z" fill="#fff"/>')
        f.lab(x + 79, 74, t, 17, c, "middle")
        f.lab(x + 79, 96, w, 13.5, INK, "middle", False)
        f.lab(x + 79, 356, nt[0], 14, c, "middle", halo="#fdf3e4")
        f.lab(x + 79, 378, nt[1], 13, INK, "middle", False, halo="#fdf3e4")

    def duct(d, w, wall=7, lum="#eaf5fc"):
        return (f'<path d="{d}" fill="none" stroke="{PST}" stroke-width="{w + wall * 2 + 2}" stroke-linecap="round" stroke-linejoin="round"/>',
                f'<path d="{d}" fill="none" stroke="#f3b7c3" stroke-width="{w + wall * 2}" stroke-linecap="round" stroke-linejoin="round"/>',
                f'<path d="{d}" fill="none" stroke="{lum}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

    def paint(items):
        for k in range(3):
            for it in items:
                f.raw(it[k])
    # 1 배아기
    m = 99
    paint([duct(f"M{m} 122V226", 12), duct(f"M{m} 226C{m - 6} 250 {m - 26} 256 {m - 34} 280", 12), duct(f"M{m} 226C{m + 6} 250 {m + 24} 256 {m + 32} 276", 12), duct(f"M{m - 34} 280v22", 13), duct(f"M{m + 32} 276v22", 13)])
    # 2 거짓샘기
    m = 264
    tips = []
    seg = [(m, 118, m, 186, 10)]
    for s in (-1, 1):
        seg += tree(f, m, 186, 48, P / 2 + s * .62, 3, 8, tips, .5)
    f.raw(f'<g transform="translate({m} 118) scale(.66) translate({-m} -118)">')
    paint([duct(f"M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}", w * .7, 4) for a, b, c, d, w in seg])
    f.raw("</g>")
    for x, y in ((212, 150), (316, 150), (264, 222), (206, 262), (322, 262)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="5" fill="{RP}" stroke="{MST}"/>')
    # 3 세관기
    m = 429
    paint([duct(f"M{m} 118V166", 14, 5), duct(f"M{m} 170C{m - 10} 200 {m - 36} 214 {m - 40} 250V306", 22, 5), duct(f"M{m} 170C{m + 10} 200 {m + 36} 214 {m + 40} 250V306", 22, 5)])
    for x, y in ((m, 236), (m, 270), (m, 304), (m - 66, 214), (m + 66, 214), (m - 62, 290), (m + 62, 290), (m - 62, 250), (m + 62, 250), (m - 22, 296), (m + 22, 296), (m - 22, 262), (m + 22, 262)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="6" fill="{RP}" stroke="{MST}"/>')
    # 4 낭포기
    m = 594
    d = f"M{m - 9} 116V156C{m - 30} 160 {m - 64} 176 {m - 66} 220C{m - 68} 256 {m - 58} 300 {m - 38} 318C{m - 18} 326 {m - 10} 300 {m - 11} 250H{m + 11}C{m + 10} 300 {m + 18} 326 {m + 38} 318C{m + 58} 300 {m + 68} 256 {m + 66} 220C{m + 64} 176 {m + 30} 160 {m + 9} 156V116Z"
    f.raw(f'<path d="{d}" fill="#eaf5fc" stroke="{PST}" stroke-width="7" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#f3b7c3" stroke-width="4.6" stroke-linejoin="round"/>')
    for k in (-1, 1):
        f.raw(f'<path d="M{m + k * 5} 330V262" stroke="{MST}" stroke-width="6" stroke-linecap="round"/><path d="M{m + k * 5} 330V262" stroke="{RP}" stroke-width="4" stroke-linecap="round"/>')
    # 5 폐포기
    m = 759
    bumps = []
    for k in (-1, 1):
        for y, q in ((184, 34), (226, 42), (268, 42), (306, 34)):
            bumps.append((m + k * q, y))
    bumps.append((m, 316))
    for rr, col in ((25, PST), (22.6, "#f3b7c3"), (20.6, "#eaf5fc")):
        for x, y in bumps:
            f.raw(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{col}"/>')
        f.raw(f'<path d="M{m} 118V300" stroke="{col}" stroke-width="{rr * 1.25:.0f}"/>')
    f.raw(f'<rect x="{m - 22}" y="170" width="44" height="136" rx="18" fill="#eaf5fc"/>')
    for k in (-1, 1):
        for y in (205, 247, 288):
            f.raw(f'<path d="M{m + k * 62} {y}H{m + k * 28}" stroke="{PST}" stroke-width="8" stroke-linecap="round"/><path d="M{m + k * 62} {y}H{m + k * 28}" stroke="{RP}" stroke-width="4" stroke-linecap="round"/><circle cx="{m + k * 27}" cy="{y}" r="4.6" fill="{AMBER}" stroke="#fff"/>')
    for x, t, c in ((40, "상피와 관 속", PST), (196, "간엽", "#c79a4a"), (296, "혈관", RP), (396, "탄성섬유가 깔린 중격 끝", AMBER)):
        f.raw(f'<circle cx="{x}" cy="412" r="7" fill="{"#fdf3e4" if t == "간엽" else c}" stroke="#555"/>')
        f.lab(x + 14, 417, t, 13.5, INK, "start", False)
    # 아래: 중격
    f.lab(20, 454, "폐포벽이 얇아지는 과정", 18)
    for x, t, s, c in ((20, "일차 중격", "두껍고 모세혈관이 두 겹", BLUE), (299, "이차 중격이 솟는다", "한 겹이 함께 접혀 올라온다", AMBER), (578, "성숙한 중격", "얇고 모세혈관이 한 겹", PURPLE)):
        f.raw(f'<rect x="{x}" y="466" width="262" height="138" rx="10" fill="#eaf5fc" stroke="{c}" stroke-width="2"/>')
        f.lab(x + 131, 488, t, 15, c, "middle", halo="#eaf5fc")
        f.lab(x + 131, 596, s, 13.5, INK, "middle", False, halo="#eaf5fc")
        if c == BLUE:
            f.raw(f'<rect x="{x + 6}" y="506" width="250" height="66" fill="{PST}"/><rect x="{x + 6}" y="510" width="250" height="58" fill="#fdf3e4"/>')
            for y in (521, 557):
                f.raw(f'<path d="M{x + 6} {y}H{x + 256}" stroke="{MST}" stroke-width="16"/><path d="M{x + 6} {y}H{x + 256}" stroke="#fbd9d4" stroke-width="13"/>')
                rbcs(f, [(x + 26 + k * 34, y) for k in range(7)], 13)
        elif c == AMBER:
            u = x + 131
            o = f"M{x + 6} 572V548H{u - 40}C{u - 22} 548 {u - 20} 540 {u - 20} 520C{u - 20} 496 {u + 20} 496 {u + 20} 520C{u + 20} 540 {u + 22} 548 {u + 40} 548H{x + 256}V572Z"
            f.raw(f'<path d="{o}" fill="#fdf3e4" stroke="{PST}" stroke-width="4"/>')
            v = f"M{x + 8} 559H{u - 32}C{u - 12} 559 {u - 12} 540 {u - 11} 526C{u - 9} 510 {u + 9} 510 {u + 11} 526C{u + 12} 540 {u + 12} 559 {u + 32} 559H{x + 254}"
            f.raw(f'<path d="{v}" fill="none" stroke="{MST}" stroke-width="11"/><path d="{v}" fill="none" stroke="#fbd9d4" stroke-width="8.4"/>')
            rbcs(f, [(x + 26, 559), (x + 58, 559), (u - 12, 540), (u + 12, 536), (x + 206, 559), (x + 238, 559)], 9)
            f.raw(f'<circle cx="{u}" cy="506" r="4.4" fill="{AMBER}" stroke="#fff"/>')
        else:
            f.raw(f'<rect x="{x + 6}" y="528" width="250" height="24" fill="{PST}"/><rect x="{x + 6}" y="531" width="250" height="18" fill="#fbd9d4"/>')
            rbcs(f, [(x + 24 + k * 30, 540) for k in range(8)], 15)
    foot(f, 626, "모식도. 주수는 사람 기준이고 단계끼리 겹친다. 세대 수와 크기는 줄여 그렸다. 조직 사진이 아니다.", "적혈구만 가져왔고 나머지는 직접 그렸다.")
    f.out("C07_illus.svg")


if __name__ == "__main__":
    run(globals())
