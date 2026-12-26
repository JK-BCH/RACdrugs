"""A부 삽화 2(A12, A14, A16, A18, A23, A24, A25). 도구는 illus.py."""
import random

from illus import *  # noqa: F403


def a12():
    f = Il(860, 830, "튼튼한 장벽과 미숙아의 장벽, NEC로 가는 길")
    f.lab(215, 34, "성숙한 장벽", 19, TEAL, "middle")
    f.lab(645, 34, "미숙한 장벽 → NEC", 19, RED, "middle")
    for x0, bad in ((20, False), (450, True)):
        f.raw(f'<rect x="{x0}" y="50" width="390" height="180" fill="#fdf6e3"/>')
        mh = 16 if bad else 54
        f.raw(f'<rect x="{x0}" y="{246 - mh - 10}" width="390" height="{mh + 14}" fill="#bfe0ec" opacity=".85"/>')
        f.raw(f'<rect x="{x0}" y="336" width="390" height="138" fill="#fbe9e6"/>')
        f.raw(f'<rect x="{x0}" y="331" width="390" height="7" fill="#cfe6f2" stroke="#8ab" stroke-width=".8"/>')
        gob = (7,) if bad else (2, 6, 10)
        gone = (3, 4, 9) if bad else ()
        for i in range(13):
            x = x0 + 1 + i * 30
            if i in gone:
                continue
            f.art("gobelet-cell-1" if i in gob else "cell-column-1", x, 244, 29, 90, stretch=True)
            if i < 12 and i + 1 not in gone:
                f.raw(f'<rect x="{x + 26}" y="250" width="7" height="10" rx="2" fill="{"#fff" if bad else "#2b8a3e"}" stroke="#2b8a3e" stroke-width="1.3" '
                      f'{"stroke-dasharray=" + chr(34) + "2 2" + chr(34) if bad else ""}/>')
            if i not in gob and (bad or i in (4, 11)):   # TLR4
                f.raw(f'<path d="M{x + 14} 246v-9m0 0l-5 -7m5 7l5 -7" stroke="{RED}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
        if bad:   # 죽어 떨어지는 세포
            for x, y, r in ((x0 + 98, 286, 16), (x0 + 128, 262, 13), (x0 + 112, 316, 10), (x0 + 280, 290, 14)):
                f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9a7b4" stroke="#7d4256" stroke-width="1.4"/>'
                      + "".join(f'<circle cx="{x + r * .4 * math.cos(k * 2):.1f}" cy="{y + r * .4 * math.sin(k * 2):.1f}" r="{r * .22:.1f}" fill="#5c4a7d"/>' for k in range(3)))
        f.tube(f"M{x0 + 16} 440H{x0 + 374}", "#e98f8f", "#f7c4c0", 20 if bad else 38)
        for i in range(5 if bad else 10):
            f.art("erythrocyte", x0 + 22 + i * (74 if bad else 36), 432 if bad else 430, 16 if bad else 21, 16 if bad else 21, 1, i * 40)

    def bug(x, y, a, s=1):
        f.raw(f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M-15 0q-8 -7 -14 0t-13 1" fill="none" stroke="#5d6d1e" stroke-width="1.6"/>'
              '<rect x="-15" y="-7" width="30" height="14" rx="7" fill="#c8d35a" stroke="#4d5a18" stroke-width="1.5"/><circle cx="-5" cy="-1" r="2" fill="#8b9a2c"/>'
              '<circle cx="4" cy="1.5" r="2" fill="#8b9a2c"/></g>')
    for x, y, a in ((60, 92, 20), (142, 76, -15), (228, 104, 8), (318, 84, -30), (374, 118, 12)):
        bug(x, y, a)
    for x, y, a in ((486, 88, 15), (560, 112, -10), (640, 76, 28), (706, 128, -25), (786, 90, 10), (522, 150, 0), (610, 172, 12), (752, 176, -14),
                    (556, 228, 70), (566, 354, 84), (610, 382, 30), (732, 232, 84), (738, 364, 70)):
        bug(x, y, a)
    f.art("neutrophil-granulocyte", 660, 352, 44, 44)
    f.art("macrophage", 480, 352, 54, 56)
    f.lab(36, 72, "장 안", 14, AMBER)
    f.lab(466, 72, "장 안", 14, AMBER)
    f.lab(215, 206, "두꺼운 점액층", 15, "#1d6a86", "middle", halo="#d4ebf3")
    f.lead(806, 204, 806, 232)
    f.lab(806, 198, "얇은 점액", 14, "#1d6a86", "middle")
    f.lab(215, 364, "goblet 세포 많음 · 단단한 tight junction", 14, INK, "middle")
    f.lab(215, 388, "TLR4 적음", 14, INK, "middle")
    f.lab(215, 472, "관류 유지", 14, RED, "middle")
    f.lab(776, 398, "세균 이동", 14, "#5d6d1e", "middle")
    f.lab(645, 472, "내피 TLR4 → eNOS ↓ → 관류 ↓", 14, RED, "middle")
    y = 500
    for x, w, L, a, b in ((20, 262, ["1. 장벽이 약하다", "goblet 세포 적고 점액이 얇다", "tight junction이 미숙하다"], LAMBER, AMBER),
                          (299, 262, ["2. TLR4가 많다", "그람음성균이 켠다", "상피가 죽고 회복이 늦다"], LRED, RED),
                          (578, 262, ["3. 관류가 떨어진다", "내피 TLR4가 eNOS를 줄인다", "(마우스 연구)"], LPURPLE, PURPLE)):
        f.box(x, y, w, 76, L, a, b, 14)
    f.box(20, 594, 820, 40, ["모유: TLR4 신호를 억제하고, nitrate로 장 관류를 돕는다(실험 근거)"], LTEAL, TEAL, 14)
    f.raw('<path d="M20 656H840" stroke="#999"/>')
    f.art("healthy-colon-3d", 26, 664, 88, 112)
    f.lab(136, 700, "잘 생기는 곳은 회장 끝과 결장이다", 15)
    f.sub(136, 722, "괴사한 장에 여러 병변이 이어진다")
    f.box(470, 678, 370, 62, ["SIP(자발 장천공)는 다르다", "구멍 하나, 둘레에 넓은 괴사가 없다"], "#f4f6f8", GRAY, 14)
    foot(f, 796, "모식도. 빨간 Y 모양이 TLR4, 초록 이음매가 tight junction이다. 크기와 수는 실제 비율이 아니다.", "점액, 세균, 수용체, 이음매는 직접 그렸다.")
    f.out("A12_illus.svg")


