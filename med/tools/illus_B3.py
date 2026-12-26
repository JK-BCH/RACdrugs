"""B부 삽화 2(B14–B26). 도구는 illus.py."""
import random

from illus import *  # noqa: F403
from illus_A2 import heart4, cham, fl, BP, RP, PP
from illus_B2 import cell, nuc, dot, fibro, fibres, rbcs, ENDO

MUS, MST = "#d9776a", "#7a2d22"


def smc(f, x, y, s=1, rot=0):
    f.raw(f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-34 0Q0 -13 34 0Q0 13 -34 0Z" fill="#e58a7c" stroke="{MST}" stroke-width="1.3"/><ellipse rx="10" ry="4" fill="#77709f"/></g>')


def ldl(f, x, y, ox=False, r=6):
    f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#8a5a14" if ox else "#f2c53d"}" stroke="{"#4d3108" if ox else "#a37c0e"}" stroke-width="1.6"/>')


def ec(f, xs, yf, w=48, gap=3, c=ENDO):
    """내피세포 줄. yf(x)는 윗면의 높이."""
    for x in xs:
        a, m, b = yf(x), yf(x + w / 2), yf(x + w - gap)
        cell(f, f"M{x} {a:.1f}Q{x + w / 2} {2 * m - (a + b) / 2 - 5:.1f} {x + w - gap} {b:.1f}V{b + 9:.1f}Q{x + w / 2} {2 * m - (a + b) / 2 + 9:.1f} {x} {a + 9:.1f}Z", c, MST, 1.2)
        nuc(f, x + w / 2, round(m + 2, 1), 10, 3.6, round(math.degrees(math.atan2(b - a, w))))


def bump(x0, x1, h, base):
    def y(x):
        if x <= x0 or x >= x1:
            return base
        return base - h * math.sin(P * (x - x0) / (x1 - x0)) ** 1.5
    return y


def b14():
    f = Il(860, 780, "죽상경화 병변이 자라는 순서와 두 가지 혈전")
    f.lab(20, 32, "A. 병변이 자라는 순서", 18)
    y1, y2 = bump(300, 520, 22, 150), bump(500, 850, 66, 150)

    def y(x):
        return min(y1(x), y2(x))
    pts = " ".join(f"L{x} {y(x) + 9:.1f}" for x in range(20, 841, 10))
    f.raw(f'<rect x="20" y="48" width="820" height="200" fill="#fbd9d4"/><path d="M20 159{pts}V262H20Z" fill="#fdf3e4"/><rect x="20" y="262" width="820" height="54" fill="#f1b3a8"/>')
    for i in range(12):
        smc(f, 54 + i * 68, 276 if i % 2 else 300)
        smc(f, 54 + i * 68, 300 if i % 2 else 276)
    # 괴사핵과 섬유피막
    f.raw('<path d="M560 226C590 176 640 142 680 142S770 176 796 226C800 246 780 252 680 252S556 246 560 226Z" fill="#f6e7a6" stroke="#b7962f" stroke-width="2"/>')
    r = random.Random(4)
    for _ in range(16):
        a, b = 590 + r.random() * 170, 190 + r.random() * 50
        f.raw(f'<path d="M{a:.0f} {b:.0f}l{r.uniform(-14, 14):.0f} {r.uniform(-14, 4):.0f}" stroke="#fff" stroke-width="4"/>')
    for a, b in ((610, 214), (742, 210), (690, 184)):
        f.raw(f'<path d="M{a} {b}q10 -10 22 -2q6 8 -6 10q-12 2 -16 -8z" fill="#cdb7a4" stroke="#7d6a55"/>')
    for x, yy, q in ((590, 146, -26), (650, 114, -14), (716, 114, 14), (770, 146, 27)):
        smc(f, x, yy, .8, q)
    f.raw('<path d="M560 186C600 132 640 110 680 110S760 132 800 186" fill="none" stroke="#c9a15a" stroke-width="3"/><path d="M566 200C606 146 644 126 680 126S756 146 794 200" fill="none" stroke="#c9a15a" stroke-width="3"/>')
    f.raw('<clipPath id="pa"><rect x="20" y="48" width="820" height="268"/></clipPath><g clip-path="url(#pa)">')
    ec(f, range(20, 836, 50), y)
    f.raw("</g>")
    rbcs(f, [(56, 118), (238, 74), (420, 112), (520, 70)], 24)
    for x, yy in ((40, 128), (72, 100), (112, 126), (130, 92)):
        ldl(f, x, yy)
    f.flow("M96 134V186", AMBER, 3)
    for x, yy in ((60, 200), (90, 208), (120, 196), (76, 232), (140, 226)):
        ldl(f, x, yy)
    f.raw('<path d="M44 222q12 -8 24 0t24 0t24 0t24 0t24 0" fill="none" stroke="#5d8a9a" stroke-width="2.4"/>')
    for x, yy in ((196, 190), (222, 230), (246, 196), (288, 226)):
        ldl(f, x, yy, True)
    f.art("monocyte-1", 196, 108, 34, 34)
    f.art("monocyte-1", 262, 176, 34, 34)
    f.flow("M234 128C252 134 264 150 270 172", PURPLE, 3)
    for x, yy in ((346, 168), (396, 154), (446, 170), (372, 206), (424, 206)):
        f.art("foam-cell-1", x - 25, yy - 4, 50, 48)
    for x, n, t, c in ((92, "1", "내피 기능 이상", RED), (246, "2", "LDL 산화, 단핵구", PURPLE), (410, "3", "거품세포", AMBER), (680, "4", "섬유피막과 괴사핵", TEAL)):
        f.badge(x, 338, n, c)
        f.lab(x, 368, t, 15, c, "middle")
    f.sub(92, 388, "LDL이 들어와 붙잡힌다", "middle")
    f.sub(250, 388, "청소 수용체로 먹는다", "middle")
    f.sub(410, 388, "지방선조", "middle")
    f.sub(680, 388, "죽은 세포를 치우지 못해 핵이 자란다", "middle")
    f.lab(30, 70, "혈류", 14, RED)
    f.lab(680, 226, "괴사핵", 14, "#6d5510", "middle", halo="#f6e7a6")
    f.lead(806, 92, 728, 122)
    f.lab(832, 86, "피막: 콜라겐", 14, "#7a4f12", "end")
    f.raw('<path d="M20 408H840" stroke="#999"/>')
    f.lab(20, 436, "B. 막히는 두 길", 18)
    for x0, er, t, c in ((20, False, "파열", RED), (440, True, "침식", BLUE)):
        f.lab(x0 + 200, 438, t, 18, c, "middle")
        yb = bump(x0 + 20, x0 + 380, 76, 590)

        def q(x, d=0):
            return yb(x) + d
        pt = " ".join(f"L{x} {q(x, 9):.1f}" for x in range(x0, x0 + 401, 8))
        f.raw(f'<rect x="{x0}" y="450" width="400" height="170" fill="#fbd9d4"/><path d="M{x0} 599{pt}V630H{x0}Z" fill="#f3dfb4"/><rect x="{x0}" y="628" width="400" height="22" fill="#f1b3a8"/>')
        for i in range(6):
            smc(f, x0 + 34 + i * 66, 639, .85)
        if not er:
            f.raw(f'<path d="M{x0 + 90} 612C{x0 + 130} 560 {x0 + 160} 540 {x0 + 200} 538S{x0 + 280} 560 {x0 + 312} 612C{x0 + 300} 626 {x0 + 100} 626 {x0 + 90} 612Z" fill="#f6e7a6" stroke="#b7962f" stroke-width="2"/>')
            for a, b in ((130, 584), (268, 582), (150, 558)):
                f.art("macrophage", x0 + a - 15, b - 15, 32, 32)
            f.raw(f'<path d="M{x0 + 182} 552L{x0 + 190} 508H{x0 + 222}L{x0 + 218} 552Z" fill="#f6e7a6"/>')
            f.raw(f'<path d="M{x0 + 150} 526C{x0 + 140} 490 {x0 + 170} 466 {x0 + 212} 462C{x0 + 260} 464 {x0 + 280} 492 {x0 + 262} 528C{x0 + 240} 516 {x0 + 226} 540 {x0 + 204} 548C{x0 + 190} 536 {x0 + 176} 514 {x0 + 150} 526Z" fill="#b5342f" stroke="#6d1512" stroke-width="2"/>')
            rbcs(f, [(x0 + 186, 500), (x0 + 212, 484), (x0 + 238, 506), (x0 + 208, 520)], 20)
            ec(f, [x0 + k for k in (0, 48, 96, 262, 310, 352)], q, 46)
        else:
            f.raw(f'<path d="M{x0 + 130} 610C{x0 + 160} 596 {x0 + 240} 596 {x0 + 270} 610C{x0 + 250} 622 {x0 + 150} 622 {x0 + 130} 610Z" fill="#f6e7a6" stroke="#b7962f" stroke-width="2"/>')
            for a, b, k in ((110, 582, -20), (160, 556, -10), (216, 552, 4), (276, 570, 18), (190, 580, 0), (250, 590, 6)):
                smc(f, x0 + a, b, .9, k)
            f.raw(f'<path d="M{x0 + 140} 530C{x0 + 146} 498 {x0 + 176} 484 {x0 + 206} 486S{x0 + 264} 500 {x0 + 268} 532C{x0 + 230} 512 {x0 + 180} 512 {x0 + 140} 530Z" fill="#f3ecdf" stroke="#9a8a6a" stroke-width="2"/>')
            for a, b in ((166, 510), (188, 500), (212, 498), (238, 508), (252, 518)):
                f.art("platetelet-1", x0 + a - 11, b - 11, 22, 22)
            for a in (120, 288):
                f.art("neutrophil-granulocyte", x0 + a - 14, 494, 30, 30)
            ec(f, [x0 + k for k in (0, 48, 310, 352)], q, 46)
        f.raw(f'<rect x="{x0}" y="450" width="400" height="200" fill="none" stroke="{c}" stroke-width="2"/>')
    f.lab(34, 474, "붉은 혈전", 14, RED)
    f.lead(104, 478, 176, 490)
    f.lab(454, 474, "흰 혈전(혈소판)", 14, GRAY)
    f.lead(560, 478, 604, 500)
    f.box(20, 662, 400, 64, ["얇은 피막이 터져 조직인자가 드러난다", "괴사핵이 크고 대식세포가 많다"], LRED, RED, 14)
    f.box(440, 662, 400, 64, ["피막은 남고 내피만 벗겨진다", "평활근과 hyaluronan이 많고 지질은 적다"], LBLUE, BLUE, 14)
    foot(f, 746, "모식도이며 조직 사진이 아니다. 혈전이 다 막지 않고 아물면 병변이 더 커지기도 한다.", "혈관벽과 혈전은 직접 그렸다.")
    f.out("B14_illus.svg")


def rvlv(f, cx, cy, ri, wall, rvw, rvh, rvwall, dshape=0):
    """좌우심실 단면. 왼쪽이 우심실. ri, wall은 좌심실 안쪽 반지름과 벽 두께."""
    R = ri + wall
    h = min(rvh, R * .98)
    a = math.asin(h / R)
    xt = cx - (14 if dshape else R * math.cos(a))
    f.raw(f'<path d="M{xt + 14:.0f} {cy - h - (0 if dshape else rvwall * .4):.0f}C{xt - rvw * .7:.0f} {cy - h - rvwall:.0f} {cx - R - rvw - rvwall:.0f} {cy - h * .55:.0f} {cx - R - rvw - rvwall:.0f} {cy}S{xt - rvw * .7:.0f} {cy + h + rvwall:.0f} {xt + 14:.0f} {cy + h + (0 if dshape else rvwall * .4):.0f}Z" fill="{MUS}" stroke="{MST}" stroke-width="2"/>')
    f.raw(f'<path d="M{xt + 10:.0f} {cy - h + 4:.0f}C{xt - rvw * .62:.0f} {cy - h + 2:.0f} {cx - R - rvw:.0f} {cy - h * .5:.0f} {cx - R - rvw:.0f} {cy}S{xt - rvw * .62:.0f} {cy + h - 2:.0f} {xt + 10:.0f} {cy + h - 4:.0f}Z" fill="{BP}" stroke="{MST}" stroke-width="1.6"/>')
    if not dshape:
        f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{MUS}" stroke="{MST}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{ri}" fill="{RP}" stroke="{MST}" stroke-width="1.6"/>')
        for k in range(3):
            q = P * (.25 + k * .55)
            f.raw(f'<circle cx="{cx + ri * .8 * math.cos(q):.0f}" cy="{cy + ri * .8 * math.sin(q):.0f}" r="{ri * .15:.1f}" fill="{MUS}" stroke="{MST}" stroke-width="1"/>')
    else:
        for r, c, w in ((R, MUS, 2), (ri, RP, 1.6)):
            x = cx - r * (1 - dshape)
            e = wall * .1 if r == R else 0
            f.raw(f'<path d="M{cx} {cy - r}A{r} {r} 0 0 1 {cx} {cy + r}C{x - e:.0f} {cy + r:.0f} {x + 6:.0f} {cy + r * .5:.0f} {x + (0 if r == R else 10):.0f} {cy}S{x - e:.0f} {cy - r:.0f} {cx} {cy - r}Z" fill="{c}" stroke="{MST}" stroke-width="{w}"/>')


def sarc(f, x, y, w=54):
    f.raw(f'<path d="M{x} {y}v22M{x + w} {y}v22" stroke="#444" stroke-width="3"/><path d="M{x} {y + 5}h{w * .4}M{x} {y + 17}h{w * .4}M{x + w} {y + 5}h{-w * .4}M{x + w} {y + 17}h{-w * .4}" stroke="#2b8a3e" stroke-width="3"/><path d="M{x + w * .2} {y + 11}h{w * .6}" stroke="#c0504d" stroke-width="5"/>')


def b15():
    f = Il(860, 660, "압력 부하와 용적 부하가 만드는 두 가지 비대")
    f.lab(20, 32, "좌심실을 가로로 자른 면(왼쪽이 우심실)", 18)
    for i, (t, s, c, ri, w) in enumerate((("정상", "대조군 6명", TEAL, 38, 20), ("압력 부하", "대동맥판협착, 고혈압", RED, 31, 34), ("용적 부하", "승모판·대동맥판 역류", BLUE, 55, 29))):
        x = 20 + i * 279
        cx = x + 158
        f.raw(f'<rect x="{x}" y="48" width="262" height="400" rx="12" fill="#fff" stroke="{c}" stroke-width="2"/>')
        f.lab(x + 131, 76, t, 18, c, "middle")
        f.sub(x + 131, 96, s, "middle")
        rvlv(f, cx, 206, ri, w, 34, 52, 8)
        f.lab(cx, 211, "LV", 15, INK, "middle", halo="#f6b3a6")
        f.lab(x + 131, 330, ("벽과 내강의 기준", "벽이 두꺼워진다", "내강이 넓어진다")[i], 15, c, "middle")
        f.lab(x + 131, 352, ("", "벽/반지름 비가 커진다", "벽/반지름 비는 정상이다")[i], 13.5, INK, "middle", False)
        if i == 0:
            sarc(f, x + 104, 376)
        elif i == 1:
            for k in range(3):
                sarc(f, x + 104, 356 + k * 22)
        else:
            for k in range(4):
                sarc(f, x + 23 + k * 54, 376)
        f.lab(x + 131, 428 if i != 1 else 440, ("근절", "근절이 나란히 붙어 세포가 굵어진다", "근절이 길이 방향으로 늘어선다")[i], 13.5, INK, "middle", False)
    f.lab(20, 478, "Grossman 1975의 측정값", 16)
    for r, (h, v) in enumerate((("벽응력 단위 ×10³ dyn/cm²", ("대조군", "압력 부하", "용적 부하")), ("수축기 최고압(mmHg)", ("117", "220", "–")), ("수축기 최고 벽응력", ("151", "161", "–")), ("이완기말 벽응력", ("17", "23", "41")))):
        yy = 502 + r * 26
        if r % 2:
            f.raw(f'<rect x="20" y="{yy - 18}" width="820" height="26" fill="#f4f6f8"/>')
        f.lab(30, yy, h, 14, INK, "start", r == 0)
        for k, t in enumerate(v):
            f.lab(420 + k * 165, yy, t, 14, (TEAL, RED, BLUE)[k], "middle")
    f.lab(430, 606, "압력이 거의 두 배여도 두꺼운 벽 덕에 수축기 벽응력은 대조군과 비슷하다", 14.5, INK, "middle")
    foot(f, 630, "모식도. 벽과 내강의 비율을 과장했다. 표의 ‘–’는 이 장에 싣지 않은 값이다.")
    f.out("B15_illus.svg")


def sector(cx, cy, r1, r2, a1, a2):
    p = lambda r, a: f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}"
    return f"M{p(r1, a1)}L{p(r2, a1)}A{r2:.1f} {r2:.1f} 0 0 1 {p(r2, a2)}L{p(r1, a2)}A{r1:.1f} {r1:.1f} 0 0 0 {p(r1, a1)}Z"


