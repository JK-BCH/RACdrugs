from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def lung():
    f = Fig(860, 560, "폐 발생 단계와 사람 주수, 마우스 날짜")
    f.text(430, 30, "폐 발생의 다섯 단계", 18, bold=True, anchor="middle")
    x0, W = 150, 680
    X = lambda w: x0 + W * w / 40
    f.text(20, 70, "사람 (주)", 15, bold=True)
    rows = [("배아기", 4, 7, LAMBER, AMBER, "4–7"), ("거짓샘기", 5, 17, LBLUE, BLUE, "5–17"),
            ("세관기", 16, 26, LPURPLE, PURPLE, "16–26"), ("낭포기", 24, 38, LTEAL, TEAL, "24–38"),
            ("폐포기", 36, 40, LRED, RED, "36–")]
    y = 80
    for n, a, b, lc, c, t in rows:
        f.text(130, y + 20, n, 15, c, "end", True)
        f.parts.append(f'<rect x="{X(a)}" y="{y+2}" width="{X(b)-X(a)}" height="26" rx="5" fill="{lc}" stroke="{c}" stroke-width="2"/>')
        f.text((X(a) + X(b)) / 2, y + 20, t, 14, c, "middle", True)
        y += 34
    f.text(X(35.6), 80 + 34 * 4 + 20, "청년기까지", 13, RED, "end")
    f.parts.append(f'<path d="M{X(0)} {y+6} H{X(40)}" stroke="{GRAY}" stroke-width="2"/>')
    for w in range(0, 41, 5):
        f.parts.append(f'<path d="M{X(w)} {y+6} v6" stroke="{GRAY}" stroke-width="2"/>')
        f.text(X(w), y + 28, str(w), 13, anchor="middle")
    f.parts.append(f'<path d="M{X(38)} 74 V{y-30}" stroke="{GRAY}" stroke-width="2" stroke-dasharray="5 4"/>')
    f.text(X(38), 66, "만삭", 13, anchor="middle")

    # mouse
    f.text(20, 322, "마우스", 15, bold=True)
    seg = [("거짓샘기", "E12–E16.5", 150, 160, LBLUE, BLUE), ("세관기", "E16.5–17.5", 310, 100, LPURPLE, PURPLE),
           ("낭포기", "E17.5–P4", 410, 170, LTEAL, TEAL), ("폐포기", "P4–약 P36", 580, 250, LRED, RED)]
    for n, t, x, w, lc, c in seg:
        f.parts.append(f'<rect x="{x}" y="300" width="{w}" height="46" fill="{lc}" stroke="{c}" stroke-width="2"/>')
        tx = 520 if n == "낭포기" else x + w / 2
        f.text(tx, 318, n, 14, c, "middle", True)
        f.text(tx, 338, t, 13, c, "middle")
    f.parts.append(f'<path d="M456 294 V354" stroke="{GRAY}" stroke-width="3"/>')
    f.text(456, 371, "출생", 14, anchor="middle", bold=True)

    f.box(20, 380, 262, 100, ["거짓샘기", "가지가 갈라진다", "약 20세대까지", "숨을 쉴 수 없다"], LBLUE, BLUE, 14)
    f.box(299, 380, 262, 100, ["세관기와 낭포기", "첫 공기-혈액 장벽, AT1과 AT2", "surfactant가 나오기 시작한다", "두 겹 모세혈관의 두꺼운 벽"], LTEAL, TEAL, 14)
    f.box(578, 380, 262, 100, ["폐포기", "이차 중격이 공간을 나눈다", "가스교환 표면의 약 90%", "모세혈관이 한 겹이 된다"], LRED, RED, 14)
    f.text(430, 512, "마우스 막대의 길이는 실제 날짜에 비례하지 않는다.", 14, anchor="middle")
    f.text(430, 536, "사람 주수는 Schittny 2017의 표다. 재태주수와는 약 2주 차이가 있을 수 있다.", 14, anchor="middle")
    f.save("C07_lung.svg")


