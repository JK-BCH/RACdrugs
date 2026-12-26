from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def pvloop():
    f = Fig(860, 560, "압력-용적 고리")
    x0, y0, W, H = 90, 470, 480, 380
    X = lambda v: x0 + W * v / 200
    Y = lambda p: y0 - H * p / 160
    f.text(430, 30, "좌심실의 압력-용적 고리 (모식도)", 18, bold=True, anchor="middle")
    f.parts.append(f'<path d="M{x0} {Y(160)} V{y0} H{x0+W}" fill="none" stroke="{GRAY}" stroke-width="2"/>')
    for v in (0, 50, 100, 150, 200):
        f.text(X(v), y0 + 20, str(v), 13, anchor="middle")
    for p in (40, 80, 120):
        f.text(x0 - 10, Y(p) + 5, str(p), 13, anchor="end")
    f.text(330, y0 + 44, "좌심실 용적 (mL)", 14, anchor="middle")
    f.text(30, 72, "압력 (mmHg)", 14)
    # ESPVR: slope 100/69, EDPVR: exponential, Ea
    f.parts.append(f'<path d="M{X(0)} {Y(0)} L{X(104)} {Y(150.7)}" stroke="{RED}" stroke-width="3" fill="none"/>')
    ed = lambda v: 0.55 * (2.718281828 ** (0.0173 * v)) + 0.3
    d = " ".join(f"{'M' if v == 0 else 'L'}{X(v):.1f} {Y(ed(v)):.1f}" for v in range(0, 196, 5))
    f.parts.append(f'<path d="{d}" stroke="{BLUE}" stroke-width="3" fill="none"/>')
    f.parts.append(f'<path d="M{X(166)} {Y(0)} L{X(69)} {Y(100)}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="6 5" fill="none"/>')
    f.parts.append(f'<path d="M{X(69)} {Y(ed(69))} C{X(105)} {Y(1)} {X(140)} {Y(4)} {X(166)} {Y(ed(166))} V{Y(78)} C{X(150)} {Y(118)} {X(110)} {Y(128)} {X(69)} {Y(100)} Z" fill="{LTEAL}" fill-opacity="0.6" stroke="{TEAL}" stroke-width="3"/>')
    for v, p, n in ((69, ed(69), "1"), (166, ed(166), "2"), (166, 78, "3"), (69, 100, "4")):
        f.parts.append(f'<circle cx="{X(v)}" cy="{Y(p)}" r="6" fill="{TEAL}"/>')
    f.text(X(69) - 14, Y(ed(69)) - 10, "1", 16, bold=True, anchor="middle")
    f.text(X(166) + 16, Y(ed(166)) - 8, "2", 16, bold=True, anchor="middle")
    f.text(X(166) + 16, Y(80), "3", 16, bold=True, anchor="middle")
    f.text(X(69) - 16, Y(100) + 4, "4", 16, bold=True, anchor="middle")
    f.text(X(107), Y(146), "ESPVR (기울기 = Ees)", 14, RED)
    f.text(X(120), Y(92), "일회박출량", 15, TEAL, "middle", True)
    f.text(X(120), Y(84), "= 고리의 폭", 14, TEAL, "middle")
    f.text(X(172), Y(24), "EDPVR", 14, BLUE)
    f.box(600, 70, 240, 100, ["네 모서리", "1 승모판 열림, 2 승모판 닫힘", "3 대동맥판 열림", "4 대동맥판 닫힘"], LTEAL, TEAL, 14)
    f.box(600, 188, 240, 76, ["붉은 선: 수축력", "가팔라지면 더 많이 짜낸다", "수축기말 용적이 준다"], LRED, RED, 14)
    f.box(600, 282, 240, 76, ["푸른 선: 이완기 뻣뻣함", "위로 가면 같은 용적에", "더 높은 압력이 든다"], LBLUE, BLUE, 14)
    f.box(600, 376, 240, 76, ["보라 점선: 유효동맥탄성(Ea)", "수축기말 압력 ÷ 일회박출량", "후부하를 한 수로 나타낸다"], LPURPLE, PURPLE, 14)
    f.text(430, 545, "용적은 UK Biobank 남성 평균(166과 69 mL), 압력은 설명을 위해 정한 값이다.", 14, anchor="middle")
    f.save("C06_pvloop.svg")


def changes():
    f = Fig(860, 560, "전부하 후부하 수축력이 고리를 바꾸는 모양")
    f.text(430, 30, "한 가지만 바꾸었을 때 고리의 변화 (모식도)", 18, bold=True, anchor="middle")

    def panel(ox, title, col, a, b, slope2=None):
        oy, w, h = 330, 220, 230
        X = lambda v: ox + w * v / 200
        Y = lambda p: oy - h * p / 160
        f.text(ox + w / 2, 72, title, 16, col, "middle", True)
        f.parts.append(f'<path d="M{ox} {Y(160)} V{oy} H{ox+w}" fill="none" stroke="{GRAY}" stroke-width="2"/>')
        f.parts.append(f'<path d="M{X(0)} {Y(0)} L{X(100)} {Y(145)}" stroke="{GRAY}" stroke-width="2" fill="none"/>')
        if slope2:
            f.parts.append(f'<path d="M{X(0)} {Y(0)} L{X(145/slope2)} {Y(145)}" stroke="{col}" stroke-width="2" fill="none"/>')
        for (esv, edv, pes, dia), c, dash in ((a, GRAY, "6 4"), (b, col, "")):
            ds = f'stroke-dasharray="{dash}"' if dash else ""
            f.parts.append(f'<path d="M{X(esv)} {Y(3)} L{X(edv)} {Y(9)} V{Y(dia)} C{X(edv-14)} {Y(pes+18)} {X(esv+38)} {Y(pes+24)} {X(esv)} {Y(pes)} Z" fill="none" stroke="{c}" stroke-width="3" {ds}/>')
        f.text(ox + w / 2, oy + 20, "용적", 13, anchor="middle")

    base = (69, 150, 100, 75)
    panel(40, "전부하 증가", BLUE, base, (75, 185, 108.75, 80))
    panel(320, "후부하 증가", RED, base, (88, 150, 127.6, 103))
    panel(600, "수축력 증가", TEAL, base, (45, 150, 108, 80), 2.4)
    f.text(20, 95, "압력", 13)
    f.box(40, 372, 220, 100, ["폭이 넓어진다", "이완기말 용적이 는다", "박출량이 는다", "예: 수액"], LBLUE, BLUE, 14)
    f.box(320, 372, 220, 100, ["좁고 높아진다", "수축기말 용적이 는다", "박출량이 준다", "예: 혈관수축제"], LRED, RED, 14)
    f.box(600, 372, 220, 100, ["왼쪽으로 넓어진다", "수축기말 용적이 준다", "박출량이 는다", "예: dobutamine"], LTEAL, TEAL, 14)
    f.text(430, 506, "회색 점선은 처음의 고리, 색 선은 바뀐 뒤의 고리다. 비스듬한 직선은 ESPVR이다.", 14, anchor="middle")
    f.text(430, 532, "실제 몸에서는 반사 때문에 셋이 함께 바뀐다.", 14, anchor="middle")
    f.save("C06_changes.svg")


pvloop()
changes()