def b16():
    f = Il(860, 470, "허혈이 길어질수록 안쪽에서 바깥쪽으로 번지는 괴사")
    f.lab(20, 32, "좌심실 단면에서 본 괴사의 번짐(개의 관상동맥 결찰)", 18)
    ri, R = 36, 86
    a1, a2 = -.95, .95
    for i, (t, p) in enumerate((("40분", 38), ("3시간", 57), ("6시간", 71), ("24시간", 85))):
        cx, cy = 112 + i * 208, 170
        f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{MUS}" stroke="{MST}" stroke-width="2"/>')
        f.raw(f'<path d="{sector(cx, cy, ri, R, a1, a2)}" fill="#f0c7a0" stroke="#a8763a" stroke-width="1.4" stroke-dasharray="5 4"/>')
        rr = ri + p / 100 * (R - ri)
        f.raw(f'<path d="{sector(cx, cy, ri, rr, a1 + .05, a2 - .05)}" fill="#5b4660"/>')
        f.raw(f'<circle cx="{cx}" cy="{cy}" r="{ri}" fill="{RP}" stroke="{MST}" stroke-width="1.6"/>')
        # 심외막 관상동맥과 막힌 자리
        f.raw(f'<circle cx="{cx + R + 9}" cy="{cy}" r="8" fill="#b5342f" stroke="{MST}" stroke-width="1.6"/><path d="M{cx + R + 5} {cy - 4}l8 8m0 -8l-8 8" stroke="#fff" stroke-width="2.4"/>')
        f.lab(cx, 70, t, 18, INK, "middle")
        f.lab(cx, 288, f"{p}%", 20, "#5b4660", "middle")
        f.lab(cx, cy + 5, "LV", 14, INK, "middle", halo="#f6b3a6")
        if i < 3:
            f.arrow([(cx + 88, 64), (cx + 120, 64)], GRAY, 4)
    f.sub(430, 310, "아래 숫자: 벽 두께에서 괴사가 차지하는 비율", "middle", 14)
    for x, c, t in ((60, "#5b4660", "괴사"), (150, "#f0c7a0", "아직 산 허혈 부위"), (320, MUS, "허혈이 아닌 심근"), (480, "#b5342f", "막힌 관상동맥(심장 바깥 면)")):
        f.raw(f'<rect x="{x}" y="326" width="20" height="16" rx="3" fill="{c}" stroke="#555"/>')
        f.lab(x + 27, 339, t, 14, INK, "start", False)
    f.box(20, 358, 820, 54, ["심내막 쪽이 먼저 죽는다", "일찍 뚫으면 바깥쪽 심근을 살린다"], LRED, RED, 15)
    foot(f, 434, "모식도. 괴사의 두께를 숫자에 맞췄다. 사람은 측부혈류가 달라 시간이 그대로 맞지 않는다.")
    f.out("B16_illus.svg")