def heart():
    f = Fig(860, 560, "심장 발생의 순서")
    f.text(430, 30, "심장 발생의 순서 (수정 후 주수, 모식도)", 18, bold=True, anchor="middle")
    cx = [115, 325, 535, 745]
    ts = [("4주 끝", "곧은 심장관"), ("5주", "고리화"), ("6주", "방이 부푼다"), ("6–7주", "중격이 나눈다")]
    for x, (a, b) in zip(cx, ts):
        f.text(x, 66, a, 16, PURPLE, "middle", True)
        f.text(x, 88, b, 15, GRAY, "middle", True)
    for i in range(3):
        f.arrow([(cx[i] + 72, 180), (cx[i + 1] - 78, 180)], GRAY, 3)
    P = f.parts
    # 1 straight tube (arterial end up)
    P.append(f'<rect x="97" y="112" width="36" height="50" rx="8" fill="{LTEAL}" stroke="{TEAL}" stroke-width="2"/>')
    P.append(f'<rect x="97" y="162" width="36" height="46" fill="{LRED}" stroke="{RED}" stroke-width="2"/>')
    P.append(f'<rect x="97" y="208" width="36" height="40" rx="8" fill="{LTEAL}" stroke="{TEAL}" stroke-width="2"/>')
    # 2 loop
    P.append(f'<path d="M330 118 C268 130 270 235 322 236 C372 236 372 180 338 168" fill="none" stroke="{TEAL}" stroke-width="34" stroke-linecap="round"/>')
    P.append(f'<path d="M330 118 C268 130 270 235 322 236 C372 236 372 180 338 168" fill="none" stroke="{LTEAL}" stroke-width="29" stroke-linecap="round"/>')
    P.append(f'<path d="M322 236 C356 236 364 210 358 192" fill="none" stroke="{LRED}" stroke-width="29"/>')
    # 3 chambers
    P.append(f'<rect x="517" y="106" width="36" height="42" rx="6" fill="{LTEAL}" stroke="{TEAL}" stroke-width="2"/>')
    P.append(f'<ellipse cx="535" cy="168" rx="58" ry="24" fill="{LBLUE}" stroke="{BLUE}" stroke-width="2"/>')
    P.append(f'<circle cx="508" cy="222" r="32" fill="{LTEAL}" stroke="{TEAL}" stroke-width="2"/>')
    P.append(f'<circle cx="562" cy="222" r="32" fill="{LRED}" stroke="{RED}" stroke-width="2"/>')
    f.text(535, 173, "심방", 13, BLUE, "middle")
    f.text(506, 227, "우심실", 13, TEAL, "middle")
    f.text(566, 227, "좌심실", 13, RED, "middle")
    # 4 septated
    P.append(f'<rect x="680" y="112" width="130" height="146" rx="26" fill="#ffffff" stroke="{GRAY}" stroke-width="3"/>')
    P.append(f'<path d="M745 114 V148 M745 160 V256" stroke="{PURPLE}" stroke-width="5"/>')
    P.append(f'<path d="M682 180 H704 M786 180 H808" stroke="{GRAY}" stroke-width="3"/>')
    P.append(f'<ellipse cx="745" cy="180" rx="17" ry="8" fill="{PURPLE}"/>')
    f.text(712, 150, "우심방", 13, anchor="middle")
    f.text(779, 150, "좌심방", 13, anchor="middle")
    f.text(712, 224, "우심실", 13, anchor="middle")
    f.text(779, 224, "좌심실", 13, anchor="middle")

    f.box(20, 290, 262, 100, ["첫째 심장영역 (붉은색)", "처음의 심장관을 만든다", "주로 좌심실이 된다", ""], LRED, RED, 14)
    f.box(299, 290, 262, 100, ["둘째 심장영역 (청록색)", "관의 양 끝에 나중에 붙는다", "우심실의 대부분과", "유출로의 거의 모두"], LTEAL, TEAL, 14)
    f.box(578, 290, 262, 100, ["신경능선세포", "바깥에서 유출로로 들어온다", "대동맥과 폐동맥을", "나누는 데 필요하다"], LPURPLE, PURPLE, 14)
    f.text(20, 424, "나뉨이 덜 되면", 16, bold=True)
    f.box(20, 438, 196, 76, ["방실관", "융기가 붙지 않음", "방실중격결손"], size=14)
    f.box(228, 438, 196, 76, ["심방", "일차중격의 부족", "심방중격결손"], size=14)
    f.box(436, 438, 196, 76, ["심실", "마지막 틈이 남음", "심실중격결손"], size=14)
    f.box(644, 438, 196, 76, ["유출로", "나뉨이 없거나 고르지 않음", "총동맥간, 활로 사징"], size=14)
    f.text(430, 544, "넷째 그림은 네 방의 자리만 나타낸다. 보라색이 중격이고 심방 사이 틈은 난원공이다.", 14, anchor="middle")
    f.save("C07_heart.svg")


lung()
heart()