def coronal(f, cx, cy, s, grade):
    """미숙아 뇌의 관상단면(직접 그림). grade 1–4."""
    f.raw(f'<g transform="translate({cx} {cy}) scale({s})">')
    half = "M0 -72C-18 -88 -66 -86 -86 -46C-100 -14 -96 14 -78 24C-70 28 -68 34 -76 42C-74 66 -44 78 -24 66C-14 58 -8 56 0 58"
    for m in ("", ' transform="scale(-1 1)"'):
        f.raw(f'<g{m}><path d="{half}Z" fill="#fbf3e4"/><path d="{half}" fill="none" stroke="#5d5148" stroke-width="9"/>'
              f'<path d="{half}" fill="none" stroke="#e3c3bb" stroke-width="7"/>'
              '<ellipse cx="-22" cy="14" rx="17" ry="15" fill="#e9cfc6" stroke="#b7958a"/><ellipse cx="-48" cy="6" rx="10" ry="19" fill="#efd9d1" stroke="#b7958a" transform="rotate(14 -48 6)"/></g>')
    f.raw('<path d="M0 -76V-34" stroke="#5d5148" stroke-width="3"/><path d="M-24 -30Q0 -40 24 -30" fill="none" stroke="#d8c3a4" stroke-width="7" stroke-linecap="round"/>'
          '<ellipse cx="0" cy="16" rx="2.6" ry="12" fill="#cfe6f5" stroke="#578"/>')
    thin = "M-4 -22C-16 -27 -32 -30 -43 -25C-37 -19 -20 -13 -8 -3C-4 -7 -3 -15 -4 -22Z"
    big = "M-3 -26C-20 -40 -48 -44 -60 -30C-58 -14 -32 -2 -9 8C-3 2 -2 -16 -3 -26Z"
    for side, m in ((-1, ""), (1, ' transform="scale(-1 1)"')):
        g3 = grade == 3 or (grade == 4 and side < 0)
        f.raw(f'<g{m}><path d="{big if g3 else thin}" fill="{"#a81e2a" if g3 else "#cfe6f5"}" stroke="#345" stroke-width="1.4"/>')
        if grade == 4 and side < 0:
            f.raw('<path d="M-52 -40C-64 -46 -74 -44 -80 -32C-84 -18 -80 -4 -68 2C-62 -8 -60 -20 -52 -40Z" fill="#7c1420" stroke="#4d0b13"/>'
                  '<path d="M-58 -30L-76 -34M-60 -22L-78 -20M-61 -14L-74 -6" stroke="#d8606c" stroke-width="1.6"/>')
        if grade == 2 and side < 0:
            f.raw('<path d="M-42 -25C-37 -19 -20 -13 -8 -3C-6 -8 -5 -10 -6 -14C-16 -18 -28 -24 -42 -25Z" fill="#a81e2a"/>')
        c = "#a81e2a" if side < 0 else "#c9b3dd"
        if not (g3 and side > 0):
            f.raw(f'<ellipse cx="-33" cy="-12" rx="{10 if side < 0 else 8}" ry="{6 if side < 0 else 4.4}" fill="{c}" stroke="#5a3a6a" stroke-width="1" transform="rotate(28 -33 -12)"/>')
        f.raw("</g>")
    f.raw("</g>")