def b17():
    f = Il(860, 560, "상심실성 빈맥 세 가지의 회로와 부회로")
    f.lab(20, 32, "전기가 도는 자리로 나눈 상심실성 빈맥", 18)
    for i, (n, k, c, t) in enumerate((("AVNRT", "방실결절 재입빈맥", RED, ("결절 안팎의", "빠른길과 느린길을 돈다")), ("AVRT", "방실 재입빈맥", PURPLE, ("결절로 내려가", "부회로로 올라온다")),
                                      ("AT", "심방빈맥", AMBER, ("심방 안에서 끝난다", "결절은 회로에 없다")), ("WPW", "동리듬의 조기흥분", TEAL, ("부회로가 심실을 먼저 켠다", "짧은 PR, 델타파")))):
        x = 20 + i * 207
        f.raw(f'<rect x="{x}" y="48" width="199" height="430" rx="12" fill="#fff" stroke="{c}" stroke-width="2"/>')
        f.lab(x + 99, 76, n, 19, c, "middle")
        f.sub(x + 99, 96, k, "middle")
        g = heart4(f, x - 6, 108, .84)
        pt = lambda a, b: tuple(round(q, 1) for q in g(a, b))
        cham(f, g, 13)
        nx, ny = pt(119, 188)
        if n in ("AVRT", "WPW"):
            a, b = pt(203, 192)
            f.raw(f'<rect x="{a - 6}" y="{b - 15}" width="12" height="30" rx="3" fill="{PURPLE}" stroke="#fff" stroke-width="1.6"/>')
        if n in ("AT", "WPW"):
            sx, sy = pt(56, 138) if n == "WPW" else pt(108, 168)
        if n == "AVNRT":
            f.raw(f'<circle cx="{nx}" cy="{ny}" r="25" fill="#fff" stroke="{c}" stroke-width="2"/>')
            f.flow(f"M{nx - 4} {ny - 15}C{nx - 20} {ny - 8} {nx - 20} {ny + 9} {nx - 5} {ny + 15}", c, 4)
            f.flow(f"M{nx + 4} {ny + 15}C{nx + 20} {ny + 8} {nx + 20} {ny - 9} {nx + 5} {ny - 15}", c, 4)
        else:
            f.raw(f'<circle cx="{nx}" cy="{ny}" r="8" fill="{BLUE if n != "AT" else "#aaa"}" stroke="#fff" stroke-width="2"/>')
        if n == "AVRT":
            fl(f, g, ((119, 198), (119, 280), (190, 282), (203, 214)), c, 4)
            fl(f, g, ((203, 176), (196, 134), (140, 134), (121, 176)), c, 4)
        if n == "AT":
            f.raw(f'<circle cx="{sx - 14}" cy="{sy - 22}" r="7" fill="{c}" stroke="#fff" stroke-width="1.6"/>')
            for q in range(6):
                u = q * P / 3
                f.raw(f'<path d="M{sx - 14 + 9 * math.cos(u):.1f} {sy - 22 + 9 * math.sin(u):.1f}L{sx - 14 + 14 * math.cos(u):.1f} {sy - 22 + 14 * math.sin(u):.1f}" stroke="{c}" stroke-width="3"/>')
        if n == "WPW":
            f.raw(f'<circle cx="{sx}" cy="{sy}" r="8" fill="{AMBER}" stroke="#fff" stroke-width="2"/>')
            fl(f, g, ((66, 138), (84, 140), (104, 156), (115, 176)), BLUE, 3)
            fl(f, g, ((66, 132), (110, 120), (180, 128), (202, 174)), PURPLE, 3)
            fl(f, g, ((203, 210), (200, 226), (194, 238), (184, 252)), PURPLE, 3)
            fl(f, g, ((119, 198), (119, 214), (119, 226), (119, 246)), BLUE, 3)
        for q, s in enumerate(t):
            f.lab(x + 99, 404 + q * 21, s, 14, INK, "middle")
        f.lab(x + 99, 460, ("결절을 막으면 끊긴다", "결절을 막으면 끊긴다", "결절을 막아도 이어진다", "심방세동이 겹치면 위험")[i], 13.5, c, "middle")
    f.lab(430, 502, "파란 점은 방실결절, 노란 점은 심방의 시작점, 보라 막대는 부회로", 14, INK, "middle")
    foot(f, 526, "모식도. 부회로는 다른 자리에도 있다. 심방빈맥의 회색 점은 회로에 들지 않는 방실결절이다. 일부 심방빈맥은 adenosine에 멈춘다.")
    f.out("B17_illus.svg")


