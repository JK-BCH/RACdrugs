from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def phases():
    f = Fig(860, 560, "DAD가 확인된 부검에서 병의 기간별 삼출, 증식, 섬유화 소견의 빈도")
    f.text(430, 34, "DAD가 있던 부검 159명: 소견은 겹쳐서 나타난다", 18, bold=True, anchor="middle")
    x0, y0, h = 90, 450, 340
    Y = lambda v: y0 - h * v / 100
    for v in range(0, 101, 25):
        f.parts.append(f'<path d="M{x0} {Y(v)} H820" stroke="{GRAY}" stroke-width="1" stroke-dasharray="{"0" if v == 0 else "4 4"}"/>')
        f.text(x0 - 10, Y(v) + 5, f"{v}%", 14, anchor="end")
    groups = [("1주 미만", (90, 54, 4)), ("1–3주", (74, 78, 24)), ("3주 초과", (17, 100, 61))]
    cols = [(LRED, RED), (LBLUE, BLUE), (LAMBER, AMBER)]
    for i, (name, vals) in enumerate(groups):
        gx = 120 + i * 240
        for j, v in enumerate(vals):
            x = gx + j * 62
            lc, c = cols[j]
            f.parts.append(f'<rect x="{x}" y="{Y(v)}" width="52" height="{y0 - Y(v)}" fill="{lc}" stroke="{c}" stroke-width="2"/>')
            f.text(x + 26, Y(v) - 8, f"{v}%", 15, c, "middle", True)
        f.text(gx + 88, 478, name, 16, bold=True, anchor="middle")
    for k, (t, (lc, c)) in enumerate(zip(["삼출", "증식", "섬유화"], cols)):
        x = 280 + k * 120
        f.parts.append(f'<rect x="{x}" y="58" width="18" height="18" fill="{lc}" stroke="{c}" stroke-width="2"/>')
        f.text(x + 26, 73, t, 15, c, bold=True)
    f.text(455, 510, "가로축: 병이 시작된 뒤 지난 기간", 14, anchor="middle")
    f.text(455, 540, "사망한 환자의 자료다. 생존자의 빈도로 읽지 않는다. 자료: 10.1016/S2213-2600(13)70053-5", 13, GRAY, "middle")
    f.save("B12_phases.svg")


def path():
    f = Fig(860, 560, "장벽 손상에서 저산소, 사강 증가, 경직된 폐로 가는 경로와 치료가 겨냥하는 곳")
    f.text(430, 32, "ARDS의 경로와 치료가 겨냥하는 곳", 18, bold=True, anchor="middle")
    f.box(60, 55, 340, 62, ["직접 손상 → 상피 먼저", "폐렴, 흡인"], LRED, RED)
    f.box(460, 55, 340, 62, ["간접 손상 → 내피 먼저", "폐 밖의 패혈증, 외상"], LBLUE, BLUE)
    f.box(230, 155, 400, 62, ["장벽이 샌다", "호중구 · 대식세포 · 섬유소"], LPURPLE, PURPLE)
    f.arrow([(230, 117), (330, 153)], RED, 3)
    f.arrow([(630, 117), (530, 153)], BLUE, 3)
    f.box(30, 265, 250, 80, ["단백이 많은 부종", "surfactant 기능 이상", "폐포 허탈"], LAMBER, AMBER)
    f.box(305, 265, 250, 80, ["공기가 드는 폐가", "줄어든다"], LAMBER, AMBER)
    f.box(580, 265, 250, 80, ["미세혈전", "혈관이 눌림", "과팽창"], LAMBER, AMBER)
    f.arrow([(300, 217), (165, 263)], PURPLE, 3)
    f.arrow([(430, 217), (430, 263)], PURPLE, 3)
    f.arrow([(560, 217), (695, 263)], PURPLE, 3)
    f.box(30, 390, 250, 60, ["단락 → 저산소", "FiO2를 올려도 덜 오른다"], LRED, RED)
    f.box(305, 390, 250, 60, ["뻣뻣한 폐", "VILI가 생기기 쉽다"], LRED, RED)
    f.box(580, 390, 250, 60, ["사강 증가", "CO2 배출이 어렵다"], LRED, RED)
    for x in (155, 430, 705):
        f.arrow([(x, 345), (x, 388)], GRAY, 3)
    f.box(30, 485, 250, 50, ["PEEP, 엎드린 자세"], LTEAL, TEAL)
    f.box(305, 485, 250, 50, ["낮은 일회환기량"], LTEAL, TEAL)
    f.box(580, 485, 250, 50, ["과팽창 피하기"], LTEAL, TEAL)
    for x in (155, 430, 705):
        f.arrow([(x, 485), (x, 452)], TEAL, 3)
    f.text(430, 553, "초록 칸: 그 단계를 겨냥한 치료. 모식도이며 크기는 실제 비율이 아니다.", 13, GRAY, "middle")
    f.save("B12_path.svg")


if __name__ == "__main__":
    phases()
    path()
