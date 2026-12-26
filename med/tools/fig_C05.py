from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def hypoxemia():
    f = Fig(860, 560, "저산소혈증 원인을 나누는 순서")
    f.text(430, 30, "저산소혈증의 원인을 나누는 순서", 18, bold=True, anchor="middle")
    f.box(310, 48, 240, 56, ["PaO2가 낮다", "PAO2를 계산해 A-a 차를 본다"], size=14)
    f.arrow([(360, 104), (210, 150)])
    f.arrow([(500, 104), (640, 150)])
    f.box(90, 154, 240, 56, ["A-a 차가 정상", "폐는 산소를 잘 건네준다"], LTEAL, TEAL, 14)
    f.box(520, 154, 240, 56, ["A-a 차가 크다", "건네주는 과정에 문제가 있다"], LAMBER, AMBER, 14)
    f.arrow([(150, 210), (120, 292)], TEAL)
    f.arrow([(270, 210), (305, 292)], TEAL)
    f.text(32, 250, "PaCO2 높음", 13)
    f.text(300, 250, "PaCO2 높지 않음", 13)
    f.box(25, 296, 190, 76, ["저환기", "중추 억제, 신경근육병", "환기를 도와준다"], LTEAL, TEAL, 14)
    f.box(230, 296, 180, 76, ["흡입 PO2 저하", "높은 산", "산소를 준다"], LTEAL, TEAL, 14)
    f.arrow([(580, 210), (530, 292)], BLUE)
    f.arrow([(700, 210), (745, 292)], RED)
    f.text(430, 250, "산소에 잘 오른다", 13)
    f.text(735, 250, "잘 안 오른다", 13)
    f.box(430, 296, 200, 76, ["낮은 V/Q", "가장 흔하다", "드물게 확산 제한"], LBLUE, BLUE, 14)
    f.box(650, 296, 190, 76, ["단락", "V/Q = 0인 폐포", "심장 안 단락도 같다"], LRED, RED, 14)
    f.box(430, 410, 200, 56, ["FiO2를 올리면", "폐포 산소가 오른다"], LBLUE, BLUE, 14)
    f.box(650, 410, 190, 56, ["허탈된 폐포를 연다", "압력, 체위, surfactant"], LRED, RED, 14)
    f.arrow([(530, 372), (530, 406)], BLUE)
    f.arrow([(745, 372), (745, 406)], RED)
    f.text(430, 520, "실제 환자에서는 두 가지 이상이 겹치는 일이 많다. BPD는 낮은 V/Q가 주된 원인이다.", 14, anchor="middle")
    f.save("C05_hypoxemia.svg")


def curve():
    f = Fig(860, 560, "산소해리곡선")
    x0, y0, W, H = 90, 470, 480, 390
    X = lambda p: x0 + W * p / 100
    Y = lambda s: y0 - H * s / 100
    f.text(430, 30, "산소해리곡선과 좌우 이동 (모식도)", 18, bold=True, anchor="middle")
    f.parts.append(f'<path d="M{x0} {Y(100)} V{y0} H{x0+W}" fill="none" stroke="{GRAY}" stroke-width="2"/>')
    for p in (20, 40, 60, 80, 100):
        f.text(X(p), y0 + 20, str(p), 13, anchor="middle")
    for s in (0, 25, 50, 75, 100):
        f.text(x0 - 10, Y(s) + 5, str(s), 13, anchor="end")
    f.text(330, y0 + 44, "산소분압 (mmHg)", 14, anchor="middle")
    f.text(30, 62, "포화도 (%)", 14)
    sat = lambda p: 100 / (23400 / (p ** 3 + 150 * p) + 1) if p > 0 else 0
    for p50, c, w in ((18.3, RED, 3), (26.7, GRAY, 3), (33, BLUE, 3)):
        d = " ".join(f"{'M' if i == 0 else 'L'}{X(i):.1f} {Y(sat(i * 26.7 / p50)):.1f}" for i in range(0, 101))
        f.parts.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')
    f.parts.append(f'<path d="M{x0} {Y(50)} H{X(33)}" stroke="{GRAY}" stroke-dasharray="5 5" fill="none"/>')
    f.parts.append(f'<path d="M{X(60)} {y0} V{Y(100)}" stroke="{GRAY}" stroke-dasharray="5 5" fill="none"/>')
    f.text(X(62), Y(28), "60 아래에서", 13)
    f.text(X(62), Y(23), "가파르게 떨어진다", 13)
    f.text(X(35), Y(49), "P50 높이", 13)
    f.box(600, 80, 240, 100, ["왼쪽: 꽉 잡는다", "HbF, CO", "pH 상승, PCO2 저하", "조산아 제대혈 P50 약 18"], LRED, RED, 14)
    f.box(600, 205, 240, 60, ["성인 기준", "P50 약 26 mmHg"], size=14)
    f.box(600, 290, 240, 100, ["오른쪽: 잘 내준다", "pH 저하, PCO2 상승", "체온 상승", "2,3-DPG 증가"], LBLUE, BLUE, 14)
    f.text(600, 420, "가운데 곡선은 Severinghaus", 13)
    f.text(600, 440, "식으로 그렸고 좌우 곡선은", 13)
    f.text(600, 460, "P50 비율로 옮긴 것이다.", 13)
    f.save("C05_curve.svg")


hypoxemia()
curve()