def b18():
    f = Il(860, 420, "유출로를 둘로 나누는 과정과 어긋난 모습")
    f.lab(20, 32, "심장에서 나가는 관 하나가 둘로 나뉜다", 18)

    def vent(x, y, vsd=True, wide=False):
        f.raw(f'<path d="M{x} {y}C{x - 8} {y + 60} {x + 30} {y + 104} {x + 70} {y + 112}C{x + 112} {y + 104} {x + 148} {y + 60} {x + 140} {y}Z" fill="{MUS}" stroke="{MST}" stroke-width="2"/>'
              f'<path d="M{x + 12} {y}C{x + 8} {y + 50} {x + 36} {y + 86} {x + 63} {y + 92}V{y + (34 if vsd else 0)}L{x + 63} {y}Z" fill="{BP}" stroke="{MST}" stroke-width="1.4"/><path d="M{x + 128} {y}C{x + 132} {y + 50} {x + 104} {y + 86} {x + 77} {y + 92}V{y}Z" fill="{RP}" stroke="{MST}" stroke-width="1.4"/>')
        if vsd:
            f.raw(f'<rect x="{x + 61}" y="{y + 1}" width="18" height="30" fill="{PP}"/>')
        f.lab(x + 38, y + 50, "RV", 14, INK, "middle")
        f.lab(x + 102, y + 50, "LV", 14, INK, "middle")

    # 1. 하나의 관과 융기
    f.raw(f'<path d="M66 96H134V214H66Z" fill="{PP}" stroke="{MST}" stroke-width="3"/><path d="M68 112C96 120 96 150 80 176C74 190 70 200 68 212ZM132 100C108 112 106 146 118 170C126 186 130 200 132 212Z" fill="#f6dfa0" stroke="#a8863a" stroke-width="1.6"/>')
    vent(30, 214)
    for x, y in ((30, 90), (24, 122), (170, 90), (178, 122)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="8" fill="{AMBER}" stroke="#fff"/>')
    f.flow("M40 92C52 96 58 104 72 122", AMBER, 3)
    f.flow("M160 92C150 96 142 102 128 116", AMBER, 3)
    f.lab(100, 66, "신경능선세포가 들어온다", 14, AMBER, "middle")
    f.arrow([(196, 190), (238, 190)], GRAY, 5)
    # 2. 나뉜 뒤: 나선
    vent(256, 214, False)
    f.tube("M356 214C352 180 300 160 300 130V84", RP, "#f7a99b", 28)
    f.tube("M296 214C300 180 352 164 356 130V84", BP, "#c4dcee", 28)
    f.lab(288, 72, "대동맥", 14, RED, "middle")
    f.lab(372, 72, "폐동맥", 14, BLUE, "middle")
    f.lab(100, 350, "한 관 안의 두 융기", 14, INK, "middle")
    f.lab(326, 350, "나선으로 돌며 갈라진다", 14, INK, "middle")
    f.box(428, 64, 412, 250, [], "#fbfaf7", "#bbb", 14)
    f.lab(446, 92, "이 과정에서 같이 봐야 할 네 가지", 15)
    for i, (a, b, c) in enumerate((("신경능선세포", "관을 가르는 벽이 된다", AMBER), ("앞쪽 이차심장영역(SHF)", "유출로와 우심실의 길이를 늘린다", BLUE), ("인두활동맥", "대동맥활과 큰 가지가 된다", RED), ("TBX1(22q11.2)", "인두활과 SHF에서 일하고 신경능선과 신호를 주고받는다", PURPLE))):
        f.raw(f'<circle cx="456" cy="{121 + i * 48}" r="7" fill="{c}"/>')
        f.lab(472, 126 + i * 48, a, 14.5, c)
        f.lab(472, 146 + i * 48, b, 13.5, INK, "start", False)
    foot(f, 380, "모식도. 오른쪽 그림은 심실중격까지 닫힌 뒤의 모습이다. 나뉘지 않으면 총동맥간이, 고르지 않게 나뉘면 활로 사징 등이 생긴다.")
    f.out("B18_illus.svg")




def four(f, x, y, xl, tw, s, b, ha, gap):
    """네 방 단면. xl 우심실 바깥 경계, tw 우심실 벽, s 중격 위치, b 중격이 밀린 정도, ha 우심방 높이, gap 삼첨판 틈."""
    q = f'stroke="{MST}" stroke-width="2"'
    i = xl + tw
    f.raw(f'<g transform="translate({x} {y})"><path d="M{xl} 96C{xl - 4} 170 56 236 128 254C200 246 228 170 220 96Z" fill="{MUS}" {q}/>'
          f'<rect x="{xl + 2}" y="{92 - ha - 8}" width="{s - xl - 1}" height="{ha + 14}" rx="16" fill="{MUS}" {q}/><rect x="{s + 1}" y="34" width="{217 - s}" height="64" rx="16" fill="{MUS}" {q}/>'
          f'<rect x="{xl + 9}" y="{92 - ha}" width="{s - xl - 15}" height="{ha + 2}" rx="10" fill="{BP}" {q}/><rect x="{s + 8}" y="42" width="{203 - s}" height="52" rx="10" fill="{RP}" {q}/>'
          f'<path d="M{i} 104H{s - 9}C{s - 9 + b} 140 {s - 6 + b} 190 {118 + b * .3:.0f} {240 - tw * .5:.0f}C{70 + tw * .7:.0f} {226 - tw * .5:.0f} {i} 170 {i} 104Z" fill="{BP}" {q}/>'
          f'<path d="M{s + 9} 104H200C202 160 180 216 {144 + b * .3:.0f} 232C{s + 12 + b} 190 {s + 9 + b} 140 {s + 9} 104Z" fill="{RP}" {q}/>')
    m = (i + s - 9) / 2
    for x0, x1, k, g in ((i, s - 9, BP, gap), (s + 9, 200, RP, 0)):
        c = (x0 + x1) / 2
        f.raw(f'<rect x="{x0 + 4}" y="90" width="{x1 - x0 - 8}" height="17" fill="{k}"/><path d="M{x0 + 2} 99L{c - g} 113M{x1 - 2} 99L{c + g} 113" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M{x0 + 2} 99L{c - g} 113M{x1 - 2} 99L{c + g} 113" stroke="{MST}" stroke-width="2.4" stroke-linecap="round"/>')
    f.raw("</g>")
    for a, c, t in ((m, 92 - ha / 2 - 2 if not gap else 34, "RA"), (s + 48, 68, "LA"), (m + 2 if not gap else m - 14, 160, "RV"), (s + 48 + b * .35, 160, "LV")):
        f.lab(round(x + a), round(y + c + 5), t, 14, INK, "middle")
    if gap:
        f.flow(f"M{x + m:.0f} {y + 142}V{y + 58}", PURPLE, 6)
        f.arrow([(x + s + 6, y + 190), (x + s + 44, y + 190)], GRAY, 5)


def b20():
    f = Il(860, 760, "우심실이 후부하에 적응하다가 풀리는 모습")
    f.lab(20, 32, "우심실은 먼저 두꺼워지고, 버티지 못하면 늘어난다", 18)
    for i, (t, s, c, a, b) in enumerate((("정상", "얇은 벽, 초승달 모양", TEAL, (38, 22, 40, 54, 8, 0), (34, 7, 112, 0, 50, 0)), ("적응", "두꺼운 벽, 비슷한 용적", AMBER, (38, 22, 40, 54, 21, 0), (20, 26, 114, 0, 50, 0)), ("부적응", "늘어난 우심실, 밀린 중격", RED, (38, 22, 74, 60, 13, .62), (0, 10, 116, 30, 76, 12)))):
        x = 20 + i * 279
        f.raw(f'<rect x="{x}" y="48" width="262" height="526" rx="12" fill="#fff" stroke="{c}" stroke-width="2"/>')
        f.lab(x + 131, 76, t, 19, c, "middle")
        f.sub(x + 131, 96, s, "middle")
        cx = x + (172 if i < 2 else 186)
        rvlv(f, cx, 176, *a)
        f.lab(cx + (0 if i < 2 else 12), 181, "LV", 14, INK, "middle", halo="#f6b3a6")
        f.lab(cx - a[0] - a[1] - a[2] / 2 + (4 if i < 2 else 22), 181, "RV", 14, INK, "middle", halo="#c4dcee")
        four(f, x + 20, 300, *b)
        if i == 2:
            f.arrow([(x + 122, 176), (x + 158, 176)], GRAY, 5)
    f.lab(38, 264, "위: 가로로 자른 면", 13, GRAY, "start", False)
    f.lab(38, 284, "아래: 네 방 단면", 13, GRAY, "start", False)
    for i in range(2):
        f.arrow([(284 + i * 279, 318), (297 + i * 279, 318)], GRAY, 5)
    f.box(20, 588, 262, 80, ["정상", "낮은 저항을 상대하는 방", "얇은 벽으로 충분하다"], LTEAL, TEAL, 14)
    f.box(299, 588, 262, 80, ["Ees가 쉴 때 2–3배 오른다", "먼저 닳는 것은 운동 때의 예비력", "쉴 때는 멀쩡해 보인다"], LAMBER, AMBER, 14)
    f.box(578, 588, 262, 80, ["판륜이 늘어 삼첨판이 샌다", "중격이 왼쪽으로 밀려", "좌심실이 덜 찬다"], LRED, RED, 14)
    f.lab(430, 696, "그 결과: 심박출량이 줄고 정맥에 피가 고인다", 15, INK, "middle")
    foot(f, 724, "모식도. 보라 화살표는 삼첨판 역류, 회색 화살표는 중격이 밀리는 방향이다. 벽 두께와 크기를 과장했다.")
    f.out("B20_illus.svg")


def b21():
    f = Il(860, 640, "폐고혈압 1–5군이 생기는 자리")
    f.lab(20, 32, "피가 지나는 순서로 본 다섯 군", 18)
    f.raw('<rect x="20" y="48" width="820" height="300" rx="12" fill="#fbfaf7"/>')
    # 우심실
    f.raw(f'<path d="M40 130C90 112 140 130 146 176C150 236 118 292 74 300C40 280 26 180 40 130Z" fill="{MUS}" stroke="{MST}" stroke-width="2"/><path d="M52 146C88 132 126 144 130 180C132 228 108 272 78 282C54 262 42 190 52 146Z" fill="{BP}" stroke="{MST}" stroke-width="1.6"/>')
    # 폐동맥 두 갈래
    f.tube("M112 140C150 100 210 100 260 116C310 130 330 130 372 130", BP, "#c4dcee", 44)
    f.tube("M212 118C250 180 300 236 372 240", BP, "#c4dcee", 34)
    f.raw('<path d="M268 184C286 176 318 200 332 222C322 240 300 232 284 220C272 208 262 196 268 184Z" fill="#8f2420" stroke="#4d0f0d" stroke-width="2"/>')
    f.art("fibrin-1", 276, 188, 48, 40, .7)
    # 소동맥: 벽 비후
    f.tube("M366 130H470", MUS, MUS, 50)
    f.raw(f'<path d="M366 130H476" stroke="{BP}" stroke-width="13"/>')
    f.tube("M372 240H470", BP, "#c4dcee", 15)
    # 폐포와 모세혈관
    for cx, cy in ((556, 130), (556, 244)):
        f.raw(f'<circle cx="{cx}" cy="{cy}" r="44" fill="{"#eaf5fc" if cy < 200 else "#dcd6cc"}" stroke="#8d3f57" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="#f3b7c3" stroke-width="4"/>')
    f.raw(f'<path d="M476 130C490 66 556 62 566 74" fill="none" stroke="{BP}" stroke-width="11" stroke-linecap="round"/><path d="M546 74C600 62 622 100 632 130" fill="none" stroke="{RP}" stroke-width="11" stroke-linecap="round"/>'
          f'<path d="M470 240C486 304 540 308 560 300" fill="none" stroke="{BP}" stroke-width="7" stroke-linecap="round"/><path d="M546 302C606 310 624 276 634 240" fill="none" stroke="{PP}" stroke-width="7" stroke-linecap="round"/>')
    for a in range(5):
        fibres(f, 520, 216 + a * 12, 60, 8, 3, a, "#8a7350", 2)
    f.tube("M632 130C664 130 672 160 700 170", RP, "#f7a99b", 26)
    f.tube("M634 240C664 238 672 206 700 194", RP, "#f7a99b", 22)
    # 좌심
    f.raw(f'<path d="M694 150C730 128 800 134 816 170C834 230 806 300 762 316C716 296 690 230 694 150Z" fill="{MUS}" stroke="{MST}" stroke-width="2"/><path d="M706 160C736 142 786 146 800 172C802 190 780 200 752 200S708 196 706 160Z" fill="{RP}" stroke="{MST}" stroke-width="1.6"/><path d="M716 214C746 206 780 208 800 204C808 246 790 286 764 298C734 282 718 250 716 214Z" fill="{RP}" stroke="{MST}" stroke-width="1.6"/>'
          '<path d="M728 205L752 214L780 203" fill="none" stroke="#fff" stroke-width="5"/><path d="M728 205L752 214L780 203" fill="none" stroke="#7a3b42" stroke-width="2"/>')
    for x, y, t in ((86, 214, "RV"), (752, 180, "LA"), (762, 250, "LV")):
        f.lab(x, y, t, 15, INK, "middle")
    f.lab(196, 82, "폐동맥", 14, BLUE, "middle")
    f.lab(556, 135, "폐포", 14, BLUE, "middle")
    f.lab(664, 116, "폐정맥", 14, RED, "middle")
    f.badge(420, 88, "1", RED)
    f.lab(420, 74 - 4, "", 12)
    f.badge(320, 262, "4", BLUE)
    f.badge(556, 244, "3", TEAL)
    f.badge(808, 128, "2", PURPLE)
    f.arrow([(60, 334), (800, 334)], GRAY, 4)
    f.lab(430, 326, "피의 방향", 13.5, GRAY, "middle", halo="#fbfaf7")
    for x, y, w, l, a, b in ((20, 362, 262, ["1군: 폐소동맥 자체(PAH)", "특발성, 유전성, 약물, 선천심질환", "PPHN, PVOD. 네 경로를 겨누는 약"], LRED, RED), (299, 362, 262, ["2군: 왼쪽 심장", "심부전, 판막병", "폐정맥 압력이 거꾸로 오른다"], LPURPLE, PURPLE), (578, 362, 262, ["3군: 폐질환과 저산소", "COPD, 간질성 폐질환, BPD", "폐질환 치료와 산소"], LTEAL, TEAL),
                             (20, 456, 400, ["4군: 폐동맥이 막힌다", "CTEPH: 혈전이 굳어 남는다", "항응고, 수술, 풍선"], LBLUE, BLUE), (440, 456, 400, ["5군: 여러 기전", "한 자리로 그릴 수 없다", "원인 치료"], "#f3f3f3", GRAY)):
        f.box(x, y, w, 82, l, a, b, 14)
    f.lab(430, 568, "2군과 3군을 더하면 전체의 90–95%다", 15, INK, "middle")
    foot(f, 596, "모식도. 한 환자에게 여러 군이 겹칠 수 있다. PVOD는 1군이지만 정맥 쪽이 막힌다.", "심장, 혈관, 폐포는 직접 그렸다.")
    f.out("B21_illus.svg")


def b26():
    f = Il(860, 600, "MSC와 EV는 다른 제품이다")
    f.lab(215, 34, "MSC: 살아 있는 세포", 19, TEAL, "middle")
    f.lab(645, 34, "EV: 세포가 내보낸 소포", 19, PURPLE, "middle")
    f.raw('<rect x="20" y="48" width="390" height="330" rx="12" fill="#f2faf7"/><rect x="450" y="48" width="390" height="330" rx="12" fill="#f8f5fc"/>')
    f.raw('<path d="M40 214C90 204 112 150 170 132C214 116 262 128 292 160C318 190 360 196 392 190C358 216 336 232 310 262C280 296 214 304 172 284C128 266 92 230 40 214Z" fill="#cfe0a0" stroke="#5d7a26" stroke-width="2.4"/>')
    f.raw('<ellipse cx="214" cy="206" rx="40" ry="28" fill="#77709f" stroke="#443" stroke-width="1.6"/><ellipse cx="204" cy="200" rx="9" ry="7" fill="#544c80"/>')
    for x, y, r in ((130, 212, 20), (286, 188, -10), (288, 238, 34), (166, 256, 12)):
        f.art("mitochondrium-1", x - 20, y - 12, 40, 24, 1, r)
    # 다중소포체와 방출
    f.raw(f'<circle cx="250" cy="254" r="21" fill="#fff" stroke="{PURPLE}" stroke-width="2.4"/>')
    for a, b in ((242, 247), (257, 249), (249, 262)):
        f.raw(f'<circle cx="{a}" cy="{b}" r="5" fill="{PURPLE}"/>')
    for a, b in ((330, 290), (350, 312), (318, 320), (374, 292), (392, 320)):
        f.raw(f'<circle cx="{a}" cy="{b}" r="5.5" fill="{PURPLE}"/>')
    f.flow("M274 268C290 276 300 282 316 290", PURPLE, 3)
    for x, y, t, q in ((168, 134, "CD90", -30), (244, 124, "CD73", 6), (108, 176, "CD105", -50)):
        u = math.radians(q - 90)
        f.raw(f'<path d="M{x} {y}l{14 * math.cos(u):.0f} {14 * math.sin(u):.0f}" stroke="{TEAL}" stroke-width="4"/><circle cx="{x + 18 * math.cos(u):.0f}" cy="{y + 18 * math.sin(u):.0f}" r="6" fill="{TEAL}"/>')
        f.lab(x + 26 * math.cos(u) - (4 if q < 0 else -4), y + 28 * math.sin(u), t, 13.5, TEAL, "end" if q < 0 else "start")
    f.lab(214, 211, "핵", 14, "#fff", "middle", halo="#544c80")
    f.lead(60, 312, 236, 262)
    f.lab(36, 330, "소포를 담은 주머니", 14, PURPLE)
    f.lab(40, 362, "배양 접시에 붙어 자라고 뼈·지방·연골로 분화한다", 13.5, INK, "start", False)
    # EV 확대
    f.arrow([(400, 306), (478, 262)], PURPLE, 4)
    cx, cy, R = 640, 206, 108
    f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R - 14}" fill="#fff"/>')
    n = 64
    for i in range(n):
        a = 2 * P * i / n
        for r, d in ((R, -11), (R - 27, 11)):
            c, s = math.cos(a), math.sin(a)
            f.raw(f'<path d="M{cx + r * c:.1f} {cy + r * s:.1f}L{cx + (r + d) * c:.1f} {cy + (r + d) * s:.1f}" stroke="#caa94a" stroke-width="2"/><circle cx="{cx + r * c:.1f}" cy="{cy + r * s:.1f}" r="4.4" fill="#b79ad6" stroke="{PURPLE}" stroke-width=".8"/>')
    for a in (-2.3, -.8, .5, 2.6):
        x, y = cx + (R - 13) * math.cos(a), cy + (R - 13) * math.sin(a)
        f.raw(f'<rect x="{x - 8:.0f}" y="{y - 22:.0f}" width="16" height="44" rx="7" fill="{TEAL}" stroke="#fff" stroke-width="1.6" transform="rotate({math.degrees(a) + 90:.0f} {x:.0f} {y:.0f})"/>')
    for k, (x, y) in enumerate(((604, 178), (668, 170), (616, 236))):
        f.raw(f'<path d="M{x - 20} {y}q7 -9 14 0t14 0t14 0" fill="none" stroke="{RED}" stroke-width="3.4"/>')
    for x, y in ((650, 206), (672, 226), (590, 208), (646, 256)):
        f.raw(f'<rect x="{x - 7}" y="{y - 6}" width="14" height="12" rx="5" fill="{BLUE}"/>')
    f.lead(792, 86, 716, 128)
    f.lab(830, 82, "지질 이중막", 14, "#7b5ea0", "end")
    f.lead(800, 300, 730, 258)
    f.lab(830, 316, "막 단백질", 14, TEAL, "end")
    f.lead(502, 90, 590, 174)
    f.lab(468, 90, "RNA", 14, RED)
    f.lead(512, 318, 640, 262)
    f.lab(462, 330, "단백질", 14, BLUE)
    f.lab(645, 362, "스스로 늘지 못한다. 작은 EV는 흔히 200 nm 미만", 13.5, INK, "middle", False)
    f.box(20, 392, 390, 82, ["MSC의 최소 기준", "양성: CD105, CD73, CD90", "음성: CD45, CD34, CD14, CD19, HLA-DR"], LTEAL, TEAL, 14)
    f.box(450, 392, 390, 82, ["용량을 세는 단위가 다르다", "입자 수, 단백질량, 만든 세포 수", "서로 바로 바꿀 수 없다"], LPURPLE, PURPLE, 14)
    f.lab(430, 506, "이름의 기준을 채워도 효과의 세기가 보장되지는 않는다. MSC의 결과를 EV의 결과로 옮기지 않는다.", 14, INK, "middle")
    foot(f, 542, "모식도. 두 그림의 배율은 전혀 다르다. 실제 소포는 세포보다 훨씬 작다. 음성 표지는 대표만 적었다.", "세포와 소포는 직접 그렸다.")
    f.out("B26_illus.svg")


if __name__ == "__main__":
    run(globals())
