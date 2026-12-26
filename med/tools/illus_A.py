"""A부 삽화. 도구는 illus.py."""
from illus import *  # noqa: F403


def a07():
    f = Il(860, 960, "폐포와 surfactant: 정상, RDS, surfactant의 일생")
    f.lab(20, 32, "A. 폐포에서 벌어지는 일", 18)
    f.art("intrapulmonary-airway", 14, 60, 172, 250)
    f.raw('<circle cx="132" cy="268" r="44" fill="none" stroke="#0f5f5c" stroke-width="2.5"/>'
          '<path d="M146 226L330 100M150 308L330 408" stroke="#0f5f5c" stroke-width="1.4" stroke-dasharray="5 4"/>')
    f.lab(100, 345, "세기관지 끝의 폐포", 14, INK, "middle")
    alveolus(f, 385, 252, lambda t: 128, 8, (200, 330, 95), True)
    alveolus(f, 700, 248, lambda t: 62 + 15 * math.sin(3 * t + .6) + 9 * math.sin(5 * t + 1), 5, (215, 30), False)
    f.lab(385, 62, "정상", 18, TEAL, "middle")
    f.lab(700, 62, "RDS(호기말)", 18, RED, "middle")
    f.art("macrophage", 400, 262, 52, 56)
    f.lab(426, 252, "폐포대식세포", 14, INK, "middle")
    f.lab(385, 198, "공기", 16, BLUE, "middle")
    f.sub(385, 219, "펴진 채로 남는다", "middle")
    f.lab(700, 252, "허탈", 16, RED, "middle")
    f.lead(630, 392, 672, 290)
    f.lab(626, 408, "유리질막", 15, "#a3134c", "middle")
    f.lead(770, 392, 757, 283)
    f.lab(780, 408, "surfactant가 적은 AT2", 14, INK, "middle")
    f.lead(560, 118, 508, 170)
    f.lab(562, 112, "모세혈관", 14, RED)
    f.lead(250, 412, 290, 344)
    f.lab(246, 428, "AT1", 15, INK, "middle")
    f.lead(385, 440, 382, 378)
    f.lab(385, 456, "AT2", 15, INK, "middle")
    f.lead(520, 412, 470, 337)
    f.lab(528, 428, "surfactant 막", 15, AMBER, "middle")

    f.raw('<path d="M20 482H840" stroke="#999"/>')
    f.lab(20, 512, "B. surfactant의 일생", 18)
    f.raw('<rect x="20" y="640" width="820" height="118" fill="#dff1fb"/>')
    f.lab(36, 560, "공기", 16, BLUE)
    f.lab(36, 735, "폐포를 덮은 액체층", 13.5, "#33708f", bold=False)
    f.raw('<rect x="20" y="800" width="820" height="62" fill="#e98f8f" stroke="#333"/>')
    for i in range(17):
        f.art("erythrocyte", 30 + i * 49, 812 + (i * 7) % 15, 27, 27, 1, i * 50)
    f.lab(36, 888, "모세혈관", 14, RED)
    for x, w, nx in ((20, 170, 110), (372, 468, 640)):
        f.raw(f'<path d="M{x} 758H{nx - 40}C{nx - 20} 758 {nx - 22} 744 {nx} 744S{nx + 20} 758 {nx + 40} 758H{x + w}V784H{x}Z" fill="#f0a9ba" '
              f'stroke="#222" stroke-width="1.8"/><ellipse cx="{nx}" cy="764" rx="24" ry="11" fill="#77709f" stroke="#333"/>')
    f.lab(50, 777, "AT1", 15, INK, "middle", halo="#f0a9ba")
    f.lab(560, 777, "AT1", 15, INK, "middle", halo="#f0a9ba")
    f.raw('<rect x="20" y="785" width="820" height="13" fill="#e9dcc7" stroke="#b7a27c" stroke-width=".8"/>')
    f.art("cell-cuboid-1", 188, 642, 186, 146, stretch=True)
    for x, y, r in ((222, 760, 13), (218, 712, 16), (330, 690, 16), (340, 738, 14), (342, 655, 15)):
        lamellar(f, x, y, r)
    f.lab(281, 776, "AT2", 17, INK, "middle", halo="#f3c8d2")
    f.raw('<g transform="translate(452 668)" stroke="#a87900" stroke-width="2"><rect x="-2" y="-2" width="64" height="52" rx="4" fill="#fff3c4"/>'
          + "".join(f'<path d="M{i * 10} 0V48"/>' for i in range(7)) + "".join(f'<path d="M0 {j * 9.6:.1f}H60"/>' for j in range(6)) + "</g>")
    for i in range(82):
        lip(f, 26 + i * 10, 640, -90)
    f.art("macrophage", 672, 612, 118, 128)
    lamellar(f, 762, 702, 10)
    lamellar(f, 745, 718, 7)
    f.flow("M362 662 C390 668 415 676 444 688", AMBER)
    f.flow("M516 690 C545 690 560 676 566 652", AMBER)
    f.flow("M600 652 C622 664 640 668 672 672", GRAY, 3.5)
    f.flow("M112 652 C116 674 146 684 184 684", TEAL)
    f.lead(176, 627, 213, 700)
    f.badge(76, 594, 1, AMBER)
    f.lab(94, 599, "lamellar body", 15, AMBER)
    f.sub(40, 620, "ABCA3가 인지질을 넣는다", size=13)
    f.badge(424, 736, 2, AMBER)
    f.lab(442, 742, "tubular myelin", 15, AMBER)
    f.badge(530, 556, 3, AMBER)
    f.lab(550, 562, "표면막", 15, AMBER)
    f.sub(520, 583, "표면장력을 낮춘다", size=13)
    f.sub(520, 601, "SP-B가 펴지는 것을 돕는다", size=13)
    f.badge(46, 700, 4, TEAL)
    f.lab(64, 706, "AT2가 재활용", 15, TEAL)
    f.badge(706, 556, 4, GRAY)
    f.lab(726, 562, "대식세포가 분해", 15)
    f.sub(702, 583, "GM-CSF 신호가 필요", size=13)
    f.text(16, 920, "모식도이며 크기 비율은 실제와 다르다. 표면막은 인지질의 소수성 꼬리가 공기 쪽을 향한다.", 11.5)
    f.text(16, 940, CRED + " 폐포 단면, surfactant 막, lamellar body, tubular myelin은 직접 그렸다.", 11.5)
    f.out("A07_illus.svg")


