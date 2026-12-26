from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def weeks():
    f = Fig(860, 480, "재태주수에 따른 분류")
    f.text(430, 32, "재태주수에 따른 분류", 18, bold=True, anchor="middle")
    x0, w = 40, 780 / 22
    X = lambda g: x0 + (g - 22) * w

    def bar(a, b, y, h, lines, lc, c, size=14):
        f.parts.append(f'<rect x="{X(a)}" y="{y}" width="{X(b)-X(a)}" height="{h}" fill="{lc}" stroke="{c}" stroke-width="2"/>')
        yy = y + h / 2 - (len(lines) - 1) * 10 + 5
        for i, t in enumerate(lines):
            f.text((X(a) + X(b)) / 2, yy + i * 20, t, size if i == 0 else 13, c, "middle", i == 0)

    bar(22, 37, 60, 38, ["미숙아 (37주 미만)"], "#ffffff", RED, 16)
    bar(37, 44, 60, 38, ["만삭과 과숙"], "#ffffff", TEAL, 16)
    bar(22, 28, 110, 60, ["극미숙", "28주 미만"], LRED, RED)
    bar(28, 32, 110, 60, ["매우 이른 미숙", "28–31주"], LAMBER, AMBER)
    bar(32, 37, 110, 60, ["중등도·후기 미숙", "32–36주"], LBLUE, BLUE)
    bar(37, 39, 110, 60, ["조기", "37–38"], LTEAL, TEAL)
    bar(39, 41, 110, 60, ["완전", "39–40"], LTEAL, TEAL)
    bar(41, 42, 110, 60, ["후기", "41"], LTEAL, TEAL, 13)
    bar(42, 44, 110, 60, ["과숙", "42–"], LPURPLE, PURPLE)
    f.parts.append(f'<path d="M{X(22)} 184 H{X(44)}" stroke="{GRAY}" stroke-width="2"/>')
    for g in (22, 24, 26, 28, 30, 32, 34, 37, 39, 41, 42):
        f.parts.append(f'<path d="M{X(g)} 184 v7" stroke="{GRAY}" stroke-width="2"/>')
        f.text(X(g), 208, str(g), 13, anchor="middle")
    f.text(X(44), 208, "주", 13, anchor="end")
    f.parts.append(f'<path d="M{X(34)} 222 H{X(37)}" stroke="{BLUE}" stroke-width="5"/>')
    f.text(X(35.5), 244, "후기 미숙아 34–36주", 14, BLUE, "middle", True)

    f.text(40, 284, "한 아기의 나이: 재태 26주 0일에 태어나 10주가 지났다", 16, bold=True)
    f.parts.append(f'<rect x="{X(22)}" y="300" width="{X(26)-X(22)}" height="34" fill="{LPURPLE}" stroke="{PURPLE}" stroke-width="2"/>')
    f.parts.append(f'<rect x="{X(26)}" y="300" width="{X(36)-X(26)}" height="34" fill="{LBLUE}" stroke="{BLUE}" stroke-width="2"/>')
    f.parts.append(f'<rect x="{X(36)}" y="300" width="{X(40)-X(36)}" height="34" fill="#ffffff" stroke="{GRAY}" stroke-width="2" stroke-dasharray="6 4"/>')
    f.text(X(24), 322, "재태주수 26주", 14, PURPLE, "middle", True)
    f.text(X(31), 322, "출생 후 나이 10주", 14, BLUE, "middle", True)
    f.text(X(38), 322, "예정일까지 4주", 14, GRAY, "middle")
    f.text(X(26), 354, "출생", 14, anchor="middle")
    f.text(X(36), 354, "오늘", 14, anchor="middle")
    f.text(X(40), 354, "예정일 40주", 14, anchor="middle")
    f.box(40, 376, 380, 76, ["월경후 주수(PMA) = 26 + 10 = 36주", "입원 중에 쓴다", "BPD를 판정하는 시점이다"], LBLUE, BLUE, 14)
    f.box(440, 376, 380, 76, ["교정연령 = 출생 후 나이 − (40 − 재태주수)", "예정일이 지난 뒤 발달과 성장에 쓴다", "예방접종은 출생 후 나이를 따른다"], LTEAL, TEAL, 14)
    f.save("A01_weeks.svg")


def size():
    f = Fig(860, 520, "같은 체중, 다른 주수")
    f.text(430, 32, "크기를 주수에 견준다 (모식도)", 18, bold=True, anchor="middle")
    P = f.parts
    P.append(f'<path d="M80 60 V430 H540" fill="none" stroke="{GRAY}" stroke-width="2"/>')
    f.text(80, 52, "출생체중", 14, anchor="middle")
    f.text(310, 478, "재태주수", 14, anchor="middle")
    X = lambda g: 80 + (g - 24) * 27
    for g in (24, 28, 32, 36, 40):
        f.text(X(g), 450, f"{g}주", 13, anchor="middle")
    cur = {
        "90": [(24, 385), (28, 345), (32, 268), (36, 172), (40, 100)],
        "50": [(24, 397), (28, 367), (32, 304), (36, 220), (40, 150)],
        "10": [(24, 408), (28, 387), (32, 338), (36, 266), (40, 202)],
    }

    def path(pts):
        p = [(X(g), y) for g, y in pts]
        d = f"M{p[0][0]} {p[0][1]}"
        for i in range(len(p) - 1):
            a = p[max(i - 1, 0)]; b = p[i]; c = p[i + 1]; e = p[min(i + 2, len(p) - 1)]
            d += f" C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]} {c[1]}"
        return d

    for k, c, sw in (("90", TEAL, 2.5), ("50", GRAY, 3), ("10", RED, 2.5)):
        P.append(f'<path d="{path(cur[k])}" fill="none" stroke="{c}" stroke-width="{sw}"/>')
        f.text(X(40) + 8, cur[k][-1][1] + 5, k, 14, c, bold=True)
    yy = 338
    P.append(f'<path d="M80 {yy} H{X(36)}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="6 5"/>')
    for g, c, t in ((30, BLUE, "가"), (36, RED, "나")):
        P.append(f'<circle cx="{X(g)}" cy="{yy}" r="13" fill="{c}"/>')
        f.text(X(g), yy + 5, t, 14, "#ffffff", "middle", True)
    f.text(92, yy - 8, "같은 체중", 13, PURPLE)
    f.text(96, 100, "숫자는 백분위수", 13)

    f.box(580, 62, 262, 76, ["가: 30주", "10과 90 사이, AGA", "작은 까닭은 일찍 태어나서"], LBLUE, BLUE, 14)
    f.box(580, 150, 262, 76, ["나: 36주", "10 아래, SGA", "작은 까닭은 덜 자라서일 수 있다"], LRED, RED, 14)
    f.box(580, 246, 262, 100, ["SGA", "출생 때 한 번 잰 크기", "부모를 닮아 작은 아기도", "들어간다"], size=14)
    f.box(580, 358, 262, 100, ["FGR(태아성장제한)", "뱃속에서 덜 자란 과정", "추정체중, 복부둘레, 도플러로", "본다"], LPURPLE, PURPLE, 14)
    f.text(430, 506, "곡선은 모양만 나타낸다. 실제 값은 Fenton이나 INTERGROWTH-21st 곡선에서 읽는다.", 14, anchor="middle")
    f.save("A01_size.svg")


weeks()
size()