def a14():
    f = Il(860, 790, "GM 혈관이 약한 까닭과 IVH의 등급")
    f.lab(20, 32, "A. 배아바탕질(GM)의 혈관은 약하다", 18)
    for x0, ok, t, c in ((40, True, "성숙한 뇌혈관", TEAL), (460, False, "GM의 혈관", RED)):
        f.lab(x0 + 180, 66, t, 16, c, "middle")
        if ok:
            for i in range(9):
                for y, r in ((106, 180), (210, 0)):
                    x = x0 + 20 + i * 40
                    f.raw(f'<g transform="translate({x} {y}) rotate({r})"><path d="M-17 0C-17 -7 17 -7 17 0C12 5 6 6 4 26H-4C-6 6 -12 5 -17 0Z" fill="#cfe3a8" stroke="#6d8a35" stroke-width="1.2"/></g>')
        f.raw(f'<rect x="{x0}" y="118" width="360" height="80" fill="#e98f8f"/>')
        for y in (112, 193):
            f.raw(f'<rect x="{x0}" y="{y}" width="360" height="{9}" fill="#f3b7c3" stroke="#8d3f57" stroke-width="1.2"/>')
            for i in range(5):
                f.raw(f'<ellipse cx="{x0 + 40 + i * 72}" cy="{y + 4.5}" rx="13" ry="4" fill="#6f679b"/>')
        for y in (109.5, 204.5):
            f.raw(f'<path d="M{x0} {y}H{x0 + 360}" stroke="#b58a2b" stroke-width="{4 if ok else 1.6}" {"" if ok else "stroke-dasharray=" + chr(34) + "10 9" + chr(34)}/>')
        for i in ((0, 1, 2, 3) if ok else (2,)):
            for y, d in ((109, -1), (205, 1)):
                if not ok and d > 0:
                    continue
                x = x0 + 48 + i * 88
                f.raw(f'<path d="M{x - 34} {y}C{x - 14} {y + d * 2} {x - 12} {y + d * 12} {x} {y + d * 12}S{x + 14} {y + d * 2} {x + 34} {y}Z" fill="#8a6bbd" stroke="#4b3570" stroke-width="1.2"/>')
        for i in range(12):
            f.art("erythrocyte", x0 + 8 + i * 29, 134 + (i * 23) % 42, 20, 20, 1, i * 50)
    for x, y in ((556, 104), (548, 92), (570, 90), (700, 214), (712, 226), (688, 228), (704, 240)):
        f.art("erythrocyte", x, y, 16, 16)
    f.lead(110, 250, 100, 222)
    f.lab(60, 266, "별아교세포 말단(GFAP)", 14, "#5b752b")
    f.lead(288, 250, 312, 212)
    f.lab(250, 266, "주피세포", 14, PURPLE)
    f.lead(392, 250, 388, 206)
    f.lab(340, 266, "기저막", 14, AMBER)
    f.lab(640, 266, "주피세포·fibronectin·GFAP이 적다 → 새기 쉽다", 14, RED, "middle")
    f.sub(430, 292, "GM은 34–36주면 거의 사라진다. 그 뒤에는 IVH가 드물다.", "middle")
    f.raw('<path d="M20 310H840" stroke="#999"/>')
    f.lab(20, 340, "B. 등급: 앞에서 본 뇌의 단면", 18)
    T = (("1등급", "GM 안에만", "", TEAL), ("2등급", "뇌실로 들어가지만", "뇌실이 늘지 않는다", BLUE),
         ("3등급", "뇌실을 채우고", "처음부터 늘린다", AMBER), ("PVHI(이른바 4등급)", "뇌실 옆 백질의", "정맥 출혈경색", RED))
    for i, (a, b, d, c) in enumerate(T):
        cx = 118 + i * 208
        f.lab(cx, 374, a, 16, c, "middle")
        coronal(f, cx, 474, .98, i + 1)
        f.lab(cx, 578, b, 14, INK, "middle")
        f.lab(cx, 598, d, 14, INK, "middle")
    f.lead(208, 410, 151, 461)
    f.lab(212, 406, "GM", 13.5, PURPLE, "middle")
    f.box(20, 626, 400, 84, ["4등급은 3등급이 번진 것이 아니다", "GM의 피가 말단정맥 배출을 막는다", "→ 백질 울혈 → 정맥경색"], LRED, RED, 14)
    f.box(440, 626, 400, 84, ["그림의 색", "하늘색: 뇌척수액  ·  붉은색: 피", "연보라: 피가 없는 쪽의 GM"], "#f4f6f8", GRAY, 14)
    foot(f, 746, "모식도. 실제 초음파나 MRI 영상이 아니며 크기는 과장했다. 3등급을 빼고는 한쪽에만 병변을 그렸다.",
         "적혈구만 가져왔고 나머지는 모두 직접 그렸다.")
    f.out("A14_illus.svg")


def fundus(f, cx, cy, R, reach, seed, new=False):
    """오른눈 망막을 정면에서 본 그림. reach는 혈관이 닿는 범위(가장 먼 귀쪽까지를 1로)."""
    rnd = random.Random(seed)
    f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#f6d3b0" stroke="#8a5a3a" stroke-width="1.6"/>')
    ox, oy, far = cx + R * .3, cy, R * 1.3
    lim = reach * far
    f.raw(f'<clipPath id="c{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{R - 2}"/></clipPath><g clip-path="url(#c{cx}{cy})">'
          f'<circle cx="{ox}" cy="{oy}" r="{lim}" fill="#f0a26a"/>')

    def grow(x, y, a, w, c, n):
        d = "M%.1f %.1f" % (x, y)
        for _ in range(60):
            a += rnd.uniform(-.16, .16)
            x, y = x + 4 * math.cos(a), y + 4 * math.sin(a)
            if math.dist((x, y), (ox, oy)) > lim - 2 or math.dist((x, y), (cx, cy)) > R - 3:
                break
            d += "L%.1f %.1f" % (x, y)
            if n and rnd.random() < .13:
                grow(x, y, a + rnd.choice((-1, 1)) * rnd.uniform(.45, .8), w * .66, c, n - 1)
        f.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    for k, a in enumerate((-2.2, -2.45, 2.2, 2.45, -.7, -.95, .7, .95, 3.05, -2.8, 2.8)):
        grow(ox, oy, a, 2.6 if k < 8 else 1.7, "#b3131f" if k % 2 == 0 else "#355c9c", 3)
    if new:
        f.raw(f'<circle cx="{ox}" cy="{oy}" r="{lim}" fill="none" stroke="#fff0e2" stroke-width="6"/><circle cx="{ox}" cy="{oy}" r="{lim}" fill="none" stroke="#c2574a" stroke-width="2"/>')
        for i in range(26):
            a = 2.05 + i * .085
            x, y = ox + lim * math.cos(a), oy + lim * math.sin(a)
            f.raw(f'<path d="M{x:.1f} {y:.1f}q{rnd.uniform(-9, 3):.1f} {rnd.uniform(-9, 9):.1f} {8 * math.cos(a):.1f} {8 * math.sin(a):.1f}q{rnd.uniform(-5, 5):.1f} '
                  f'{rnd.uniform(-7, 7):.1f} {rnd.uniform(-3, 6):.1f} {rnd.uniform(-7, 7):.1f}" fill="none" stroke="#d0021b" stroke-width="1.7"/>')
    f.raw(f'</g><circle cx="{ox}" cy="{oy}" r="{R * .085:.1f}" fill="#fff3c9" stroke="#a87900"/><circle cx="{cx - R * .12}" cy="{cy}" r="{R * .06:.1f}" fill="#a3532a" opacity=".7"/>')


