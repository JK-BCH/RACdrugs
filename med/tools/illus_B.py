"""B부 삽화. 도구는 illus.py."""
from illus import *  # noqa: F403


def b13():
    f = Il(860, 860, "정상 폐동맥과 PAH 폐동맥의 단면 비교")
    f.lab(190, 34, "정상 근육형 동맥", 19, TEAL, "middle")
    f.lab(665, 34, "PAH", 19, RED, "middle")
    x, y = 190, 235
    for r, c, st in ((172, "#f7e9dc", "#c9a98c"), (134, "#f6b9a4", "none"), (100, "#fbe6ea", "none"), (86, "#fff6f5", "none")):
        disc(f, x, y, r, c, st)
    around(f, "fibroblast-1", x, y, 155, 9, 62, 19, 10)
    around(f, "smooth-muscle-relaxed", x, y, 125, 12, 70, 15)
    around(f, "smooth-muscle-relaxed", x, y, 111, 11, 66, 15, 15)
    wavy(f, x, y, 136, 40, 1.6, 2)
    wavy(f, x, y, 101, 40, 1.8, 2.4)
    around(f, "cell-squamos", x, y, 92, 16, 36, 13)
    for i in range(13):
        r, a = 66 * math.sqrt((i + .5) / 13), i * 2.4
        f.art("erythrocyte", x + r * math.cos(a) - 11, y + r * math.sin(a) - 11, 22, 22, 1, i * 40)
    x = 665
    for r, c, st in ((188, "#f0d9c4", "#c9a98c"), (146, "#f3a78e", "none"), (94, "#f4d3dc", "none"), (34, "#fff6f5", "none")):
        disc(f, x, y, r, c, st)
    around(f, "collagen-2", x, y, 181, 10, 90, 7, 5, .9)
    around(f, "fibroblast-1", x, y, 166, 13, 66, 23, 4)
    for r, n, o in ((136, 12, 0), (119, 10, 14), (103, 9, 4)):
        around(f, "smooth-muscle-relaxed", x, y, r, n, 2 * P * r / n * 1.08, 21, o)
    wavy(f, x, y, 147, 40, 1.6, 2)
    wavy(f, x, y, 93, 34, 2, 2.4)
    for r, n, o in ((82, 8, 0), (67, 7, 20), (52, 5, 8)):
        f.raw(f'<circle cx="{x}" cy="{y}" r="{r - 7}" fill="none" stroke="#b56a80"/>')
        around(f, "fibroblast-1", x, y, r, n, 2 * P * r / n * .95, 17, o)
    around(f, "cell-squamos", x, y, 39, 7, 35, 12)
    for dx, dy in ((-10, -9), (9, 2), (-6, 13)):
        f.art("erythrocyte", x + dx - 9, y + dy - 9, 18, 18)
    for a, n, s in ((38, "macrophage", 44), (62, "lymphocytes-1", 26), (78, "macrophage", 42), (100, "lymphocytes-1", 26),
                    (118, "macrophage", 42), (20, "lymphocytes-1", 26)):
        t = math.radians(a)
        f.art(n, x + 172 * math.cos(t) - s / 2, y + 172 * math.sin(t) - s / 2, s, s)
    for yy, t, p, q, c in ((112, "외막", (293, 118), (538, 118), AMBER), (178, "중막", (299, 190), (561, 178), RED),
                           (244, "내막", (282, 240), (590, 246), PURPLE), (310, "내강", (238, 268), (655, 256), INK)):
        f.lead(405, yy - 5, *p)
        f.lead(449, yy - 5, *q)
        f.lab(427, yy, t, 17, c, "middle")
    rows = (("내막", PURPLE, "내피 단층", "NO · PGI2로 확장, 항혈전", "양파 껍질처럼 겹친 섬유화", "내피 사멸이 먼저, 저항성 클론이 남는다"),
            ("중막", RED, "평활근 1–2층", "두 탄성판 사이", "평활근 비대·증식, 콜라겐 침착", "EndMT로 온 세포도 섞인다"),
            ("외막", AMBER, "얇은 결합조직", "섬유모세포, vasa vasorum", "섬유화와 염증 침윤", "CCL2 → CCR2+ 대식세포"))
    for i, (n, c, a, b, p, q) in enumerate(rows):
        yy = 464 + i * 50
        f.raw(f'<path d="M30 {yy - 24}H830" stroke="#ddd"/>')
        f.lab(427, yy + 6, n, 16, c, "middle")
        f.lab(190, yy - 3, a, 15, INK, "middle")
        f.sub(190, yy + 16, b, "middle")
        f.lab(665, yy - 3, p, 15, INK, "middle")
        f.sub(665, yy + 16, q, "middle")
    f.raw('<path d="M30 592H830" stroke="#999"/>')
    f.lab(427, 658, "세동맥", 16, BLUE, "middle")
    f.sub(427, 677, "70–20 µm", "middle")
    x, y = 105, 665
    disc(f, x, y, 47, "#fbe6ea", "#c98")
    disc(f, x, y, 33, "#fff6f5")
    around(f, "cell-squamos", x, y, 40, 8, 32, 13)
    for dx, dy in ((-13, -9), (10, -4), (-2, 14)):
        f.art("erythrocyte", x + dx - 9, y + dy - 9, 18, 18)
    f.lab(170, 662, "평활근이 거의 없다", 15)
    f.sub(170, 682, "내피만 있는 얇은 벽")
    x = 560
    for r, c, st in ((56, "#f3a78e", "#c98"), (36, "#fbe6ea", "none"), (22, "#fff6f5", "none")):
        disc(f, x, y, r, c, st)
    around(f, "smooth-muscle-relaxed", x, y, 46, 6, 50, 17)
    around(f, "cell-squamos", x, y, 28, 6, 29, 11)
    f.art("erythrocyte", x - 9, y - 9, 18, 18)
    f.lab(630, 652, "없던 평활근이 생긴다", 15)
    f.sub(630, 672, "KLF4 전구세포 하나가 원위로")
    f.sub(630, 690, "가서 클론으로 늘어난다")
    f.box(90, 740, 680, 56, ["내강이 좁아지고 벽이 뻣뻣해진다 → PVR ↑ → 우심실 후부하 ↑",
                             "중막 재형성이 거의 없는 아형도 있고, 그런 폐에도 총상 병변은 있다"], LRED, RED, 15)
    f.text(16, 826, "모식도이며 실제 두께 비율이 아니다. 병변은 직경 500–70 µm 근육형 동맥과 70–20 µm 세동맥에 생긴다(6th WSPH). 총상 병변은 그리지 않았다.", 11.5)
    f.text(16, 846, CRED + " 단면 배치와 층은 직접 그렸다.", 11.5)
    f.out("B13_illus.svg")


if __name__ == "__main__":
    run(globals())