def a03():
    f = Il(860, 560, "두피 부종 세 가지가 고이는 층")
    top = {"skin": 46, "galea": 20, "peri": 7}
    P3 = (("산류", "caput succedaneum", "skin", lambda u: 34 * math.exp(-(u / 72) ** 4), BLUE,
           ("피부 밑, 건막 위", "봉합을 넘는다", "출생 때 가장 크다")),
          ("모상건막하 출혈", "subgaleal hemorrhage", "galea", lambda u: 44 * math.exp(-(u / 104) ** 6), RED,
           ("건막과 골막 사이", "봉합을 넘는다. 계속 커질 수 있다", "저혈량 쇼크를 살핀다")),
          ("두혈종", "cephalohematoma", "peri", lambda u: 46 * max(0, 1 - ((u - 57) / 50) ** 2) ** .5, PURPLE,
           ("골막과 뼈 사이", "봉합을 넘지 않는다", "몇 시간 뒤 뚜렷, 몇 주에 걸쳐 준다")))
    for i, (name, en, layer, bulge, c, txt) in enumerate(P3):
        cx = 150 + i * 280
        us = range(-124, 125, 2)

        def edge(k, lift=True):
            order = ("peri", "galea", "skin")
            up = lift and k in order and order.index(k) >= order.index(layer)
            return [(cx + u, 232 + .0019 * u * u - top.get(k, k if isinstance(k, (int, float)) else 0) - (bulge(u) if up else 0)) for u in us]

        def band(a, b, fill, st="none", w=1):
            f.raw('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in a + b[::-1]) + f'Z" fill="{fill}" stroke="{st}" stroke-width="{w}"/>')

        def line(a, c, w):
            f.raw('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in a) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
        f.lab(cx, 38, name, 19, c, "middle")
        f.sub(cx, 58, en, "middle")
        f.raw(f'<path d="M{cx - 124} 278V330H{cx + 124}V278Q{cx} 236 {cx - 124} 278Z" fill="#f4d9d6"/>')
        for j in range(5):
            f.raw(f'<path d="M{cx - 108 + j * 46} {292 - 8 * (2 - abs(j - 2)) / 2}q12 -13 22 2q8 12 -4 20" fill="none" stroke="#d8a6a2" stroke-width="2.4" stroke-linecap="round"/>')
        sk = edge("skin")
        low = {"skin": "galea", "galea": "peri", "peri": 0}[layer]
        band(edge(layer), edge(low, False), "#fdf3dc")
        lifted = [j for j, u in enumerate(us) if bulge(u) > 1]
        lo, hi = lifted[0], lifted[-1] + 1
        band(edge(layer)[lo:hi], edge(low, False)[lo:hi], "#b3202c" if layer != "skin" else "#e58a7a")
        inner = [(x, y + 19) for x, y in sk]
        band(sk, inner, "#f2c4a2", "#8a5a3a", 1.4)
        line([(x, y + 6) for x, y in sk], "#fbe3cd", 3)
        if layer == "peri" or layer == "galea":
            band(inner, edge("galea"), "#f8e3b0")
        line(edge("galea"), TEAL, 4)
        band([(x, y + 2) for x, y in edge("galea")], [(x, y - 1) for x, y in edge("peri")] if layer != "galea" else [(x, y + 2) for x, y in edge("galea")], "#fdf3dc")
        line(edge("peri"), PURPLE, 3.6)
        b0, b1 = edge(0), edge(-24)
        for lo, hi in ((0, 60), (65, 125)):
            band(b0[lo:hi], b1[lo:hi], "#efe6d0", "#5b5140", 1.6)
            for q in range(lo + 3, hi - 2, 5):
                f.raw(f'<ellipse cx="{b0[q][0]:.0f}" cy="{b0[q][1] + 9 + 6 * (q % 2):.0f}" rx="2.6" ry="1.8" fill="#cdbf9d"/>')
        for u in range(-112, 113, 14):
            q = sk[(u + 124) // 2]
            f.raw(f'<path d="M{q[0]:.0f} {q[1]:.0f}q3 -8 9 -11" fill="none" stroke="#7b5a3c" stroke-width="1.3"/>')
        f.lead(cx, 322, cx, 247)
        f.lab(cx, 342, "봉합", 14, INK, "middle")
        f.box(cx - 124, 366, 248, 84, list(txt), {BLUE: LBLUE, RED: LRED, PURPLE: LPURPLE}[c], c, 14)
    for i, (n, c) in enumerate((("피부", "#f2c4a2"), ("건막(galea)", TEAL), ("골막", PURPLE), ("머리뼈", "#efe6d0"), ("고인 액체", "#e58a7a"), ("고인 피", "#b3202c"))):
        x = 62 + i * 132
        f.raw(f'<rect x="{x}" y="474" width="24" height="13" fill="{c}" stroke="#555" stroke-width=".8"/>')
        f.lab(x + 32, 486, n, 13.5, bold=False)
    foot(f, 524, "모식도. 층의 두께와 부종의 크기는 실제 비율이 아니다.")
    f.out("A03_illus.svg")


def a08():
    f = Il(860, 840, "신생아 기흉과 공기누출이 번지는 길")
    f.lab(20, 32, "A. 흉강에 공기가 고이면", 18)
    f.lab(195, 66, "정상", 17, TEAL, "middle")
    f.lab(625, 66, "왼쪽 기흉", 17, RED, "middle")
    put(f, "healthy-lung", 45, 80, 300)
    g = put(f, "pneumothorax", 470, 80, 310)
    f.lab(*g(83, 74), "흉막강의", 14, BLUE, "middle")
    f.lab(*g(83, 79), "공기", 14, BLUE, "middle")
    f.lab(*g(67, 52), "눌린 폐", 14, INK, "middle")
    f.lead(806, 116, *g(72, 27))
    f.badge(812, 112, "1", RED)
    f.lead(812, 262, *g(92, 47))
    f.badge(818, 262, "2", RED)
    f.raw(f'<path d="M{g(70, 97)[0]:.0f} {g(70, 97)[1]:.0f}H{g(36, 97)[0]:.0f}" stroke="{RED}" stroke-width="5" marker-end="url(#m{RED[1:]})"/>')
    f.lab(g(52, 100)[0], g(52, 100)[1] + 22, "압력이 커지면 종격동이 반대쪽으로 밀린다", 14, RED, "middle")
    f.box(20, 470, 400, 84, ["긴장성이면 갑자기 나타난다", "산소포화도·심박수·혈압이 떨어진다", "한쪽 호흡음이 작고 심음 위치가 옮겨 간다"], LRED, RED, 14)
    f.box(440, 470, 400, 84, ["바늘 흡인 자리(갈비뼈 위쪽 모서리를 따라)", "① 둘째 갈비사이, 쇄골중간선", "② 넷째 갈비사이, 앞겨드랑선"], LBLUE, BLUE, 14)
    f.raw('<path d="M20 578H840" stroke="#999"/>')
    f.lab(20, 608, "B. 공기가 새는 길", 18)
    f.art("intrapulmonary-airway", 26, 622, 110, 160)
    f.raw(f'<path d="M106 742l9 -12l5 13l12 -7l-5 13l12 6l-14 4l1 13l-10 -9l-10 8l1 -13l-12 -5Z" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    f.box(176, 672, 150, 58, ["폐포가 터진다"], LRED, RED, 15)
    f.box(368, 672, 164, 58, ["간질의 공기", "PIE"], LAMBER, AMBER, 15)
    f.arrow([(326, 701), (366, 701)], RED, 3)
    for y, t, s in ((622, "흉막강", "기흉"), (680, "종격동", "종격동기종"), (738, "심막강", "심막기종")):
        f.box(612, y, 228, 46, [f"{t} → {s}"], LBLUE, BLUE, 15)
        f.arrow([(532, 701), (572, 701), (572, y + 23), (610, y + 23)] if y != 680 else [(532, 701), (610, 701)], BLUE, 3)
    foot(f, 808, "모식도. 갈비뼈와 바늘 자리는 어림이며 시술 그림이 아니다. 성인 폐 모양의 소재를 썼다.", "화살표와 표시는 직접 그렸다.")
    f.out("A08_illus.svg")


def a10():
    f = Il(860, 860, "bilirubin이 만들어져 나가는 길과 막히는 자리")
    f.lab(20, 32, "bilirubin의 길", 18)
    # 혈관
    f.tube("M196 168H560", "#e98f8f", "#f7c4c0", 74)
    f.art("macrophage", 40, 84, 150, 160)
    f.art("erythrocyte", 74, 108, 40, 40)
    f.art("erythrocyte", 116, 184, 32, 32, .75)
    f.badge(52, 78, "1", RED)
    f.lab(72, 84, "만든다", 16, RED)
    f.sub(24, 268, "heme → biliverdin + CO + 철")
    f.sub(24, 288, "biliverdin → 간접형 bilirubin")
    f.raw(f'<path d="M150 170H226" stroke="{AMBER}" stroke-width="4" marker-end="url(#m{AMBER[1:]})"/>')

    def bili(x, y, c="#f2b600"):
        f.raw(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}" stroke="#7a5a00" stroke-width="1.2"/>')
    for x, y in ((268, 158), (352, 184), (436, 156), (512, 182)):
        f.raw(f'<path d="M{x - 22} {y}c-3 -17 14 -21 22 -12c9 -9 27 -4 22 12c-3 14 -40 14 -44 0Z" fill="#cfe0f5" stroke="{BLUE}" stroke-width="1.4"/>')
        bili(x, y + 3)
    bili(306, 188)
    f.badge(262, 108, "2", AMBER)
    f.lab(282, 114, "albumin에 붙어 간으로 간다", 16, AMBER)
    # 뇌
    f.art("brain-1", 214, 330, 176, 134)
    f.flow("M306 204V318", RED)
    bili(306, 252)
    f.lab(322, 262, "붙지 않은(유리) bilirubin만", 14, RED)
    f.lab(322, 282, "뇌로 들어간다", 14, RED)
    # 간
    g = put(f, "liver", 556, 66, 288)
    f.badge(586, 50, "3", BLUE)
    f.lab(606, 56, "섭취와 포합", 16, BLUE)
    f.lab(*g(40, 42), "UGT1A1", 17, "#fff", "middle", halo="#5d3440")
    f.lab(*g(40, 53), "간접형 → 직접형", 14, "#fff", "middle", False, "#5d3440")
    # 담관
    f.tube("M664 304V420C664 450 650 462 628 470", "#6aa84f", "#b6d7a8", 15)
    f.raw('<ellipse cx="706" cy="372" rx="20" ry="33" fill="#7db55e" stroke="#333" stroke-width="1.6"/>')
    f.tube("M702 342C698 330 684 330 668 336", "#6aa84f", "#b6d7a8", 9)
    f.badge(748, 352, "4", TEAL)
    f.lab(768, 358, "배설", 16, TEAL)
    f.sub(740, 380, "MRP2, 담관")
    # 장
    f.art("intestine", 474, 458, 220, 236)
    f.badge(718, 506, "5", PURPLE)
    f.lab(738, 512, "장간순환", 16, PURPLE)
    f.sub(706, 534, "β-glucuronidase가")
    f.sub(706, 553, "포합을 떼면 다시")
    f.sub(706, 572, "흡수되어 간으로")
    f.flow("M480 520C420 470 440 330 556 262", PURPLE)
    f.flow("M584 692V728", "#444444") if False else f.arrow([(584, 694), (584, 726)], AMBER, 4)
    f.lab(600, 722, "대변으로 나간다", 14, AMBER)
    rows = (("1", RED, "생산이 는다", "용혈, G6PD 결핍, 두혈종·멍"), ("2", AMBER, "유리형이 는다", "낮은 albumin, 패혈증"),
            ("3", BLUE, "포합이 준다", "신생아의 미숙, Gilbert, Crigler-Najjar"), ("4", TEAL, "배설이 막힌다", "담도폐쇄 (직접형이 오른다)"),
            ("5", PURPLE, "재흡수가 는다", "섭취 부족, 늦은 대변"))
    f.lab(24, 506, "막히는 자리", 16)
    for i, (n, c, a, b) in enumerate(rows):
        y = 536 + i * 54
        f.badge(38, y, n, c)
        f.lab(60, y + 1, a, 15, c)
        f.sub(60, y + 21, b)
    f.box(360, 744, 480, 50, ["출생 때 UGT1A1 활성은 성인의 1% 미만, 약 3개월에 성인 수준이 된다"], LBLUE, BLUE, 13.5)
    foot(f, 826, "모식도. 장기의 크기와 자리는 실제 비율이 아니다.", "혈관, albumin, 담관은 직접 그렸다.")
    f.out("A10_illus.svg")


def wave(f, x, y, rev, c):
    """하행대동맥 혈류 파형. rev면 이완기에 거꾸로 흐른다."""
    f.raw(f'<path d="M{x} {y - 50}V{y + 26}M{x} {y}H{x + 170}" stroke="#666" stroke-width="1.2" fill="none"/>')
    d = 15 if rev else -9
    p = f"M{x} {y + d}"
    for i in range(2):
        a = x + i * 84
        p += f"L{a + 6} {y + d}C{a + 14} {y - 58} {a + 24} {y - 58} {a + 34} {y + d}C{a + 44} {y + d * (1.4 if rev else 1.2)} {a + 60} {y + d} {a + 84} {y + d}"
    f.raw(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>')


def a13():
    f = Il(860, 800, "동맥관 좌우단락이 폐와 온몸에 주는 영향")
    f.lab(430, 32, "큰 동맥관: 대동맥의 피가 폐동맥으로 샌다", 18, INK, "middle")
    g = put(f, "heart-chambers-visible", 268, 70, 300)
    a, b = g(66, 11), g(76, 21)
    f.tube(f"M{a[0]:.0f} {a[1]:.0f}C{a[0] + 26:.0f} {a[1] + 2:.0f} {b[0] + 4:.0f} {b[1] - 26:.0f} {b[0]:.0f} {b[1]:.0f}", "#9b6bb8", "#d3b8e2", 20)
    f.flow(f"M{a[0]:.0f} {a[1]:.0f}C{a[0] + 26:.0f} {a[1] + 2:.0f} {b[0] + 4:.0f} {b[1] - 26:.0f} {b[0]:.0f} {b[1] + 6:.0f}", RED, 4)
    f.lead(530, 74, 498, 122)
    f.lab(534, 74, "동맥관", 16, PURPLE)
    for p, t in (((36, 14), "대동맥"), ((62, 23), "폐동맥"), ((18, 52), "RA"), ((40, 66), "RV"), ((68, 45), "LA"), ((74, 66), "LV")):
        q = g(*p)
        f.lab(q[0], q[1], t, 14, INK, "middle")
    # 폐
    f.art("lung", 640, 96, 190, 190)
    f.flow("M536 158C580 158 604 160 640 168", RED, 7)
    f.flow("M650 246C614 262 590 250 552 236", RED, 7)
    f.lab(596, 144, "Qp ↑", 15, RED, "middle")
    f.lab(604, 284, "늘어난 환류", 14, RED, "middle")
    f.lab(735, 84, "폐: 피가 넘친다", 16, RED, "middle")
    f.box(600, 306, 240, 104, ["LA·LV 용적 부하", "LA/Ao ↑, 좌심실 박출량 ↑", "폐부종, 유순도 ↓", "빈호흡·무호흡·호흡기 의존"], LRED, RED, 14)
    # 온몸
    f.lab(130, 84, "온몸: 피가 모자란다", 16, BLUE, "middle")
    f.art("small-intestine", 20, 104, 118, 122)
    f.art("kidney-1", 154, 104, 86, 122)
    f.lab(78, 248, "장", 14, INK, "middle")
    f.lab(196, 248, "콩팥", 14, INK, "middle")
    f.raw(f'<path d="M386 84C350 44 290 60 248 134" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#m{BLUE[1:]})"/>')
    f.lab(312, 54, "Qs ↓", 15, BLUE, "middle")
    f.box(20, 306, 240, 104, ["이완기 도류(steal)", "이완기압 ↓, 맥압 ↑", "장·콩팥 관류 ↓", "핍뇨, 수유 불내성"], LBLUE, BLUE, 14)
    f.raw('<path d="M20 494H840" stroke="#999"/>')
    f.lab(20, 524, "하행대동맥의 혈류(도플러 모양)", 17)
    f.lab(130, 556, "정상", 15, TEAL, "middle")
    f.lab(390, 556, "큰 단락", 15, RED, "middle")
    wave(f, 46, 640, False, TEAL)
    wave(f, 306, 640, True, RED)
    f.sub(130, 690, "이완기에도 앞으로 흐른다", "middle")
    f.sub(390, 690, "이완기에 줄거나 거꾸로 흐른다", "middle")
    f.box(540, 548, 300, 116, ["단락이 있으면", "좌심실 박출량 = 폐혈류(Qp)", "우심실 박출량 = 온몸 혈류(Qs)", "(심방 사이 단락이 없다면)"], LPURPLE, PURPLE, 14)
    f.text(430, 728, "좌심실 박출량이 많아도 온몸 혈류는 모자랄 수 있다. 늘어난 몫이 폐로 돌아가기 때문이다.", 14, INK, "middle")
    foot(f, 768, "모식도. 파형은 모양만 보인 것이며 측정값이 아니다.", "동맥관, 화살표, 파형은 직접 그렸다.")
    f.out("A13_illus.svg")


if __name__ == "__main__":
    run(globals())