def a16():
    f = Il(860, 780, "망막혈관이 자라는 차례와 ROP의 두 단계")
    f.lab(20, 32, "A. 정상: 시신경유두에서 가장자리로", 18)
    g = put(f, "eye-crosssection", 24, 58, 262)
    f.lab(*g(22, 104), "수정체 쪽", 13.5, INK, "middle")
    f.lead(230, 60, *g(77, 40))
    f.lab(200, 52, "망막혈관", 14, RED, "middle")
    f.lead(262, 262, *g(80, 56))
    f.lab(262, 280, "시신경유두", 14, AMBER, "middle")
    for cx, r, t, s in ((410, .3, "16주에 시작", 3), (585, .66, "자라는 중", 8), (760, 1.03, "약 40주에 완성", 5)):
        fundus(f, cx, 166, 76, r, s)
        f.lab(cx, 268, t, 15, TEAL, "middle")
    f.arrow([(490, 166), (505, 166)], TEAL, 4)
    f.arrow([(665, 166), (680, 166)], TEAL, 4)
    f.sub(338, 84, "귀쪽", "start", 12.5)
    f.sub(482, 84, "코쪽", "end", 12.5)
    f.lab(585, 296, "코쪽은 유두에서 가까워 먼저 닿고, 귀쪽 끝이 마지막이다", 14, INK, "middle")
    f.raw('<path d="M20 320H840" stroke="#999"/>')
    f.lab(20, 350, "B. 일찍 태어나면: ROP의 두 단계", 18)
    fundus(f, 150, 476, 98, .52, 11)
    fundus(f, 430, 476, 98, .52, 11, True)
    f.lab(150, 602, "1단계: 멈춘다", 16, BLUE, "middle")
    f.lab(430, 602, "2단계: 비정상으로 자란다", 16, RED, "middle")
    f.lab(94, 432, "혈관 없는", 14, INK, "middle", halo="#f6d3b0")
    f.lab(90, 450, "망막", 14, INK, "middle", halo="#f6d3b0")
    f.arrow([(262, 476), (318, 476)], RED, 5)
    f.lead(560, 420, 384, 446)
    f.lab(566, 418, "경계의 융기와 신생혈관", 14, RED)
    # 박리
    f.raw('<path d="M620 452C600 590 800 590 780 452" fill="none" stroke="#7d2946" stroke-width="9" stroke-linecap="round"/>'
          '<path d="M628 456C616 522 650 500 676 524C692 540 700 552 704 552C712 548 716 536 728 522C752 500 784 520 772 456" fill="#fbe7c8" stroke="#e08a5b" stroke-width="5"/>')
    f.lab(700, 480, "망막박리", 15, RED, "middle")
    f.sub(700, 602, "심하면 떨어진다(옆에서 본 단면)", "middle")
    f.arrow([(540, 490), (606, 490)], RED, 5)
    f.box(20, 624, 262, 66, ["산소가 늘고", "산모에게서 오던 인자가 끊긴다"], LBLUE, BLUE, 14)
    f.box(299, 624, 262, 66, ["대사는 커지는데 혈관이 모자라", "저산소 → 성장인자 ↑"], LRED, RED, 14)
    f.box(578, 624, 262, 66, ["PMA 약 30주에 시작", "36–38주에 가장 심하다"], LAMBER, AMBER, 14)
    foot(f, 736, "모식도. 오른눈을 정면에서 본 모양이고 혈관의 갈래는 임의로 그렸다. 실제 안저 사진이 아니다.", "망막 그림과 박리 단면은 직접 그렸다.")
    f.out("A16_illus.svg")


RP, BP, PP, MP = "#e8644f", "#7fb0d6", "#a98acb", "#d98299"


def heart4(f, x, y, s=1, asd=False, vsd=False, pda=False, load=(), pafill=BP, dao=RP, la=RP, thickrv=False, lv=RP, aa=RP):
    """앞에서 본 네 방 심장 모식도(직접 그림). 큰 혈관은 심방 뒤로 지나게 그려 중격이 보이게 한다. 폭 약 240, 높이 약 310."""
    hi = {RP: "#f7a99b", BP: "#c4dcee", PP: "#d6c4ea", MP: "#f0c0cc"}
    f.raw(f'<g transform="translate({x} {y}) scale({s})">')
    f.tube("M196 66C222 78 226 110 226 150V306", dao, hi[dao], 22)
    f.tube("M58 34V120", BP, hi[BP], 24)
    f.tube("M58 176V306", BP, hi[BP], 24)
    f.tube("M128 214C112 150 104 100 106 74C110 30 176 28 198 66", aa, hi[aa], 24)
    for a in (128, 148, 168):
        f.tube(f"M{a} 40V14", aa, hi[aa], 9)
    if pda:
        f.tube("M172 104C186 98 200 90 210 82", PP, hi[PP], 15)
    f.tube("M96 214C112 170 128 130 142 108L186 108", pafill, hi.get(pafill, "#c4dcee"), 22)
    f.tube("M142 108C120 110 100 104 84 98", pafill, hi.get(pafill, "#c4dcee"), 16)
    for yy in (134, 156):
        f.tube(f"M196 {yy}H246", RP, hi[RP], 11)
    f.raw('<path d="M34 128C30 118 60 112 112 120C160 112 208 116 208 134C216 170 214 186 212 200C214 250 180 300 138 312C80 306 34 262 30 206C24 180 28 150 34 128Z" fill="#eeb0b4" stroke="#7a3b42" stroke-width="2"/>')
    st = 'stroke="#7a3b42" stroke-width="1.6"'
    grow = {k: 5 if k in load else 0 for k in ("RA", "LA", "RV", "LV")}
    a = grow["RA"]
    f.raw(f'<path d="M{44 - a} {132}C60 {124 - a} 100 126 112 132V184C100 192 60 192 {44 - a} 182Z" fill="{BP}" {st}/>')
    a = grow["LA"]
    f.raw(f'<path d="M126 132C150 {124 - a} 184 124 {198 + a} 134V182C184 192 150 192 126 184Z" fill="{la}" {st}/>')
    a = -8 if thickrv else grow["RV"]
    f.raw(f'<path d="M{44 - a} 200C70 194 100 196 111 202V250C112 270 112 280 106 {284 + a}C70 {272 + a} {42 - a} 240 {44 - a} 200Z" fill="{BP}" {st}/>')
    a = grow["LV"]
    f.raw(f'<path d="M127 202C150 194 180 196 {196 + a} 202C{198 + a} 244 170 {282 + a} 138 {296 + a}C130 280 127 262 127 250Z" fill="{lv}" {st}/>')
    for p in ("M56 191L78 200L100 191", "M138 191L160 200L184 191"):
        f.raw(f'<path d="{p}" fill="none" stroke="#fff" stroke-width="5"/><path d="{p}" fill="none" stroke="#7a3b42" stroke-width="2"/>')
    if asd:
        f.raw(f'<rect x="109" y="146" width="20" height="22" fill="{PP}"/><path d="M111 146H127M111 168H127" stroke="#7a3b42" stroke-width="2"/>')
    if vsd:
        f.raw(f'<rect x="108" y="214" width="22" height="22" fill="{PP}"/><path d="M111 214H127M111 236H127" stroke="#7a3b42" stroke-width="2"/>')
    f.raw("</g>")
    return lambda px, py: (x + s * px, y + s * py)


