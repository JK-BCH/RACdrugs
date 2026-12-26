"""B부 삽화 1(B01–B12). 도구는 illus.py."""
import random

from illus import *  # noqa: F403

PINK, PST, NUC = "#f3b7c3", "#8d3f57", "#77709f"
ENDO, GCAP = "#e0705f", "#2f8f83"


def cell(f, d, fill=PINK, st=PST, w=1.6, extra=""):
    f.raw(f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round" {extra}/>')


def nuc(f, x, y, rx=14, ry=8, rot=0, c=NUC):
    f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="#443" stroke-width="1" transform="rotate({rot} {x} {y})"/>')


def dot(f, x, y, r, c, t="", st="#fff"):
    f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{st}" stroke-width="1.2"/>')
    if t:
        f.raw(f'<text x="{x}" y="{y + r * .36:.1f}" font-size="{r * 1.05:.1f}" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>')


def fibro(f, x, y, s=1, rot=0, c="#cfe0a0", st="#5d7a26"):
    f.raw(f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-62 4C-40 -2 -26 -13 0 -13S42 -4 64 -8C44 4 34 12 6 13S-36 6 -62 4Z" fill="{c}" stroke="{st}" stroke-width="1.5"/>'
          f'<ellipse cx="0" cy="0" rx="15" ry="7" fill="{NUC}" stroke="#443" stroke-width=".9"/></g>')


def fibres(f, x, y, w, h, n, seed=1, c="#c9a15a", sw=2):
    r = random.Random(seed)
    for _ in range(n):
        a, b, q = x + r.random() * w * .7, y + r.random() * h, 30 + r.random() * w * .2
        f.raw(f'<path d="M{a:.0f} {b:.0f}q{q * .3:.0f} {r.uniform(-9, 9):.0f} {q * .5:.0f} 0t{q * .5:.0f} {r.uniform(-5, 5):.0f}" fill="none" stroke="{c}" stroke-width="{sw}" opacity=".85"/>')


def rbcs(f, pts, w=22):
    for i, (x, y) in enumerate(pts):
        f.art("erythrocyte", x - w / 2, y - w / 2, w, w, 1, i * 47)


def b01():
    f = Il(860, 650, "폐포 액체가 빠지는 길")
    f.lab(20, 32, "물은 Na+를 따라 폐포 밖으로 나간다", 18)
    f.raw('<rect x="20" y="48" width="820" height="52" fill="#fbfdff"/><path d="M20 100Q60 94 100 100T180 100T260 100T340 100T420 100T500 100T580 100T660 100T740 100T840 100V190H20Z" fill="#cfe8f5"/>'
          '<rect x="20" y="286" width="820" height="210" fill="#fdf3e4"/><rect x="20" y="280" width="820" height="7" fill="#d9c08a"/>')
    cell(f, "M22 190H506Q514 190 514 200V268Q514 278 506 278H22Z")
    cell(f, "M524 190Q524 164 552 160H640Q668 164 668 190V270Q668 278 660 278H532Q524 278 524 270Z", "#f7d9a8", "#8a6420")
    cell(f, "M678 200Q678 190 686 190H838V278H686Q678 278 678 268Z")
    for y in (204,):
        for x in (519, 673):
            f.raw(f'<rect x="{x - 8}" y="{y}" width="16" height="16" rx="3" fill="{GRAY}" stroke="#fff"/>')
    nuc(f, 464, 240, 28, 18)
    nuc(f, 600, 246, 26, 20)
    for x, y in ((556, 200), (640, 204), (578, 188), (646, 246), (550, 244)):
        lamellar(f, x, y, 11)
    fibres(f, 30, 300, 800, 36, 26, 3)
    for x, n, c in ((90, "ENaC", RED), (250, "AQP5", BLUE), (600, "ENaC", RED)):
        yy = 160 if x == 600 else 190
        f.raw(f'<path d="M{x - 14} {yy - 13}h10v28h-10zM{x + 4} {yy - 13}h10v28h-10z" fill="{c}" stroke="#fff" stroke-width="1.4"/>')
    for x in (90, 600):
        f.raw(f'<circle cx="{x}" cy="279" r="17" fill="{PURPLE}" stroke="#fff" stroke-width="2"/>')
        f.text(x, 284, "ATP", 11, "#fff", "middle", True)
    f.flow("M90 116V166", RED)
    f.flow("M90 206V256", RED, 3)
    f.flow("M90 300V342", RED)
    f.flow("M600 116V138", RED)
    f.flow("M572 296V342", RED)
    f.flow("M250 116V166", BLUE)
    f.flow("M250 206V342", BLUE, 3)
    f.flow("M519 120V340", GRAY, 3)
    f.lab(64, 134, "Na+", 15, RED, "end")
    f.lab(266, 134, "물", 15, BLUE)
    f.lab(508, 134, "Cl−, 물", 15, GRAY, "end")
    f.lab(622, 134, "Na+", 15, RED)
    f.badge(116, 180, "1", RED)
    f.lab(132, 184, "ENaC", 14, RED)
    f.badge(122, 268, "2", PURPLE)
    f.lab(138, 272, "Na,K-ATPase", 14, PURPLE)
    f.badge(538, 134, "3", GRAY)
    f.badge(296, 128, "4", BLUE)
    f.lab(276, 200, "AQP5", 14, BLUE)
    f.lab(330, 230, "AT1", 17, PST)
    f.sub(330, 252, "표면의 약 93%")
    f.lab(700, 236, "AT1", 17, PST)
    f.lab(746, 170, "AT2", 17, "#8a6420")
    f.lead(742, 166, 660, 182)
    f.lab(30, 72, "폐포 공기", 15, BLUE)
    f.lab(700, 122, "폐포 쪽 액체", 14, BLUE)
    f.lab(830, 312, "간질", 15, AMBER, "end")
    f.tube("M40 412H420", "#e98f8f", "#f7c4c0", 46)
    rbcs(f, [(70 + i * 44, 404 + (i % 2) * 16) for i in range(8)])
    f.raw('<path d="M470 390C540 376 600 402 660 388S780 380 820 392V436C780 446 700 430 660 440S540 430 470 438Z" fill="#dff0d8" stroke="#5d8a4a" stroke-width="2"/>'
          '<path d="M600 390q24 14 8 24M600 436q24 -14 8 -22" fill="none" stroke="#5d8a4a" stroke-width="2.4"/>')
    f.lab(230, 462, "모세혈관", 15, RED, "middle")
    f.lab(650, 466, "림프관", 15, "#4a7338", "middle")
    f.badge(440, 372, "5", TEAL)
    f.flow("M424 362C390 372 370 376 350 384", BLUE, 3)
    f.flow("M456 362C490 372 520 378 540 388", BLUE, 3)
    f.box(20, 512, 400, 62, ["동력은 2번이다", "Na+를 내보내야 Cl−와 물이 따라간다"], LPURPLE, PURPLE, 14)
    f.box(440, 512, 400, 62, ["AQP5를 없애도 폐액 흡수는 정상이다", "αENaC를 없애면 갓 난 마우스가 죽는다"], LBLUE, BLUE, 14)
    foot(f, 608, "모식도. AT1은 실제로 훨씬 얇다. 통로를 보이려고 두껍게 그렸다. AT2 안의 둥근 것은 층판소체다.", "세포, 통로, 림프관은 직접 그렸다.")
    f.out("B01_illus.svg")


def septum(f, y0):
    """폐포벽 단면: 위는 얇은 쪽(aCap, 합쳐진 기저막), 아래는 두꺼운 쪽(gCap, 간질)."""
    y = y0
    f.raw(f'<rect x="20" y="{y}" width="560" height="60" fill="#eaf5fc"/><rect x="20" y="{y + 60}" width="560" height="262" fill="#fdf3e4"/><rect x="20" y="{y + 322}" width="560" height="54" fill="#eaf5fc"/>')
    fibres(f, 30, y + 238, 540, 60, 34, 5)
    # 위쪽 AT1과 액체층
    f.raw(f'<path d="M20 {y + 58}H580" stroke="#7db7d6" stroke-width="5"/>')
    cell(f, f"M20 {y + 62}H220C240 {y + 62} 246 {y + 50} 268 {y + 50}S300 {y + 62} 318 {y + 62}H580V{y + 74}H20Z")
    nuc(f, 268, y + 62, 22, 9)
    f.raw(f'<path d="M20 {y + 77}H580" stroke="#b58a2b" stroke-width="5"/>')
    # 모세혈관
    f.raw(f'<path d="M60 {y + 150}C60 {y + 100} 90 {y + 82} 140 {y + 82}H460C510 {y + 82} 540 {y + 100} 540 {y + 150}S510 {y + 222} 460 {y + 222}H140C90 {y + 222} 60 {y + 200} 60 {y + 150}Z" fill="#fbd9d4"/>')
    cell(f, f"M60 {y + 150}C60 {y + 100} 90 {y + 82} 140 {y + 82}H460C510 {y + 82} 540 {y + 100} 540 {y + 150}H531C531 {y + 108} 506 {y + 91} 460 {y + 91}H140C94 {y + 91} 69 {y + 108} 69 {y + 150}Z", ENDO, "#7a2d22", 1.3)
    cell(f, f"M60 {y + 150}C60 {y + 200} 90 {y + 222} 140 {y + 222}H460C510 {y + 222} 540 {y + 200} 540 {y + 150}H526C526 {y + 190} 504 {y + 208} 460 {y + 208}H330C310 {y + 208} 306 {y + 194} 284 {y + 194}S256 {y + 208} 238 {y + 208}H140C96 {y + 208} 74 {y + 190} 74 {y + 150}Z", GCAP, "#184f48", 1.3)
    nuc(f, 284, y + 210, 24, 9)
    f.raw(f'<path d="M66 {y + 190}C76 {y + 218} 100 {y + 229} 140 {y + 229}H460C500 {y + 229} 524 {y + 218} 534 {y + 190}" fill="none" stroke="#b58a2b" stroke-width="4"/>')
    rbcs(f, [(116, y + 136), (186, y + 158), (262, y + 132), (338, y + 160), (412, y + 134), (484, y + 156)], 50)
    fibro(f, 190, y + 266, 1.1, -4)
    fibro(f, 430, y + 270, 1.0, 5)
    f.raw(f'<path d="M20 {y + 304}H580" stroke="#b58a2b" stroke-width="4"/>')
    cell(f, f"M20 {y + 308}H580V{y + 320}H20Z")
    f.raw(f'<path d="M20 {y + 323}H580" stroke="#7db7d6" stroke-width="5"/>')


def b02():
    f = Il(860, 690, "폐포벽 단면과 두 모세혈관 세포")
    f.lab(20, 32, "A. 폐포벽의 단면", 18)
    septum(f, 46)
    f.lab(34, 72, "폐포 공기", 15, BLUE)
    f.lab(34, 412, "이웃 폐포", 15, BLUE)
    f.lab(596, 70, "얇은 쪽", 16, RED)
    f.lead(594, 88, 556, 112)
    f.lab(598, 92, "AT1", 14, PST)
    f.lead(594, 120, 560, 124)
    f.lab(598, 118, "함께 쓰는 기저막", 14, AMBER)
    f.lead(594, 148, 536, 164)
    f.lab(598, 146, "aCap", 14, "#a63a2a")
    f.sub(598, 164, "얇은 쪽은 모두 aCap이다")
    f.lab(596, 232, "두꺼운 쪽", 16, TEAL)
    f.lead(594, 254, 516, 242)
    f.lab(598, 258, "gCap", 14, GCAP)
    f.sub(598, 276, "간질세포와 닿는다")
    f.lead(594, 306, 480, 316)
    f.lab(598, 311, "간질세포와 섬유", 14, "#5d7a26")
    f.lab(300, 188, "피", 15, INK, "middle")
    f.raw('<path d="M20 440H840" stroke="#999"/>')
    f.lab(20, 470, "B. 위에서 본 두 세포(마우스)", 18)
    # aCap: 넓고 가지가 많고 구멍 6
    f.raw('<path fill-rule="evenodd" d="M40 540C60 500 100 520 130 492C160 480 176 506 214 490C250 484 262 512 296 520C318 536 296 556 306 580C300 606 262 594 236 608C204 620 184 598 150 610C116 616 104 594 70 594C44 584 52 562 40 540Z'
          'M92 536a13 11 0 1 0 26 0a13 11 0 1 0 -26 0M150 520a13 10 0 1 0 26 0a13 10 0 1 0 -26 0M216 526a14 11 0 1 0 28 0a14 11 0 1 0 -28 0M112 574a13 10 0 1 0 26 0a13 10 0 1 0 -26 0M196 578a14 11 0 1 0 28 0a14 11 0 1 0 -28 0M256 560a13 11 0 1 0 26 0a13 11 0 1 0 -26 0Z" '
          'fill="#e9897a" stroke="#7a2d22" stroke-width="1.6"/>')
    nuc(f, 176, 552, 15, 10)
    f.raw('<path fill-rule="evenodd" d="M612 548C622 520 650 520 668 508C690 508 704 524 724 536C738 552 722 572 708 584C686 596 664 584 642 588C620 580 610 566 612 548Z'
          'M634 546a9 8 0 1 0 18 0a9 8 0 1 0 -18 0M686 536a9 8 0 1 0 18 0a9 8 0 1 0 -18 0M664 572a9 7 0 1 0 18 0a9 7 0 1 0 -18 0Z" fill="#5fb3a8" stroke="#184f48" stroke-width="1.6"/>')
    nuc(f, 668, 548, 13, 9)
    f.lab(172, 636, "aCap: 100 µm 넘게 뻗는다, 구멍 평균 6개", 14, "#a63a2a", "middle")
    f.lab(668, 636, "gCap: 40 µm 미만, 구멍 평균 3개", 14, GCAP, "middle")
    f.flow("M330 536H590", RED, 4)
    f.flow("M590 580H330", TEAL, 4)
    f.lab(460, 522, "Apln → Aplnr, Kitl → Kit", 14, RED, "middle")
    f.lab(460, 604, "Vegfa → Kdr, Edn1 → Ednrb", 14, TEAL, "middle")
    f.sub(460, 562, "발현으로 짝지은 신호", "middle", 12.5)
    foot(f, 660, "모식도. 마우스 자료(Gillich 2020)를 따랐다. 두께와 크기의 비율은 실제와 다르다.", "적혈구만 가져왔고 나머지는 직접 그렸다.")
    f.out("B02_illus.svg")


def b03():
    f = Il(860, 700, "폐 중간엽 세포가 있는 자리")
    f.lab(20, 32, "무엇 옆에 붙어 있는가로 나눈 세 축", 18)
    f.raw('<rect x="20" y="46" width="820" height="450" rx="14" fill="#fdf3e4"/>')
    # 기도 -> 폐포관 -> 폐포
    f.raw('<path d="M20 150H250C300 150 300 90 350 74C400 60 440 84 446 120C452 84 500 62 548 78C586 92 590 124 584 146C620 104 690 108 712 150C736 200 706 240 660 244C708 256 728 300 700 340C670 372 610 366 588 330C586 372 540 398 496 384C452 372 444 336 450 312C430 350 380 362 340 340C300 318 306 262 250 262H20Z" fill="#eaf5fc" stroke="#8d3f57" stroke-width="9"/>'
          '<path d="M20 150H250C300 150 300 90 350 74C400 60 440 84 446 120C452 84 500 62 548 78C586 92 590 124 584 146C620 104 690 108 712 150C736 200 706 240 660 244C708 256 728 300 700 340C670 372 610 366 588 330C586 372 540 398 496 384C452 372 444 336 450 312C430 350 380 362 340 340C300 318 306 262 250 262H20Z" fill="none" stroke="#f3b7c3" stroke-width="6"/>')
    f.raw('<rect x="14" y="155" width="10" height="102" fill="#eaf5fc"/>')
    for y in (136, 276):   # 기도평활근
        for x in range(46, 250, 58):
            f.raw(f'<path d="M{x - 26} {y}Q{x} {y - 13} {x + 26} {y}Q{x} {y + 13} {x - 26} {y}Z" fill="#e58a7c" stroke="#7a2d22" stroke-width="1.3"/>')
            nuc(f, x, y, 8, 3.4)
    for x, y in ((446, 126), (584, 152), (590, 324), (450, 306)):   # 폐포 입구
        f.raw(f'<circle cx="{x}" cy="{y}" r="13" fill="{PURPLE}" stroke="#fff" stroke-width="2"/>')
        f.raw(f'<circle cx="{x}" cy="{y}" r="5" fill="#d9cdf0"/>')
    for x, y in ((300, 128), (308, 288)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="13" fill="#b98ae0" stroke="#4b3570" stroke-width="1.6"/>')
        nuc(f, x, y, 5, 5)
    f.tube("M20 420H330C420 420 440 452 520 452", BLUE, "#9dbde6", 34)
    f.tube("M520 452C620 452 760 440 790 340C806 280 790 200 760 150", "#e98f8f", "#f7c4c0", 17)
    for x in range(50, 330, 56):
        for y in (400, 440):
            f.raw(f'<path d="M{x - 24} {y}Q{x} {y - 11} {x + 24} {y}Q{x} {y + 11} {x - 24} {y}Z" fill="#e58a7c" stroke="#7a2d22" stroke-width="1.3"/>')
    for x, y, r in ((640, 430, -10), (770, 372, -64), (788, 240, 84)):
        f.raw(f'<g transform="translate({x} {y}) rotate({r})"><path d="M-34 5C-20 4 -14 -9 0 -9S20 4 34 5C16 9 -16 9 -34 5Z" fill="{AMBER}" stroke="#4d3f00" stroke-width="1.3"/></g>')
        nuc(f, x, y - 1, 7, 4)
    fibro(f, 170, 338, .85, 0)
    fibro(f, 730, 262, .5, -70)
    fibro(f, 520, 422, .62, 0)
    fibro(f, 756, 100, .62, 20)
    f.lab(130, 212, "기도", 16, BLUE, "middle")
    f.lab(510, 226, "폐포관", 16, BLUE, "middle")
    f.lab(398, 130, "폐포", 14, BLUE, "middle")
    f.lab(650, 300, "폐포", 14, BLUE, "middle")
    f.lab(170, 474, "폐동맥 쪽 혈관", 14, BLUE, "middle")
    for (x, y, t, c, an, tx, ty) in ((72, 100, "기도평활근세포", RED, "start", 104, 130), (232, 76, "관 근섬유모세포(DMF)", PURPLE, "middle", 298, 118), (560, 40 + 24, "", INK, "middle", 0, 0),
                                    (462, 268, "폐포 근섬유모세포(AMF)", PURPLE, "start", 451, 300), (126, 372, "다발 섬유모세포", "#5d7a26", "middle", 160, 346),
                                    (600, 484, "주피세포", AMBER, "start", 640, 436), (742, 78, "폐포 섬유모세포", "#5d7a26", "middle", 756, 96), (380, 484, "혈관평활근세포", RED, "middle", 282, 444)):
        if t:
            f.lead(x, y - 5 if ty < y else y + 4, tx, ty)
            f.lab(x, y, t, 14, c, an)
    f.box(20, 512, 262, 80, ["혈관 축", "혈관평활근세포, 주피세포", "표지 PDGFRB"], LAMBER, AMBER, 14)
    f.box(299, 512, 262, 80, ["상피 축", "기도평활근, DMF(HHIP·CDH4)", "AMF(PDGFRA 높음)"], LPURPLE, PURPLE, 14)
    f.box(578, 512, 262, 80, ["간질 축", "다발과 폐포의 섬유모세포", "MEOX2, 폐포 쪽은 Wnt2"], "#f1f6e2", "#5d7a26", 14)
    f.lab(430, 622, "AMF는 마우스에서 생후 7일 무렵 가장 많고 30일에는 거의 없다. DMF는 남는다.", 14, INK, "middle")
    foot(f, 652, "모식도. 마우스 연구(Narvaez del Pilar 2022, Snitow 2026)의 자리를 한 장에 모았다. 크기는 실제 비율이 아니다.")
    f.out("B03_illus.svg")


def b04():
    f = Il(860, 720, "폐 대식세포의 자리와 빈자리를 채우는 길")
    f.lab(20, 32, "A. 어디에 있나", 18)
    f.raw('<rect x="20" y="46" width="820" height="250" rx="12" fill="#fdf3e4"/>')
    for cx, cy, rx, ry in ((150, 168, 112, 96), (376, 168, 104, 96)):
        f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#eaf5fc" stroke="#8d3f57" stroke-width="9"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#f3b7c3" stroke-width="6"/>')
    f.art("macrophage", 84, 176, 66, 68)
    f.art("macrophage", 330, 180, 62, 64)
    for x, y in ((210, 112), (226, 130), (196, 128)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="5" fill="#8a7a5a"/>')
    f.raw('<circle cx="640" cy="154" r="62" fill="#eaf5fc" stroke="#8d3f57" stroke-width="17"/><circle cx="640" cy="154" r="62" fill="none" stroke="#f3b7c3" stroke-width="14"/><circle cx="640" cy="154" r="76" fill="none" stroke="#e58a7c" stroke-width="7" stroke-dasharray="26 6"/>'
          '<circle cx="776" cy="226" r="36" fill="#7fb0d6" stroke="#e58a7c" stroke-width="10"/><circle cx="776" cy="226" r="42" fill="none" stroke="#7a2d22" stroke-width="1.4"/>'
          '<path d="M520 250C580 262 640 256 700 272" stroke="#d9b430" stroke-width="10" fill="none" stroke-linecap="round"/>')
    for x, y in ((536, 206), (700, 214), (724, 92)):
        f.art("dendritic-cell-1", x - 24, y - 24, 48, 48)
    f.lab(150, 104, "폐포 공기", 14, BLUE, "middle", halo="#eaf5fc")
    f.lab(236, 288, "폐포대식세포(AM)", 15, TEAL, "middle")
    f.lead(170, 276, 128, 236)
    f.lead(300, 276, 350, 238)
    f.lab(640, 159, "기관지", 14, BLUE, "middle", halo="#eaf5fc")
    f.lab(776, 231, "혈관", 14, "#fff", "middle", halo="#456")
    f.lab(560, 280, "신경", 13.5, AMBER, "middle")
    f.lab(830, 180, "간질대식세포", 15, PURPLE, "end")
    f.lab(830, 160, "(IM)", 15, PURPLE, "end")
    f.box(20, 308, 400, 58, ["AM: CD11c 높음, SiglecF 높음, CD11b 음성", "마우스의 표지. 폐포 공기 쪽 표면에 있다"], LTEAL, TEAL, 14)
    f.box(440, 308, 400, 58, ["IM: CD11b 양성, CX3CR1 양성, SiglecF 음성", "기관지, 혈관, 신경 둘레에 있다"], LPURPLE, PURPLE, 14)
    f.raw('<path d="M20 384H840" stroke="#999"/>')
    f.lab(20, 412, "B. AM이 줄면 누가 채우나(마우스)", 18)
    for x0, t, c in ((20, "조금 줄었을 때", TEAL), (440, "크게 다쳤을 때", RED)):
        f.lab(x0 + 200, 440, t, 16, c, "middle")
        f.raw(f'<rect x="{x0}" y="452" width="400" height="116" rx="50" fill="#eaf5fc" stroke="#8d3f57" stroke-width="8"/><rect x="{x0}" y="452" width="400" height="116" rx="50" fill="none" stroke="#f3b7c3" stroke-width="5"/>')
    f.art("macrophage", 62, 478, 62, 64)
    f.flow("M136 510H190", TEAL, 4)
    f.art("macrophage", 206, 482, 58, 60)
    f.art("macrophage", 254, 476, 58, 60)
    f.lab(344, 506, "제자리에서", 14, TEAL, "middle", halo="#eaf5fc")
    f.lab(344, 526, "늘어난다", 14, TEAL, "middle", halo="#eaf5fc")
    f.tube("M456 604H690", "#e98f8f", "#f7c4c0", 30)
    f.art("monocyte-1", 470, 588, 32, 32)
    f.art("monocyte-1", 540, 588, 32, 32)
    f.flow("M572 588C590 572 570 556 556 544", RED, 4)
    f.art("macrophage", 500, 474, 62, 64, 1, 30)
    f.flow("M576 506H690", PURPLE, 4)
    f.lab(632, 494, "오래 머문다", 14, PURPLE, "middle", halo="#eaf5fc")
    f.art("macrophage", 706, 474, 62, 64)
    f.lab(836, 600, "CCL2로 부른", 13.5, RED, "end")
    f.lab(836, 618, "CCR2+ 단핵구", 13.5, RED, "end")
    f.box(20, 634, 400, 44, ["GM-CSF·M-CSF 필요. 14개월에도 95% 이상 상주 AM"], LTEAL, TEAL, 13.5)
    f.box(440, 634, 400, 44, ["갓 온 Mo-AM: 염증·섬유화 쪽. 1년 뒤 TR-AM과 비슷"], LRED, RED, 13.5)
    foot(f, 696, "모식도. 세포와 혈관의 크기는 실제 비율이 아니다. 폐포벽 간질에도 IM이 있는지는 자료가 갈린다.", "폐포와 혈관은 직접 그렸다.")
    f.out("B04_illus.svg")


def b05():
    f = Il(860, 790, "심근세포의 흥분-수축 결합, 그리고 미숙 심근")
    f.lab(20, 32, "A. 막의 전기에서 힘까지", 18)
    f.raw('<rect x="20" y="46" width="820" height="54" fill="#eaf5fc"/><rect x="20" y="100" width="820" height="330" fill="#fdeeee"/>')
    # 막과 T세관
    f.raw('<path d="M20 100H330C352 100 352 116 352 130V360C352 384 408 384 408 360V130C408 116 408 100 430 100H840" fill="#eaf5fc" stroke="#7a4a52" stroke-width="9"/>'
          '<path d="M20 100H330C352 100 352 116 352 130V360C352 384 408 384 408 360V130C408 116 408 100 430 100H840" fill="none" stroke="#f0c36a" stroke-width="5"/><rect x="348" y="46" width="64" height="60" fill="#eaf5fc"/>')
    # SR
    f.raw(f'<path d="M448 170C448 150 470 146 486 150C520 156 560 146 620 150C700 154 740 146 776 160C800 172 800 214 776 226C740 238 700 226 620 230C560 234 520 226 486 232C464 236 448 230 448 210Z" fill="#fbe7b8" stroke="#8a6420" stroke-width="3"/>')
    for x, y in [(470 + 52 * (i % 6) + 13 * (i // 6) + (i * 7) % 11, 168 + 14 * (i // 6) + (i * 5) % 9) for i in range(24)]:
        dot(f, x, y, 4, RED)
    for y in (186,):
        f.raw(f'<rect x="397" y="{y - 12}" width="22" height="24" rx="4" fill="{BLUE}" stroke="#fff" stroke-width="2"/><path d="M438 {y - 18}h22v36h-22z" fill="{AMBER}" stroke="#fff" stroke-width="2"/>')
    f.raw(f'<circle cx="690" cy="230" r="17" fill="{PURPLE}" stroke="#fff" stroke-width="2"/><rect x="716" y="88" width="26" height="24" rx="4" fill="{TEAL}" stroke="#fff" stroke-width="2"/>')
    # 근절
    y = 330
    for x in (470, 770):
        f.raw(f'<path d="M{x} {y - 44}l8 11l-8 11l8 11l-8 11l8 11l-8 11l8 11l-8 11" fill="none" stroke="#444" stroke-width="5"/>')
    for k in range(4):
        yy = y - 32 + k * 22
        f.raw(f'<path d="M476 {yy}H592M768 {yy}H652" stroke="#2b8a3e" stroke-width="4"/>')
        if k < 3:
            f.raw(f'<path d="M530 {yy + 11}H714" stroke="#c0504d" stroke-width="7" stroke-linecap="round"/>' + "".join(
                f'<path d="M{x} {yy + 11}l{-7 if x < 620 else 7} -8" stroke="#c0504d" stroke-width="3"/>' for x in (544, 558, 572, 586, 660, 674, 688, 702)))
    for x, yy in ((500, 292), (520, 314), (752, 292), (736, 336), (506, 358)):
        dot(f, x, yy, 4.5, RED)
    f.arrow([(130, 76), (300, 76)], AMBER, 5)
    f.arrow([(366, 60), (366, 160)], AMBER, 4)
    f.badge(112, 76, "1", AMBER)
    f.lab(50, 132, "활동전위가 T세관을 따라", 14, AMBER)
    f.lab(50, 152, "안쪽까지 들어간다", 14, AMBER)
    f.lead(200, 214, 392, 190)
    f.badge(60, 214, "2", BLUE)
    f.lab(78, 219, "L형 Ca 통로가 열린다", 14, BLUE)
    f.sub(78, 238, "적은 양의 Ca2+가 들어온다")
    f.lead(300, 282, 440, 200)
    f.badge(60, 286, "3", AMBER)
    f.lab(78, 291, "RyR2가 열려 Ca2+가 쏟아진다", 14, AMBER)
    f.sub(78, 310, "틈은 약 15 nm, 이것이 CICR다")
    f.flow("M452 212C452 246 470 262 490 276", RED, 4)
    f.badge(60, 354, "4", RED)
    f.lab(78, 359, "트로포닌 C에 붙어 액틴 자리가 열린다", 14, RED)
    f.badge(60, 398, "5", GRAY)
    f.lab(78, 403, "미오신이 액틴을 당겨 근절이 짧아진다", 14, GRAY)
    f.flow("M716 284C730 266 706 258 698 250", PURPLE, 4)
    f.lab(730, 262, "SERCA", 14, PURPLE)
    f.flow("M806 280C826 220 816 140 744 118", TEAL, 3)
    f.lab(752, 84, "NCX", 14, TEAL)
    f.lab(620, 192, "근소포체(SR)", 15, "#6d4f10", "middle", halo="#fbe7b8")
    f.lab(620, 412, "근절: 액틴(초록)과 미오신(빨강)", 14, INK, "middle")
    f.lab(420, 70, "세포 밖", 14, BLUE)
    f.raw('<path d="M20 450H840" stroke="#999"/>')
    f.lab(20, 480, "B. 성체 심근과 신생 심근(대부분 동물 자료)", 18)
    # 성체
    f.raw('<rect x="40" y="500" width="360" height="120" rx="10" fill="#f6c9c4" stroke="#8d3f3f" stroke-width="2.4"/>')
    for x in range(82, 390, 44):
        f.raw(f'<path d="M{x} 498V546M{x} 622V574" stroke="#4a7ea8" stroke-width="6"/><path d="M{x + 12} 506V614M{x + 30} 506V614M{x + 12} 530H{x + 30}M{x + 12} 560H{x + 30}M{x + 12} 592H{x + 30}" stroke="#c79a2a" stroke-width="3" fill="none"/>' if x + 30 < 396 else
              f'<path d="M{x} 498V546M{x} 622V574" stroke="#4a7ea8" stroke-width="6"/>')
    nuc(f, 218, 560, 30, 13)
    f.raw('<path d="M470 562C530 528 590 524 650 524S780 532 830 560C780 590 710 598 650 598S530 594 470 562Z" fill="#f6c9c4" stroke="#8d3f3f" stroke-width="2.4"/>'
          '<path d="M520 550C580 534 620 534 660 534M690 536C740 540 770 548 784 554M540 578C590 590 630 590 650 589" fill="none" stroke="#c79a2a" stroke-width="3" stroke-dasharray="14 8"/>')
    nuc(f, 650, 562, 30, 14)
    f.lab(220, 646, "성체: T세관(파랑)과 SR(노랑)이 촘촘하다", 14, INK, "middle")
    f.sub(220, 666, "지름 20–30 µm. Ca2+의 약 70–90%가 CICR", "middle")
    f.lab(650, 646, "신생: T세관이 없거나 적고 SR이 성기다", 14, INK, "middle")
    f.sub(650, 666, "지름 5–10 µm. CICR 약 40%, 막을 넘는 Ca2+에 더 기댄다", "middle")
    f.box(120, 682, 620, 44, ["사람 신생아에서 그대로 잰 값이 아니다. 큰 포유류는 자궁 안에서 T세관이 생긴다"], LAMBER, AMBER, 14)
    foot(f, 750, "모식도. 붉은 점은 Ca2+다. 막 사이의 거리와 단백질 크기는 실제 비율이 아니다.")
    f.out("B05_illus.svg")


def b06():
    f = Il(860, 700, "내피가 내는 신호와 평활근의 반응")
    f.lab(20, 32, "내피의 네 신호: 셋은 이완, 하나는 수축", 18)
    f.raw('<rect x="20" y="48" width="820" height="84" fill="#fbd9d4"/>')
    rbcs(f, [(60 + i * 74, 84 + (i % 2) * 24 if i < 4 else 108) for i in range(11)], 30)
    f.arrow([(330, 62), (520, 62)], GRAY, 4)
    f.lab(430, 52, "", 13)
    cols = ((122, TEAL, "NO", "eNOS"), (327, BLUE, "PGI2", "COX"), (532, AMBER, "EDH", "H2O2 등"), (737, RED, "ET-1", "전환효소"))
    for i in range(4):
        x = 22 + i * 205
        cell(f, f"M{x} 136H{x + 199}V196H{x}Z", PINK, PST, 1.8)
        nuc(f, x + 158, 166, 24, 12)
    f.raw('<rect x="20" y="200" width="820" height="7" fill="#c98aa0"/>')
    f.raw('<rect x="20" y="207" width="820" height="268" fill="#fff6f4"/>')
    T = {"NO": ("sGC", "cGMP 증가", "PKG"), "PGI2": ("IP 수용체", "cAMP 증가", "PKA"), "EDH": ("K 통로", "막 과분극", "Ca 통로 닫힘"), "ET-1": ("ETA 수용체", "Ca2+ 증가", "RhoA")}
    for x, c, n, e in cols:
        f.lab(x - 34, 171, e, 15, c, "middle", halo=PINK)
        f.flow(f"M{x - 34} 180V238", c, 4)
        f.lab(x - 20, 226, n, 16, c)
        a, b, d = T[n]
        f.box(x - 86, 244, 172, 84, [a, "→ " + b, "→ " + d], "#fff", c, 14)
        f.flow(f"M{x} 330V352", c, 4)
        rel = n != "ET-1"
        f.art("smooth-muscle-relaxed" if rel else "smooth-muscle-contracted", x - 88, 360, 176, 74)
        f.lab(x, 462, "이완" if rel else "수축", 17, c, "middle")
    f.lab(100, 70, "혈액", 14, RED)
    f.lab(530, 68, "전단응력, acetylcholine, bradykinin", 13.5, GRAY)
    f.sub(26, 492, "위: 내피세포  /  아래: 평활근세포", "start", 13)
    f.box(20, 506, 262, 80, ["PDE5가 cGMP를 부순다", "sildenafil은 PDE5를 막아", "NO 신호를 오래 끈다"], LTEAL, TEAL, 14)
    f.box(299, 506, 262, 80, ["굵은 동맥은 NO, 작은 혈관은 EDH", "관상동맥 등 체순환 자료다", "신생아 폐에 그대로 옮기지 않는다"], LAMBER, AMBER, 13.5)
    f.box(578, 506, 262, 80, ["내피의 ETB 수용체", "ET-1을 받아 NO와 PGI2를 낸다", "이때는 오히려 이완한다"], LRED, RED, 14)
    f.lab(430, 622, "내피가 벗겨지면 acetylcholine을 주어도 혈관이 이완하지 않는다", 14, INK, "middle")
    foot(f, 656, "모식도. 신호의 세기를 크기로 나타낸 것이 아니다.", "내피와 신호 상자는 직접 그렸다.")
    f.out("B06_illus.svg")


def b07():
    f = Il(860, 720, "새 혈관 가지가 뻗는 모습")
    f.raw('<defs><linearGradient id="vg"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#f2b8ae"/></linearGradient></defs><rect x="20" y="46" width="820" height="320" rx="10" fill="url(#vg)" stroke="#ddd"/>')
    f.lab(20, 32, "A. VEGF가 많은 쪽으로 가지가 나간다", 18)
    r = random.Random(2)
    for i in range(120):
        x = 20 + 815 * r.random() ** .45
        f.raw(f'<circle cx="{x:.0f}" cy="{52 + r.random() * 308:.0f}" r="2.4" fill="#d0503f" opacity=".6"/>')
    # 원래 혈관(세로) + 가지
    f.raw('<path d="M60 50H150V150C190 150 230 156 300 160L470 170C480 190 480 226 470 246L300 256C230 262 190 262 150 262V364H60Z" fill="#fbd9d4"/>')
    ed = 'fill="#f3b7c3" stroke="#8d3f57" stroke-width="1.8"'
    f.raw(f'<path d="M42 50H60V364H42Z" {ed}/><path d="M150 50H168V136C168 144 200 144 222 146V164C190 160 150 166 150 140Z" {ed}/><path d="M150 364H168V278C168 270 200 270 222 268V250C190 254 150 248 150 274Z" {ed}/>')
    for x in (226, 350):
        f.raw(f'<path d="M{x} 146C{x + 40} {146} {x + 80} 152 {x + 120} 156V174C{x + 80} 170 {x + 40} 168 {x} 164Z" fill="#a9c5e8" stroke="#1f4f8f" stroke-width="1.8"/><path d="M{x} 268C{x + 40} 268 {x + 80} 262 {x + 120} 258V240C{x + 80} 244 {x + 40} 246 {x} 250Z" fill="#a9c5e8" stroke="#1f4f8f" stroke-width="1.8"/>')
        nuc(f, x + 60, 160, 20, 6, 3)
        nuc(f, x + 60, 256, 20, 6, -3)
    f.raw('<path d="M474 158C500 150 540 158 580 172L668 128L602 184L720 168L614 198L752 206L614 212L726 246L602 226L672 286L582 238C540 256 500 264 474 256C484 226 484 190 474 158Z" fill="#f2a08f" stroke="#a63a2a" stroke-width="2" stroke-linejoin="round"/>')
    nuc(f, 534, 206, 26, 15)
    rbcs(f, [(104, 80), (96, 122), (110, 168), (98, 214), (112, 258), (98, 304), (108, 344), (178, 206), (232, 212), (288, 204)], 28)
    for x, y, a in ((31, 110, 90), (31, 300, 90), (194, 134, 2)):
        f.raw(f'<g transform="translate({x} {y}) rotate({a})"><path d="M-40 7C-22 5 -16 -9 0 -9S22 5 40 7C20 12 -20 12 -40 7Z" fill="{AMBER}" stroke="#4d3f00" stroke-width="1.3"/></g>')
    f.lab(544, 300, "tip 세포", 17, "#a63a2a", "middle")
    f.sub(544, 320, "기울기를 따라 이동", "middle")
    f.lab(350, 300, "stalk 세포", 17, BLUE, "middle")
    f.sub(350, 320, "농도에 따라 증식", "middle")
    f.lab(726, 142, "filopodia", 14, "#a63a2a", "middle")
    f.lab(184, 112, "주피세포", 14, AMBER)
    f.lead(200, 116, 196, 128)
    f.lab(184, 340, "안정된 혈관", 14, INK)
    f.lab(828, 70, "저산소 조직: VEGF 많음", 14, RED, "end")
    f.raw('<path d="M20 386H840" stroke="#999"/>')
    f.lab(20, 414, "B. 이웃한 두 세포의 되먹임", 18)
    cell(f, "M50 436H400Q416 436 416 452V548Q416 564 400 564H50Q34 564 34 548V452Q34 436 50 436Z", "#f9d2c9", "#a63a2a", 2)
    cell(f, "M460 436H810Q826 436 826 452V548Q826 564 810 564H460Q444 564 444 548V452Q444 436 460 436Z", "#d5e3f4", "#1f4f8f", 2)
    f.lab(66, 462, "tip이 될 세포", 15, "#a63a2a")
    f.lab(812, 462, "stalk이 될 세포", 15, BLUE, "end")
    f.box(60, 492, 126, 48, ["VEGFR2 켜짐"], "#fff", RED, 14)
    f.arrow([(190, 516), (236, 516)], RED, 4)
    f.box(242, 492, 104, 48, ["Dll4 ↑"], "#fff", RED, 14)
    f.raw(f'<path d="M346 516H424" stroke="{RED}" stroke-width="5"/><circle cx="426" cy="516" r="9" fill="{RED}"/><path d="M444 502C430 502 430 530 444 530" fill="none" stroke="{BLUE}" stroke-width="6"/><path d="M444 516H480" stroke="{BLUE}" stroke-width="5"/>')
    f.box(482, 492, 116, 48, ["Notch1 켜짐"], "#fff", BLUE, 14)
    f.arrow([(602, 516), (648, 516)], BLUE, 4)
    f.box(654, 484, 156, 64, ["VEGFR2 ↓", "VEGFR1 ↑"], "#fff", BLUE, 14)
    f.box(20, 580, 262, 60, ["Notch는 가지를 제한한다", "막으면 tip과 가지가 지나치게 는다"], LBLUE, BLUE, 14)
    f.box(299, 580, 262, 60, ["PDGF-B → PDGFRβ", "내피가 주피세포를 부른다"], LAMBER, AMBER, 14)
    f.box(578, 580, 262, 60, ["Ang1 → Tie2", "주피세포가 내피를 안정시킨다"], LTEAL, TEAL, 14)
    f.lab(430, 668, "BMP9/10 → ALK1 → HEY1/2도 가지를 누른다. 이 신호를 잃으면 동정맥기형이 생긴다.", 14, INK, "middle")
    foot(f, 690, "모식도. 마우스 망막에서 확인한 규칙이다. 앞자리는 고정되지 않고 세포끼리 계속 바뀐다.", "적혈구만 가져왔고 나머지는 직접 그렸다.")
    f.out("B07_illus.svg")


def b09():
    f = Il(860, 560, "AT2에서 AT1으로 가는 네 단계")
    f.lab(20, 32, "AT2가 빈 기저막을 덮는 순서(마우스)", 18)
    f.raw('<rect x="20" y="46" width="820" height="188" fill="#eaf5fc"/><rect x="20" y="240" width="820" height="60" fill="#fdf3e4"/><rect x="20" y="234" width="820" height="8" fill="#b58a2b"/>')
    fibres(f, 26, 250, 800, 40, 26, 8)

    def at2(x, w=46, h=56):
        f.raw(f'<path d="M{x} 233V{233 - h + 10}Q{x} {233 - h} {x + 10} {233 - h}H{x + w - 10}Q{x + w} {233 - h} {x + w} {233 - h + 10}V233Z" fill="#f7d9a8" stroke="#8a6420" stroke-width="1.8"/>')
        nuc(f, x + w / 2, 216, 13, 10)
        for a, b in ((10, 188), (w - 12, 190), (w / 2, 186)):
            lamellar(f, x + a, b, 6)
    at2(34)
    at2(96)
    at2(142)
    f.raw('<path d="M260 233V190Q262 172 284 172H330Q352 174 352 190V233Z" fill="#f4c98a" stroke="#8a6420" stroke-width="1.8"/>')
    nuc(f, 306, 208, 18, 14)
    lamellar(f, 276, 190, 6)
    f.raw('<path d="M408 233C430 226 440 196 474 188C510 180 540 200 556 222C566 232 590 230 610 233Z" fill="#dba6e0" stroke="#6b3a86" stroke-width="1.8"/>')
    f.raw('<path d="M430 229C460 200 520 196 560 228M450 230C480 210 510 208 536 230M470 204L520 226" fill="none" stroke="#7a2fa0" stroke-width="1.6"/>')
    nuc(f, 492, 212, 20, 12)
    f.raw('<path d="M642 233V226C690 224 706 212 734 212S780 224 836 226V233Z" fill="#f3b7c3" stroke="#8d3f57" stroke-width="1.8"/>')
    nuc(f, 736, 223, 20, 7)
    for x, n, t, c in ((110, "1", "증식", TEAL), (306, "2", "세포주기 정지", AMBER), (500, "3", "이행 상태", PURPLE), (736, "4", "AT1으로 분화", RED)):
        f.badge(x, 76, n, c)
        f.lab(x, 112, t, 16, c, "middle", halo="#eaf5fc")
    f.lab(110, 134, "살아남은 AT2가 는다", 13.5, INK, "middle", False, "#eaf5fc")
    f.lab(500, 134, "KRT8 높음, 넓게 펴진다", 13.5, INK, "middle", False, "#eaf5fc")
    f.lab(736, 134, "얇게 펴진 세포", 13.5, INK, "middle", False, "#eaf5fc")
    for a, b in ((208, 244), (364, 402), (606, 640)):
        f.arrow([(a, 160), (b, 160)], GRAY, 4)
    f.lab(30, 326, "TGF-β 신호", 15, PURPLE)
    f.raw(f'<path d="M150 372C200 372 220 340 280 336H500C580 336 620 366 700 372H836V380H150Z" fill="{LPURPLE}" stroke="{PURPLE}" stroke-width="2"/>')
    f.lab(390, 362, "높다: 정지에 필요하다", 14, PURPLE, "middle", halo="none")
    f.lab(780, 362, "낮다", 14, PURPLE, "middle", halo="#fff")
    f.box(20, 402, 400, 76, ["TGF-β가 꺼지지 않으면", "이행 상태에 머물고 AT1이 되지 못한다", "(배양 실험)"], LRED, RED, 14)
    f.box(440, 402, 400, 76, ["IL-1β는 잠깐만 필요하다", "없으면 이행 세포(DATP)가 생기지 않고", "계속 있으면 거기서 멈춘다"], LAMBER, AMBER, 14)
    foot(f, 512, "모식도. 폐포의 KRT8은 마우스 bleomycin 뒤 10–14일에 가장 높다. 이행 세포가 보인다고 곧 실패는 아니다.")
    f.out("B09_illus.svg")


def b10():
    f = Il(860, 690, "정상 치유와 섬유화의 폐포벽")
    for x0, bad, t, c in ((20, False, "정상 치유", TEAL), (440, True, "섬유화", RED)):
        f.lab(x0 + 200, 34, t, 19, c, "middle")
        yb = 190 if bad else 250
        f.raw(f'<rect x="{x0}" y="50" width="400" height="{yb - 50}" fill="#eaf5fc"/><rect x="{x0}" y="{yb}" width="400" height="{470 - yb}" fill="{"#f1dcb8" if bad else "#fdf3e4"}"/>'
              f'<path d="M{x0} {yb + 2}H{x0 + 400}" stroke="#b58a2b" stroke-width="6" {"stroke-dasharray=" + chr(34) + "60 12 90 8" + chr(34) if bad else ""}/>')
    # 정상
    f.raw('<path d="M22 247V240C60 238 70 226 96 226S132 238 210 240V247ZM262 247V240C330 238 340 226 364 226S390 238 418 240V247Z" fill="#f3b7c3" stroke="#8d3f57" stroke-width="1.6"/>')
    nuc(f, 96, 237, 18, 7)
    nuc(f, 364, 237, 18, 7)
    f.raw('<path d="M212 248V206Q212 196 222 196H250Q260 196 260 206V248Z" fill="#f7d9a8" stroke="#8a6420" stroke-width="1.8"/>')
    nuc(f, 236, 232, 13, 10)
    lamellar(f, 226, 210, 6)
    lamellar(f, 247, 211, 6)
    fibres(f, 26, 264, 380, 26, 10, 4)
    f.tube("M44 334H396", "#e98f8f", "#f7c4c0", 44)
    rbcs(f, [(56 + i * 50, 326 + (i % 2) * 14) for i in range(7)], 26)
    f.art("macrophage", 300, 124, 58, 60)
    fibro(f, 150, 412, .9, 0)
    f.raw('<g opacity=".55">')
    fibro(f, 320, 412, .7, 8, "#ded2ee", "#4b3570")
    f.raw(f'</g><path d="M290 392L350 432M350 392L290 432" stroke="{RED}" stroke-width="3"/>')
    f.lab(116, 200, "AT1이 다시 덮는다", 14, PST, "middle", halo="#eaf5fc")
    f.lab(236, 184, "AT2", 14, "#8a6420", "middle", halo="#eaf5fc")
    f.lab(328, 112, "대식세포가 물러난다", 14, TEAL, "middle", halo="#eaf5fc")
    f.lab(150, 448, "섬유모세포", 14, "#5d7a26", "middle", halo="#fdf3e4")
    f.lab(326, 452, "근섬유모세포가 사라진다", 14, PURPLE, "middle", halo="#fdf3e4")
    # 섬유화
    f.raw('<path d="M450 189C480 184 484 156 520 150C556 146 570 170 590 180C600 186 610 188 620 189Z" fill="#dba6e0" stroke="#6b3a86" stroke-width="1.8"/><path d="M700 189C724 182 734 158 764 154C790 154 806 176 832 189Z" fill="#dba6e0" stroke="#6b3a86" stroke-width="1.8"/>')
    nuc(f, 524, 170, 18, 11)
    nuc(f, 768, 172, 17, 10)
    r = random.Random(9)
    for i in range(70):
        x, y = 444 + r.random() * 330, 204 + r.random() * 196
        f.raw(f'<path d="M{x:.0f} {y:.0f}q24 {r.uniform(-9, 9):.0f} 62 {r.uniform(-8, 8):.0f}" fill="none" stroke="#a9762f" stroke-width="{r.uniform(2, 4):.1f}" opacity=".8"/>')
    for x, y, a in ((540, 246, 6), (720, 270, -8), (590, 330, 4), (740, 356, 8)):
        fibro(f, x, y, 1.05, a, "#c9b6e8", "#4b3570")
    f.art("macrophage", 456, 268, 60, 62)
    f.art("macrophage", 776, 204, 54, 56)
    f.tube("M455 430H825", "#e98f8f", "#f7c4c0", 26)
    rbcs(f, [(480 + i * 84, 430) for i in range(5)], 20)
    f.lab(640, 84, "이행 상태에 머문 상피", 15, PURPLE, "middle", halo="#eaf5fc")
    f.lead(600, 92, 540, 146)
    f.lead(690, 92, 754, 150)
    f.lab(650, 220, "αvβ6가 TGF-β를 켠다", 14, BLUE, "middle")
    f.lab(450, 350, "남은 대식세포", 14, TEAL)
    f.lab(712, 318, "살아남은 근섬유모세포", 14, PURPLE, "middle")
    f.lab(640, 398, "콜라겐이 쌓여 단단해진다", 14, "#7a4f12", "middle")
    f.box(20, 486, 400, 78, ["끝이 있다", "염증이 몇 주 안에 물러나고", "기질의 합성과 분해가 균형을 찾는다"], LTEAL, TEAL, 14)
    f.box(440, 486, 400, 78, ["스스로 이어진다", "단단한 기질 → YAP/TAZ → 근섬유모세포", "→ 기질이 더 쌓인다"], LRED, RED, 14)
    f.lab(430, 596, "기질이 쌓이는 것 자체는 병이 아니다. 멈추지 않는 것이 문제다.", 15, INK, "middle")
    foot(f, 634, "모식도. 각 단계의 인과 근거는 대부분 마우스와 배양 세포에서 나왔다. 두께는 실제 비율이 아니다.", "상피, 섬유모세포, 기질은 직접 그렸다.")
    f.out("B10_illus.svg")


def airway(f, cx, cy, R, wall, sm, bm, gob, mucus, sub="#fbe3d6", eos=0):
    """기도 단면(직접 그림). R은 상피 바깥 반지름."""
    f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R + bm + wall + sm}" fill="#e58a7c" stroke="#7a2d22" stroke-width="2"/>')
    n = 16
    for i in range(n):
        a = 2 * P * i / n
        q = R + bm + wall
        f.raw(f'<path d="M{cx + q * math.cos(a):.1f} {cy + q * math.sin(a):.1f}L{cx + (q + sm) * math.cos(a + .16):.1f} {cy + (q + sm) * math.sin(a + .16):.1f}" stroke="#a8463a" stroke-width="1.5"/>')
        nuc(f, round(cx + (q + sm / 2) * math.cos(a + .28), 1), round(cy + (q + sm / 2) * math.sin(a + .28), 1), 7, min(sm / 5, 4), round(math.degrees(a + .28) + 90))
    f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R + bm + wall}" fill="{sub}"/><circle cx="{cx}" cy="{cy}" r="{R + bm}" fill="#b58a2b"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="#f3b7c3" stroke="#8d3f57"/>')
    h = 26
    k = max(12, int(2 * P * R / 17))
    f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R - h}" fill="#fff"/>')
    for i in range(k):
        a = 2 * P * i / k
        c, s = math.cos(a), math.sin(a)
        f.raw(f'<path d="M{cx + R * c:.1f} {cy + R * s:.1f}L{cx + (R - h) * c:.1f} {cy + (R - h) * s:.1f}" stroke="#8d3f57" stroke-width="1.2"/>')
        m = a + P / k
        g = i % gob == 0
        if g:
            f.raw(f'<ellipse cx="{cx + (R - h * .62) * math.cos(m):.1f}" cy="{cy + (R - h * .62) * math.sin(m):.1f}" rx="8" ry="5.5" fill="#8fd0e6" stroke="#2f7a96" transform="rotate({math.degrees(m):.0f} {cx + (R - h * .62) * math.cos(m):.1f} {cy + (R - h * .62) * math.sin(m):.1f})"/>')
        else:
            for d in (-.05, 0, .05):
                f.raw(f'<path d="M{cx + (R - h) * math.cos(m + d):.1f} {cy + (R - h) * math.sin(m + d):.1f}L{cx + (R - h - 7) * math.cos(m + d):.1f} {cy + (R - h - 7) * math.sin(m + d):.1f}" stroke="#8d3f57" stroke-width="1"/>')
        nuc(f, round(cx + (R - 8) * math.cos(m), 1), round(cy + (R - 8) * math.sin(m), 1), 4.5, 3.6)
    if mucus:
        r = R - h - 5
        f.raw(f'<path d="M{cx - r * .95} {cy + r * .1}C{cx - r * .4} {cy - r * .2} {cx} {cy + r * .5} {cx + r * .97} {cy - r * .1}A{r} {r} 0 0 1 {cx - r * .95} {cy + r * .1}Z" fill="#bfe3c4" stroke="#6fa77a" stroke-width="1.4"/>')
    for i in range(eos):
        a = 2 * P * i / eos + .2
        q = R + bm + wall / 2
        f.art("eosinophil-granulocyte", cx + q * math.cos(a) - 11, cy + q * math.sin(a) - 11, 22, 22)


def b11():
    f = Il(860, 560, "정상 기도와 천식 기도의 단면")
    f.lab(210, 34, "정상", 19, TEAL, "middle")
    f.lab(620, 34, "천식의 개형", 19, RED, "middle")
    airway(f, 210, 226, 112, 26, 18, 4, 7, False)
    airway(f, 620, 226, 78, 38, 40, 12, 2, True, eos=9)
    f.lab(210, 231, "내강", 15, BLUE, "middle")
    f.lab(620, 208, "좁은 내강", 13, BLUE, "middle")
    for x, y, t, c, tx, ty, an in ((400, 108, "평활근", RED, 336, 142, "start"), (400, 190, "기저막 쪽", AMBER, 326, 204, "start")):
        f.lead(x - 4, y - 4, tx, ty)
        f.lab(x, y, t, 14, c, an)
    for x, y, t, c, tx, ty in ((446, 60, "평활근이 는다", RED, 528, 106), (806, 60, "술잔세포가 는다", "#2f7a96", 662, 168), (806, 412, "상피 아래 섬유화", AMBER, 684, 288), (446, 412, "점액", "#4f8a5c", 604, 260)):
        f.lead(x, y - 5 if y > 200 else y + 4, tx, ty)
        f.lab(x, y + (12 if y > 200 else 0), t, 14, c, "middle" if x < 500 else "end")
    f.lab(584, 440, "벽의 호산구: 2형 염증에서 는다", 14, INK, "middle")
    f.box(20, 456, 820, 48, ["평활근이 같은 정도로 짧아져도 벽이 두꺼우면 내강이 더 많이 좁아진다"], LRED, RED, 15)
    foot(f, 528, "모식도이며 조직 사진이 아니다. 벽 두께는 차이를 보이려고 과장했다.", "호산구만 가져왔고 나머지는 직접 그렸다.")
    f.out("B11_illus.svg")


def b11_copd():
    f = Il(860, 620, "COPD에서 기류가 막히는 세 가지 이유")
    f.lab(215, 34, "정상 소기도와 폐포", 18, TEAL, "middle")
    f.lab(645, 34, "COPD", 18, RED, "middle")
    for cx, bad in ((215, False), (645, True)):
        f.raw(f'<clipPath id="k{cx}"><rect x="{cx - 195}" y="50" width="390" height="376" rx="12"/></clipPath><g clip-path="url(#k{cx})"><rect x="{cx - 195}" y="50" width="390" height="376" fill="#eaf5fc"/>')
        r = random.Random(3)
        if not bad:
            step, sw = 52, 5
            for i in range(-1, 9):
                for j in range(-1, 9):
                    x, y = cx - 195 + i * step + (26 if j % 2 else 0), 50 + j * 46
                    f.raw(f'<path d="M{x} {y}l26 -15l26 15v31l-26 15l-26 -15z" fill="#eaf5fc" stroke="#e79aac" stroke-width="{sw}"/>')
        else:
            for x, y, w, h in ((500, 110, 74, 66), (644, 86, 84, 44), (790, 120, 78, 72), (510, 270, 66, 84), (786, 290, 80, 88), (560, 400, 90, 50), (710, 404, 84, 50)):
                f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#f6fbfe" stroke="#e79aac" stroke-width="5" stroke-dasharray="{r.randint(60, 120)} 26"/>')
        f.raw("</g>" + f'<rect x="{cx - 195}" y="50" width="390" height="376" rx="12" fill="none" stroke="{RED if bad else TEAL}" stroke-width="2.4"/>')
        if not bad:
            for i in range(10):
                a = 2 * P * i / 10
                f.raw(f'<path d="M{cx + 78 * math.cos(a):.0f} {238 + 78 * math.sin(a):.0f}L{cx + 122 * math.cos(a):.0f} {238 + 122 * math.sin(a):.0f}" stroke="#d2607c" stroke-width="6"/>')
            airway(f, cx, 238, 66, 8, 8, 3, 12, False)
        else:
            for a in (3.6, .5):
                f.raw(f'<path d="M{cx + 74 * math.cos(a):.0f} {238 + 74 * math.sin(a):.0f}L{cx + 116 * math.cos(a):.0f} {238 + 116 * math.sin(a):.0f}" stroke="#d2607c" stroke-width="5"/>')
            airway(f, cx, 238, 50, 22, 9, 5, 2, True)
            for i, a in enumerate((.3, 1.3, 2.4, 3.5, 4.4, 5.5)):
                f.art("neutrophil-granulocyte" if i % 2 else "t-lymphocyte", cx + 66 * math.cos(a) - 10, 238 + 66 * math.sin(a) - 10, 20, 20)
    f.lead(80, 400, 118, 260)
    f.lab(56, 414, "폐포 부착이 기도를 바깥에서 당긴다", 14, "#a63a5a")
    f.badge(462, 80, "1", RED)
    f.lead(474, 88, 590, 200)
    f.badge(828, 80, "2", AMBER)
    f.lead(816, 88, 780, 140)
    f.badge(462, 398, "3", TEAL)
    f.lead(474, 392, 634, 250)
    f.box(20, 442, 262, 80, ["1. 소기도 질환", "벽이 두껍고 염증세포가 는다", "내강이 좁다"], LRED, RED, 14)
    f.box(299, 442, 262, 80, ["2. 폐기종", "벽이 부서져 탄성 반동이 준다", "당겨 줄 부착도 사라진다"], LAMBER, AMBER, 14)
    f.box(578, 442, 262, 80, ["3. 점액", "과분비와 섬모 이상이", "내강을 막는다"], LTEAL, TEAL, 14)
    f.lab(430, 550, "세 가지가 섞이는 비율은 사람마다 다르다. 내쉴 때 기도가 일찍 닫힌다.", 14, INK, "middle")
    foot(f, 582, "모식도이며 조직 사진이 아니다. 기도와 폐포의 크기는 실제 비율이 아니다.", "염증세포만 가져왔고 나머지는 직접 그렸다.")
    f.out("B11_copd_illus.svg")


def b12():
    f = Il(860, 690, "정상 폐포와 ARDS 삼출기의 폐포")
    for x0, bad, t, c in ((20, False, "정상", TEAL), (440, True, "ARDS 삼출기", RED)):
        f.lab(x0 + 200, 34, t, 19, c, "middle")
        f.raw(f'<rect x="{x0}" y="50" width="400" height="212" fill="{"#f6e3b4" if bad else "#eaf5fc"}"/><rect x="{x0}" y="262" width="400" height="{84 if bad else 40}" fill="#fdf3e4"/>')
        if bad:
            f.raw('<path d="M440 50H840V88C780 104 720 78 640 96S500 80 440 98Z" fill="#eaf5fc"/>')
        f.raw(f'<path d="M{x0} 260H{x0 + 400}" stroke="#b58a2b" stroke-width="6"/>')
        yv = 340 if bad else 300
        f.raw(f'<rect x="{x0}" y="{yv}" width="400" height="104" fill="#fbd9d4"/>')
        for i in range(4):
            a, w = x0 + i * 100 + (7 if bad else 1), 86 if bad else 98
            cell(f, f"M{a} {yv - 4}H{a + w}V{yv + 10}H{a}Z", ENDO, "#7a2d22", 1.3)
            nuc(f, a + w / 2, yv + 3, 16, 5)
        rbcs(f, [(x0 + 40 + i * 62, yv + 44 + (i % 2) * 28) for i in range(6)], 34)
    # 정상 상피
    f.raw('<path d="M24 251H414" stroke="#7db7d6" stroke-width="4"/><path d="M22 257V249C80 248 90 236 116 236S150 248 226 249V257ZM282 257V249C330 248 340 238 360 238S390 248 418 249V257Z" fill="#f3b7c3" stroke="#8d3f57" stroke-width="1.6"/>')
    nuc(f, 116, 247, 18, 6)
    nuc(f, 360, 247, 16, 6)
    f.raw('<path d="M230 257V212Q230 202 240 202H268Q278 202 278 212V257Z" fill="#f7d9a8" stroke="#8a6420" stroke-width="1.8"/>')
    nuc(f, 254, 240, 13, 10)
    lamellar(f, 243, 218, 6)
    lamellar(f, 266, 219, 6)
    f.art("macrophage", 330, 150, 58, 60)
    # ARDS 상피
    f.raw('<path d="M442 257V249C470 248 480 238 500 238S516 248 530 250V257ZM782 257V249C800 246 820 244 838 249V257Z" fill="#f3b7c3" stroke="#8d3f57" stroke-width="1.6"/><path d="M664 257V214Q664 204 674 204H702Q712 204 712 214V257Z" fill="#f7d9a8" stroke="#8a6420" stroke-width="1.8"/>')
    nuc(f, 500, 247, 14, 6)
    nuc(f, 688, 240, 13, 10)
    f.raw('<path d="M536 250C570 232 600 246 660 240" fill="none" stroke="#c2185b" stroke-opacity=".65" stroke-width="15" stroke-linecap="round"/><path d="M718 246C740 234 760 240 780 244" fill="none" stroke="#c2185b" stroke-opacity=".65" stroke-width="13" stroke-linecap="round"/>')
    f.raw('<path d="M560 186q22 -16 50 -6q8 10 -6 12q-26 -4 -44 -6z" fill="#d9a7b4" stroke="#7d4256" stroke-width="1.4"/>')
    nuc(f, 584, 183, 8, 5, 0, "#5c4a7d")
    r = random.Random(6)
    for _ in range(46):
        x, y = 446 + r.random() * 388, 108 + r.random() * 118
        f.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(2, 4):.1f}" fill="#cf9b2e"/>')
    for x, y in ((470, 160), (640, 132), (742, 180), (556, 292), (742, 300)):
        f.art("neutrophil-granulocyte", x - 21, y - 21, 42, 42)
    f.art("macrophage", 780, 118, 52, 54)
    for x in (540, 640, 740):
        f.flow(f"M{x} 366V{280 if x != 740 else 330}", RED, 4)
    f.lab(60, 80, "폐포 공기", 15, BLUE)
    f.lab(452, 74, "남은 공기", 14, BLUE)
    f.lab(116, 226, "AT1", 14, PST, "middle", halo="#eaf5fc")
    f.lab(254, 192, "AT2", 14, "#8a6420", "middle", halo="#eaf5fc")
    f.lab(359, 142, "AM", 14, TEAL, "middle", halo="#eaf5fc")
    f.lab(220, 424, "내피가 VE-cadherin으로 붙어 있다", 14, "#a63a2a", "middle")
    f.lab(596, 168, "죽어 떨어진 AT1", 14, PST, "middle", halo="#f6e3b4")
    f.lab(590, 222, "유리막", 15, "#a3134c", "middle", halo="#f6e3b4")
    f.lab(700, 114, "단백이 많은 물", 14, AMBER, "middle", halo="#f6e3b4")
    f.lab(640, 466, "내피 틈: VE-cadherin이 안으로 들어간다", 14, "#a63a2a", "middle")
    f.lab(714, 306, "호중구", 14, PURPLE, "end", halo="#fdf3e4")
    f.box(20, 482, 262, 80, ["1. 내피가 샌다", "사람 조직에서는 대부분 이어져 있고", "연결이 느슨해진다"], LRED, RED, 13.5)
    f.box(299, 482, 262, 80, ["2. 상피가 무너진다", "AT1이 죽고 기저막이 드러난다", "물을 빼는 능력도 떨어진다"], LPURPLE, PURPLE, 14)
    f.box(578, 482, 262, 80, ["3. 폐포가 찌그러진다", "surfactant가 망가지고", "유리막이 생긴다"], LAMBER, AMBER, 14)
    f.lab(430, 596, "내피만 새서는 심한 폐포 부종이 되지 않는다. 상피까지 무너져야 한다.", 15, INK, "middle")
    foot(f, 634, "모식도이며 조직 사진이 아니다. VE-cadherin의 이동은 마우스에서 밝힌 기전이다.", "상피, 내피, 유리막은 직접 그렸다.")
    f.out("B12_illus.svg")


if __name__ == "__main__":
    run(globals())
