"""C03 그림: 방·판막·전도계 순서, 혈관 종류별 벽."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

f = Fig(860, 620, "피가 지나는 방과 판막, 전도계의 순서")
f.text(30, 32, "피의 길 (괄호는 지나는 판막)", 16, "#222", "start", True)
f.box(30, 50, 180, 60, ["대정맥", "SVC · IVC"], LBLUE, BLUE)
f.box(30, 160, 180, 60, ["우심방", "산소 적은 피"], LBLUE, BLUE)
f.box(30, 270, 180, 60, ["우심실", "낮은 압력"], LBLUE, BLUE)
f.arrow([(120, 110), (120, 160)], BLUE)
f.arrow([(120, 220), (120, 270)], BLUE)
f.text(130, 250, "(삼첨판)", 14, BLUE, "start")
f.box(340, 50, 180, 60, ["폐", "산소를 얻는다"], LPURPLE, PURPLE)
f.arrow([(210, 300), (275, 300), (275, 80), (340, 80)], BLUE)
f.text(283, 200, "(폐동맥판)", 14, BLUE, "start")
f.text(283, 220, "폐동맥", 14, BLUE, "start")
f.box(650, 50, 180, 60, ["좌심방", "산소 많은 피"], LRED, RED)
f.arrow([(520, 80), (650, 80)], RED)
f.text(585, 70, "폐정맥 4개", 14, RED, "middle")
f.box(650, 160, 180, 60, ["좌심실", "높은 압력"], LRED, RED)
f.arrow([(740, 110), (740, 160)], RED)
f.text(750, 140, "(승모판)", 14, RED, "start")
f.box(650, 270, 180, 60, ["대동맥", "온몸으로"], LRED, RED)
f.arrow([(740, 220), (740, 270)], RED)
f.text(750, 250, "(대동맥판)", 14, RED, "start")
f.box(420, 270, 150, 60, ["온몸", "산소를 쓴다"])
f.arrow([(650, 300), (570, 300)], RED)
f.arrow([(495, 330), (495, 360), (16, 360), (16, 80), (30, 80)], BLUE)
f.text(30, 405, "전기의 길", 16, "#222", "start", True)
f.box(30, 420, 135, 62, ["동결절", "박동원"], LAMBER, AMBER)
f.box(195, 420, 135, 62, ["심방근", "약 80 cm/s"])
f.box(360, 420, 135, 62, ["방실결절", "2–10 cm/s"], LRED, RED)
f.box(525, 420, 135, 62, ["히스 · Purkinje", "약 150 cm/s"], LTEAL, TEAL)
f.box(690, 420, 135, 62, ["심실근", "수축"])
for x in (165, 330, 495, 660):
    f.arrow([(x, 451), (x + 30, 451)], GRAY)
f.text(427, 508, "느리다: 심실이 찰 시간을 번다", 14, RED, "middle")
f.arrow([(178, 540), (680, 540)], PURPLE)
f.text(430, 562, "PR 간격 120–200 ms (사람)", 14, PURPLE, "middle")
f.text(30, 600, "모식도. 전도 속도는 동물 자료가 섞인 값이다(Temple 2013). 방실결절 값은 토끼의 느린길이다.", 13)
f.save("C03_heart.svg")

f = Fig(860, 560, "혈관 종류별 벽의 구성과 하는 일")
def ring(cx, cy, layers, lumen):
    r = lumen + sum(t for t, _ in layers)
    for t, c in reversed(layers):
        f.parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="#666" stroke-width="0.8"/>')
        r -= t
    f.parts.append(f'<circle cx="{cx}" cy="{cy}" r="{lumen}" fill="#fff" stroke="#666" stroke-width="0.8"/>')
IN, ME, AD = "#1f77b4", "#e8a0a0", "#e6dcc3"
def rings(cx, cy, r, n, gap):
    for i in range(n):
        f.parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r + i*gap}" fill="none" stroke="#7a3fa0" stroke-width="1.6"/>')
ring(100, 140, [(3, IN), (24, ME), (10, AD)], 38); rings(100, 140, 45, 5, 4.5)
ring(275, 140, [(3, IN), (22, ME), (10, AD)], 22); rings(275, 140, 25, 1, 0)
ring(430, 140, [(3, IN), (11, ME), (4, AD)], 9)
ring(570, 140, [(3, IN)], 9)
f.parts.append('<ellipse cx="570" cy="125" rx="9" ry="4" fill="#2a9d8f"/>')
ring(740, 140, [(3, IN), (6, ME), (9, AD)], 48)
cols = [(100, "탄성동맥", ["대동맥 · 큰 폐동맥", "늘었다가 밀어 준다"]),
        (275, "근육동맥", ["관상동맥 등", "기관으로 나눠 보낸다"]),
        (430, "세동맥", ["저항의 주된 자리", "흐름을 나눈다"]),
        (570, "모세혈관", ["내피 + pericyte", "물질 교환"]),
        (740, "정맥", ["얇고 잘 늘어난다", "피의 약 70%를 담는다"])]
for x, t, ls in cols:
    f.text(x, 245, t, 16, "#222", "middle", True)
    for i, l in enumerate(ls):
        f.text(x, 268 + 20 * i, l, 13, "#333", "middle")
f.text(30, 340, "층의 색", 16, "#222", "start", True)
for i, (c, t) in enumerate([(IN, "내막: 내피세포 한 겹"), (ME, "중막: 평활근 · 탄성 섬유"), (AD, "외막: 섬유성 결합조직"), ("#7a3fa0", "보라 선: 탄성판"), ("#2a9d8f", "초록: pericyte")]):
    y = 360 + 27 * i
    f.parts.append(f'<rect x="30" y="{y}" width="26" height="16" fill="{c}" stroke="#666"/>')
    f.text(66, y + 14, t, 14, "#222", "start")
f.box(420, 335, 410, 130, ["출생 뒤 폐동맥벽 (사람, 1973)", "200 µm보다 가는 동맥: 곧바로 얇아진다", "더 굵은 동맥: 4개월까지 걸린다", "아이의 acinus 안 동맥에는 근육이 거의 없다"], LBLUE, BLUE)
f.text(30, 535, "모식도. 지름과 벽 두께의 비율은 실제 크기가 아니다. 층의 구분을 보이려고 과장했다.", 13)
f.save("C03_vessel.svg")