def cham(f, g, size=14):
    for p, t in (((66, 164), "RA"), ((168, 164), "LA"), ((76, 236), "RV"), ((158, 244), "LV")):
        f.lab(*(round(q, 1) for q in g(*p)), t, size, INK, "middle")


def fl(f, g, pts, c, w=4):
    a, b, d, e = (g(*p) for p in pts)
    f.flow(f"M{a[0]:.0f} {a[1]:.0f}C{b[0]:.0f} {b[1]:.0f} {d[0]:.0f} {d[1]:.0f} {e[0]:.0f} {e[1]:.0f}", c, w)


def a18():
    f = Il(860, 640, "좌우단락 세 가지의 자리와 나타나는 때")
    f.lab(430, 32, "좌우단락: 왼쪽 피가 폐로 다시 간다", 18, INK, "middle")
    S = (("ASD", "심방중격결손", dict(asd=True, load=("RA", "RV")), ((160, 150), (145, 156), (125, 157), (92, 157)), "우심방·우심실의 부담 ↑", ("압력 차가 작다", "훨씬 늦게 드러난다")),
         ("VSD", "심실중격결손", dict(vsd=True, load=("LA", "LV")), ((166, 222), (150, 226), (130, 226), (90, 222)), "좌심방·좌심실의 부담 ↑", ("큰 결손은 생후 4–8주에", "심부전이 나타난다")),
         ("PDA", "동맥관 열림", dict(pda=True, load=("LA", "LV")), ((214, 76), (200, 90), (186, 98), (160, 106)), "좌심방·좌심실의 부담 ↑", ("큰 동맥관도 PVR이", "떨어지면 나타난다")))
    for i, (n, k, kw, p, v, t) in enumerate(S):
        x = 28 + i * 280
        f.lab(x + 126, 66, n, 19, PURPLE, "middle")
        f.sub(x + 126, 86, k, "middle")
        g = heart4(f, x, 92, 1.02, **kw)
        fl(f, g, p, PURPLE, 5)
        cham(f, g)
        f.lab(x + 134, 436, v, 14, INK, "middle")
        f.box(x + 2, 448, 248, 56, list(t), LPURPLE, PURPLE, 14)
    f.box(30, 518, 390, 58, ["출생 직후에는 PVR이 높아 증상이 적다", "PVR이 떨어지면 단락이 늘어 폐혈류가 는다"], LBLUE, BLUE, 14)
    f.box(440, 518, 390, 58, ["큰 단락을 오래 두면 폐혈관병이 생긴다", "우좌로 바뀌면 청색증(Eisenmenger)"], LRED, RED, 14)
    foot(f, 604, "모식도. 중격이 보이도록 큰 혈관을 심방 뒤로 지나게 그렸다. 부하가 느는 방을 조금 크게 그렸다. 빨강은 산소가 많은 피, 파랑은 적은 피, 보라는 단락.")
    f.out("A18_illus.svg")


