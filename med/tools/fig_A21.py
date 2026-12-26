from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 설정 -> MAP / 분당환기량 -> PaO2 / PaCO2
f = Fig(860, 600, "환기기 설정이 평균기도압과 분당환기량을 거쳐 PaO2와 PaCO2를 바꾸는 길")
f.text(430, 28, "설정 → 중간 단계 → 혈액가스 (압력 목표 환기)", 17, GRAY, "middle", True)
ys = {"FiO2": 56, "PEEP": 126, "Ti": 196, "PIP": 266, "rate": 336}
f.box(30, 56, 190, 50, ["FiO2 ↑"], LRED, RED)
f.box(30, 126, 190, 50, ["PEEP ↑"], LRED, RED)
f.box(30, 196, 190, 50, ["Ti ↑"], LRED, RED)
f.box(30, 266, 190, 50, ["PIP ↑"], LPURPLE, PURPLE)
f.box(30, 336, 190, 50, ["환기수 ↑"], LBLUE, BLUE)
f.box(370, 140, 200, 60, ["평균기도압(MAP) ↑"], LRED, RED)
f.box(370, 300, 200, 60, ["분당환기량 ↑", "(Vt × 환기수)"], LBLUE, BLUE)
f.box(670, 100, 160, 60, ["PaO2 ↑"], LRED, RED)
f.box(670, 300, 160, 60, ["PaCO2 ↓"], LBLUE, BLUE)
f.arrow([(220, 81), (640, 81), (640, 118), (668, 118)], RED)
f.arrow([(220, 151), (368, 160)], RED)
f.arrow([(220, 215), (368, 178)], RED)
f.arrow([(220, 283), (300, 283), (300, 192), (368, 192)], PURPLE)
f.arrow([(220, 300), (368, 318)], PURPLE)
f.arrow([(220, 361), (368, 342)], BLUE)
f.arrow([(570, 165), (620, 165), (620, 144), (668, 144)], RED)
f.arrow([(570, 330), (668, 330)], BLUE)
f.box(596, 200, 250, 78, ["예외 1: PIP를 두고 PEEP만 ↑", "ΔP가 줄어 Vt ↓, PaCO2 ↑"], LAMBER, AMBER, 14)
f.box(596, 380, 250, 78, ["예외 2: 과팽창", "사강 ↑, 유순도 ↓, PaCO2 ↑"], LAMBER, AMBER, 14)
f.text(30, 432, "고빈도진동환기(HFOV)", 16, GRAY, "start", True)
f.box(30, 446, 250, 60, ["CDP ↑, FiO2 ↑", "→ PaO2 ↑"], LRED, RED)
f.box(300, 446, 250, 60, ["진폭 ↑", "→ PaCO2 ↓"], LBLUE, BLUE)
f.box(30, 520, 250, 60, ["주파수 ↓ (VG 없음)", "→ PaCO2 ↓"], LTEAL, TEAL)
f.box(300, 520, 250, 60, ["주파수 ↑ (VG 있음)", "→ PaCO2 ↓"], LTEAL, TEAL)
f.text(596, 500, "DCO2 = VO² × f", 16, GRAY, "start", True)
f.text(596, 526, "VG가 없으면 f를 내릴 때", 14, GRAY, "start")
f.text(596, 548, "VO가 커진다.", 14, GRAY, "start")
f.save("A21_settings.svg")

# 2. 혈액가스 일곱 단계
f = Fig(860, 620, "신생아 혈액가스를 읽는 일곱 단계와 판단")
f.text(430, 28, "신생아 혈액가스를 읽는 일곱 단계", 17, GRAY, "middle", True)
S = [
 ("1. 표본", "동맥 / 모세 / 정맥, 관류와 기포", "아기와 맞지 않으면 다시 뽑는다", LTEAL, TEAL),
 ("2. pH", "산증인가 알칼리증인가", "이탈 중에는 7.22 초과를 본다", LPURPLE, PURPLE),
 ("3. PaCO2", "호흡이 pH를 설명하는가", "35 mmHg 미만이면 과환기부터 찾는다", LBLUE, BLUE),
 ("4. HCO3, BE", "대사가 pH를 설명하는가", "낮으면 젖산, 음이온 차이를 본다", LAMBER, AMBER),
 ("5. 보상", "예상 PaCO2 = 1.5 × HCO3 + 8 ± 2", "예상보다 높으면 환기도 모자란다", LPURPLE, PURPLE),
 ("6. 산소화", "PaO2를 FiO2, MAP과 함께", "OI = MAP × FiO2 × 100 ÷ PaO2", LRED, RED),
 ("7. 결정", "아기, 설정, 앞의 값과의 차이", "하나만 바꾸고 다시 잰다", LTEAL, TEAL),
]
y = 48
for i, (a, b, c, lf, st) in enumerate(S):
    f.box(20, y, 150, 60, [a], lf, st, 16)
    f.box(190, y, 310, 60, [b], "#ffffff", st)
    f.box(520, y, 320, 60, [c], "#ffffff", st)
    if i < 6:
        f.arrow([(95, y + 60), (95, y + 79)], GRAY)
    y += 80
f.save("A21_abg.svg")