def a23():
    f = Il(860, 690, "PPHN의 우좌단락과 동맥관 앞뒤의 산소 차이")
    f.lab(290, 32, "높은 PVR: 피가 폐를 건너뛴다", 18, INK, "middle")
    g = heart4(f, 130, 56, 1.35, asd=True, pda=True, dao=PP, la=MP, lv=MP, aa=MP)
    fl(f, g, ((78, 150), (100, 156), (124, 157), (156, 156)), BLUE, 5)
    fl(f, g, ((150, 107), (180, 104), (200, 92), (222, 124)), BLUE, 5)
    cham(f, g, 16)
    f.badge(56, 268, "1", BLUE)
    f.lead(70, 268, *g(112, 158))
    f.lab(42, 300, "난원공(PFO)", 15, BLUE)
    f.badge(508, 150, "2", BLUE)
    f.lead(494, 152, *g(190, 98))
    f.lab(528, 148, "동맥관(PDA)", 15, BLUE)
    f.lab(24, 156, "폐동맥 압력 ↑", 15, RED)
    f.lead(118, 160, *g(96, 102))
    # 아기
    x, y = 690, 206
    skin, blue, st = "#f6c9b4", "#b9b4d8", 'stroke="#6b4a48" stroke-width="2" stroke-linejoin="round"'
    f.raw(f'<g transform="translate({x} {y})"><path d="M-30 178C-52 206 -60 240 -46 268C-42 280 -26 280 -26 268C-30 246 -14 222 0 206C14 222 30 246 26 268C26 280 42 280 46 268C60 240 52 206 30 178Z" fill="{blue}" {st}/>'
          f'<path d="M-36 66C-70 74 -92 98 -104 126C-110 138 -96 148 -88 138C-76 118 -56 104 -34 100ZM36 66C70 74 92 98 104 126C110 138 96 148 88 138C76 118 56 104 34 100Z" fill="{skin}" {st}/>'
          f'<path d="M-36 62C-18 54 18 54 36 62C44 100 44 140 40 186C14 200 -14 200 -40 186C-44 140 -44 100 -36 62Z" fill="{skin}" {st}/>'
          f'<path d="M-43 126C-20 134 20 134 43 126C44 150 42 168 40 186C14 200 -14 200 -40 186C-42 168 -44 150 -43 126Z" fill="{blue}"/>'
          f'<path d="M-36 180Q0 196 36 180L22 206Q0 196 -22 206Z" fill="#fff" {st}/><circle cx="0" cy="12" r="48" fill="{skin}" {st}/>'
          '<path d="M-24 12q8 7 16 0M8 12q8 7 16 0M-7 34q7 5 14 0" fill="none" stroke="#6b4a48" stroke-width="2" stroke-linecap="round"/><path d="M-8 -34q8 -12 16 -2" fill="none" stroke="#6b4a48" stroke-width="2"/></g>')
    f.lab(690, 134, "차등 청색증", 17, PURPLE, "middle")
    f.raw(f'<circle cx="{x - 97}" cy="{y + 134}" r="17" fill="none" stroke="{RED}" stroke-width="3"/><circle cx="{x + 38}" cy="{y + 270}" r="17" fill="none" stroke="{PURPLE}" stroke-width="3"/>')
    f.lab(540, 382, "오른손", 15, RED, "middle")
    f.sub(540, 402, "동맥관 앞", "middle")
    f.lab(796, 474, "발", 15, PURPLE, "middle")
    f.sub(796, 494, "동맥관 뒤", "middle")
    f.box(20, 530, 400, 84, ["손과 발의 차이가 의미 있는 값", "SpO2 5–10% 초과 또는 PaO2 10–20 mmHg", "발이 낮으면 동맥관의 우좌단락"], LPURPLE, PURPLE, 14)
    f.box(440, 530, 400, 84, ["차이가 없어도 PPHN일 수 있다", "단락이 주로 난원공이면 손과 발이 함께 낮다", "난원공 단락은 대개 양방향이다"], LBLUE, BLUE, 14)
    foot(f, 652, "모식도. 중격이 보이도록 큰 혈관을 심방 뒤로 지나게 그렸다. 분홍은 난원공에서, 보라는 동맥관에서 더 섞인 피다. 난원공은 우좌로 흐를 때를 그렸다.")
    f.out("A23_illus.svg")


def air(f, cx, cy, r, seed, sept, wall, fill="#eaf5fc", fib=0):
    """폐 실질 한 덩이. sept는 이차 중격의 수, wall은 벽 두께."""
    rnd = random.Random(seed)
    n = 60
    pts = []
    for i in range(n):
        t = 2 * P * i / n
        pts.append((cx + r * (1 + .06 * math.sin(3 * t + seed)) * math.cos(t), cy + r * (1 + .06 * math.sin(3 * t + seed)) * math.sin(t)))
    d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"
    f.raw(f'<path d="{d}" fill="{fill}" stroke="#7c4152" stroke-width="{wall + 2}"/><path d="{d}" fill="none" stroke="#f0a9ba" stroke-width="{wall}"/>')
    for i in range(sept):
        t = 2 * P * i / sept + rnd.uniform(-.15, .15)
        q = r * rnd.uniform(.42, .56)
        p = (cx + r * .98 * math.cos(t), cy + r * .98 * math.sin(t), cx + q * math.cos(t), cy + q * math.sin(t))
        f.raw(f'<path d="M%.1f %.1fL%.1f %.1f" stroke="#7c4152" stroke-width="{wall * .8 + 2}" stroke-linecap="round"/><path d="M%.1f %.1fL%.1f %.1f" stroke="#f0a9ba" stroke-width="{wall * .8}" stroke-linecap="round"/>' % (p + p))
        f.raw(f'<circle cx="{p[2]:.1f}" cy="{p[3]:.1f}" r="{wall * .28:.1f}" fill="#c4232f"/>')


def caps(f, cx, cy, r, num, size=3.4):
    for i in range(num):
        t = 2 * P * i / num
        f.raw(f'<circle cx="{cx + r * math.cos(t):.1f}" cy="{cy + r * math.sin(t):.1f}" r="{size}" fill="#c4232f" stroke="#fff" stroke-width=".7"/>')


def a24():
    f = Il(860, 700, "정상 폐, old BPD, new BPD의 모양 비교")
    cols = ((150, "정상 만삭 폐", TEAL), (430, "old BPD", AMBER), (710, "new BPD", RED))
    for cx, t, c in cols:
        f.lab(cx, 36, t, 19, c, "middle")
        f.raw(f'<clipPath id="p{cx}"><rect x="{cx - 126}" y="54" width="252" height="272" rx="12"/></clipPath>')

    def openp(cx, bg):
        f.raw(f'<g clip-path="url(#p{cx})"><rect x="{cx - 126}" y="54" width="252" height="272" fill="{bg}"/>')
    # 정상: 작은 폐포 여럿
    openp(150, "#f7d5dc")
    for i, (x, y) in enumerate((x, y) for y in range(82, 330, 58) for x in range(24 + (29 if (y // 58) % 2 else 0), 290, 60)):
        air(f, x, y, 27, i, 7, 5)
        caps(f, x, y, 28, 9, 2.8)
    f.raw("</g>")
    # old: 과팽창과 섬유화가 번갈아
    openp(430, "#e8c6a8")
    rnd = random.Random(4)
    for i in range(120):
        x, y, a = 304 + rnd.random() * 252, 54 + rnd.random() * 272, rnd.uniform(-.6, .6)
        f.raw(f'<path d="M{x:.0f} {y:.0f}q{12 * math.cos(a):.0f} {12 * math.sin(a) - 5:.0f} {28 * math.cos(a):.0f} {28 * math.sin(a):.0f}" fill="none" stroke="#b07a4a" stroke-width="1.6"/>')
    for i, (x, y, r) in enumerate(((356, 112, 46), (376, 262, 52), (522, 288, 36))):
        air(f, x, y, r, i + 2, 1, 6)
        caps(f, x, y, r + 1, 9, 3)
    for x, y, r in ((452, 196, 13), (428, 158, 10), (470, 262, 11), (462, 100, 10), (540, 220, 12)):
        air(f, x, y, r, x, 0, 6)
    f.raw('<ellipse cx="512" cy="128" rx="35" ry="31" fill="#e07d6c" stroke="#7a3b42" stroke-width="1.6"/><ellipse cx="512" cy="128" rx="25" ry="21" fill="#f0a493" stroke="#a8544a"/><ellipse cx="512" cy="128" rx="10" ry="8" fill="#b3131f"/>')
    f.raw("</g>")
    # new: 크고 단순한 폐포
    openp(710, "#f4cfd6")
    for i, (x, y, r) in enumerate(((652, 122, 58), (776, 118, 54), (660, 252, 62), (786, 246, 60))):
        air(f, x, y, r, i + 5, 2, 9)
        caps(f, x, y, r, 6, 5)
    f.raw("</g>")
    for cx, t, c in cols:
        f.raw(f'<rect x="{cx - 126}" y="54" width="252" height="272" rx="12" fill="none" stroke="{c}" stroke-width="3"/>')
    f.lead(560, 344, 524, 146)
    f.lab(558, 360, "두꺼워진 혈관벽", 13.5, RED, "middle")
    f.lead(330, 344, 366, 258)
    f.lab(330, 360, "과팽창", 13.5, INK, "middle")
    f.lead(446, 344, 440, 232)
    f.lab(446, 360, "섬유화", 13.5, AMBER, "middle")
    rows = (("아기", "", "더 성숙, 강한 환기", "초미숙아, surfactant 시대"),
            ("폐포", "작고 많다", "과팽창과 섬유화가 번갈아", "크고 단순하다, 수가 적다"),
            ("혈관", "얇은 벽에 촘촘하다", "고혈압성 변화", "모양이 비정상인 모세혈관"),
            ("간질", "얇다", "뚜렷한 섬유화", "세포와 섬유 증식이 다양"),
            ("기도", "", "심한 손상", "대체로 가볍다"))
    y = 392
    for i, (h, a, b, c) in enumerate(rows):
        yy = y + i * 34
        if i % 2 == 0:
            f.raw(f'<rect x="16" y="{yy - 21}" width="828" height="32" fill="#f6f7f9"/>')
        f.lab(24, yy, h, 14, GRAY, halo="none")
        for cx, t in ((168, a), (430, b), (710, c)):
            f.lab(cx, yy, t or "–", 14, INK, "middle", False, "none")
    f.box(24, 574, 812, 62, ["방사상 폐포 수(RAC): 대조군 5.79, BPD 두 군 약 3.9", "부검에서 중격 섬유화: surfactant를 받지 않은 군 8명 중 7명, 받은 군 14명 중 5명"], LRED, RED, 14)
    foot(f, 668, "모식도이며 현미경 사진이 아니다. 붉은 점은 모세혈관이다. 크기와 수는 차이를 보이려고 과장했다.")
    f.out("A24_illus.svg")


def a25():
    f = Il(860, 720, "왼쪽 선천횡격막탈장: 정상 가슴과 비교")
    for x0, bad, t, c in ((20, False, "정상", TEAL), (450, True, "왼쪽 CDH", RED)):
        X = x0 + 195
        f.lab(X, 34, t, 19, c, "middle")
        f.raw(f'<path d="M{x0 + 60} 70C{x0 + 20} 90 {x0 + 8} 200 {x0 + 10} 330V560C{x0 + 90} 584 {x0 + 300} 584 {x0 + 380} 560V330C{x0 + 382} 200 {x0 + 370} 90 {x0 + 330} 70C{x0 + 250} 56 {x0 + 230} 60 {X} 60S{x0 + 130} 56 {x0 + 60} 70Z" '
              'fill="#fdf1e8" stroke="#b98d74" stroke-width="2.5"/>')
        if not bad:
            f.art("lung", x0 + 42, 62, 306, 290)
            f.art("heart-front", X - 38, 172, 118, 158)
            f.raw(f'<path d="M{x0 + 12} 372C{x0 + 70} 326 {x0 + 140} 330 {X} 356S{x0 + 330} 326 {x0 + 378} 372" fill="none" stroke="#a3464f" stroke-width="9" stroke-linecap="round"/>')
            f.art("liver", x0 + 30, 372, 200, 140)
            f.art("stomach", x0 + 220, 372, 110, 120)
            f.art("intestine", x0 + 146, 462, 130, 106)
        else:
            f.art("lung-lobe-2", x0 + 60, 118, 106, 170)
            f.art("lung-lobe-1", x0 + 268, 84, 52, 76)
            f.tube(f"M{X - 22} 64V128", "#c9d8e2", "#eef4f8", 16)
            f.tube(f"M{X - 22} 128C{X - 30} 144 {X - 40} 150 {X - 56} 160M{X - 22} 128C{X} 136 {X + 40} 126 {X + 76} 122", "#c9d8e2", "#eef4f8", 10)
            f.art("heart-front", X - 82, 158, 108, 146)
            f.raw(f'<path d="M{x0 + 12} 372C{x0 + 70} 326 {x0 + 140} 330 {X + 10} 358" fill="none" stroke="#a3464f" stroke-width="9" stroke-linecap="round"/>'
                  f'<path d="M{x0 + 346} 344C{x0 + 360} 350 {x0 + 370} 360 {x0 + 378} 372" fill="none" stroke="#a3464f" stroke-width="9" stroke-linecap="round"/>')
            f.art("stomach", x0 + 262, 262, 92, 112)
            f.art("intestine", x0 + 236, 164, 130, 126)
            f.tube(f"M{x0 + 266} 280C{x0 + 250} 340 {x0 + 262} 380 {x0 + 236} 462", "#f9c5cb", "#fde6e8", 18)
            f.art("liver", x0 + 30, 372, 200, 140)
            f.art("intestine", x0 + 176, 440, 100, 100)
    f.lab(215, 356, "횡격막", 14, "#a3464f", "middle")
    f.lab(134, 440, "간", 15, "#fff", "middle", halo="#5d3440")
    f.lab(564, 440, "간", 15, "#fff", "middle", halo="#5d3440")
    f.lead(734, 416, 742, 364)
    f.lab(752, 432, "횡격막 결손", 15, RED, "middle")
    f.lab(752, 226, "장", 15, INK, "middle")
    f.lab(770, 336, "위", 15, INK, "middle")
    f.lead(820, 78, 756, 112)
    f.lab(830, 72, "작은 왼쪽 폐", 14, INK, "end")
    f.lab(536, 106, "오른쪽 폐도 작다", 14, INK, "middle")
    f.raw(f'<path d="M664 312H590" stroke="{RED}" stroke-width="5" marker-end="url(#m{RED[1:]})"/>')
    f.lab(627, 334, "심장이 밀린다", 14, RED, "middle")
    for x, L, a, b in ((20, ["1. 작은 폐", "양쪽 모두 덜 자란다"], LBLUE, BLUE), (299, ["2. 폐고혈압", "PVR이 떨어지지 않는다"], LPURPLE, PURPLE), (578, ["3. 심기능 저하", "심초음파로 함께 본다"], LRED, RED)):
        f.box(x, 596, 262, 58, L, a, b, 14)
    foot(f, 684, "모식도. 앞에서 본 모양이라 화면 오른쪽이 아기의 왼쪽이다. 장기의 크기와 자리는 실제 비율이 아니다.", "가슴 윤곽, 횡격막, 기관은 직접 그렸다.")
    f.out("A25_illus.svg")


def a25_ea():
    f = Il(860, 640, "식도폐쇄 C형과 기관식도루")
    tr, trh, es, esh = "#bcd3e2", "#e9f2f7", "#eba59a", "#f9d3cb"

    def trachea(x, y0, y1):
        f.tube(f"M{x} {y0}V{y1}", tr, trh, 26)
        for y in range(y0 + 8, y1 - 6, 14):
            f.raw(f'<path d="M{x - 12} {y}Q{x} {y + 6} {x + 12} {y}" fill="none" stroke="#6f93ab" stroke-width="3"/>')
        f.tube(f"M{x} {y1}C{x - 4} {y1 + 24} {x - 34} {y1 + 40} {x - 52} {y1 + 58}", tr, trh, 17)
        f.tube(f"M{x} {y1}C{x + 4} {y1 + 24} {x + 34} {y1 + 40} {x + 52} {y1 + 58}", tr, trh, 17)

    f.lab(170, 36, "정상", 19, TEAL, "middle")
    f.lab(560, 36, "C형 (약 85%)", 19, RED, "middle")
    # 정상
    f.tube("M206 66V330C206 366 214 380 222 392", es, esh, 24)
    trachea(158, 66, 240)
    f.art("stomach", 172, 372, 130, 134)
    f.lab(96, 150, "기관", 15, "#3f6f8c", "middle")
    f.lab(256, 150, "식도", 15, RED, "middle")
    f.lab(176, 528, "위", 15, INK, "middle")
    # C형
    f.tube("M604 66V150C604 176 604 178 604 180", es, esh, 34)
    f.tube("M548 214C578 226 598 246 602 280V330C602 366 610 380 618 392", es, esh, 22)
    trachea(548, 66, 252)
    f.raw(f'<circle cx="560" cy="218" r="20" fill="none" stroke="{RED}" stroke-width="3"/>')
    f.art("stomach", 556, 372, 146, 150)
    for x, y, r in ((652, 440, 13), (664, 418, 8), (636, 464, 9), (672, 446, 7)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".8" stroke="#6f93ab"/>')
    f.raw(f'<path d="M612 40V150C612 168 598 172 596 158V142" fill="none" stroke="#2b8a3e" stroke-width="4.5" stroke-linecap="round"/>')
    f.flow("M536 90V196C540 216 566 224 582 240", BLUE, 4)
    f.flow("M602 292V360", BLUE, 4)
    f.lead(706, 90, 616, 110)
    f.lab(712, 86, "위쪽 주머니에서", 14, "#2b8a3e")
    f.lab(712, 105, "관이 멈춘다", 14, "#2b8a3e")
    f.sub(712, 124, "입에서 11–12 cm")
    f.lead(706, 180, 622, 184)
    f.lab(712, 185, "막힌 위쪽 식도", 14, RED)
    f.lead(430, 262, 541, 224)
    f.lab(424, 262, "기관식도루(TEF)", 15, RED, "end")
    f.sub(424, 281, "공기가 위로 새 들어간다", "end")
    f.lead(430, 340, 536, 274)
    f.lab(424, 344, "기관분기부", 14, "#3f6f8c", "end")
    f.lab(712, 432, "위 속 가스", 14, BLUE)
    f.sub(712, 451, "아래쪽 누공이")
    f.sub(712, 468, "있다는 뜻")
    f.box(20, 544, 400, 40, ["첫 처치: 상체를 세우고 위쪽 주머니를 계속 흡인"], LTEAL, TEAL, 14)
    f.box(440, 544, 400, 40, ["꼭 삽관하면 관 끝은 누공 아래, 분기부 바로 위"], LRED, RED, 14)
    foot(f, 608, "모식도. 식도는 실제로 기관 뒤에 있다. 보이도록 옆으로 옮겨 그렸다.", "위만 가져왔고 나머지는 직접 그렸다.")
    f.out("A25_ea_illus.svg")


if __name__ == "__main__":
    run(globals())
