"""C04 그림: 폐용적과 폐용량, 압력-용적 곡선과 시간상수."""
import math
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def path(pts, color, w=3, dash=""):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>'


f = Fig(860, 560, "폐용적 네 가지와 폐용량 네 가지")
TOP, INS, EXP, RES, ZERO = 70, 225, 275, 395, 490
f.text(40, 35, "숨의 기록", 16, GRAY, "start", True)
f.text(520, 35, "폐용적", 16, GRAY, "middle", True)
f.text(715, 35, "폐용량", 16, GRAY, "middle", True)
for y in (TOP, INS, EXP, RES, ZERO):
    f.parts.append(path([(40, y), (840, y)], "#c8c8c8", 1, "5 4"))
mid, amp = (INS + EXP) / 2, (EXP - INS) / 2
pts = [(40 + i, mid + amp * math.cos(i / 25 * math.pi)) for i in range(0, 176)]
x0, y0 = pts[-1]


def ease(a, b, n):
    return [a + (b - a) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(1, n + 1)]


ys = ease(y0, TOP, 60) + ease(TOP, RES, 75) + ease(RES, INS, 45) + ease(INS, EXP, 25)
pts += [(x0 + k + 1, y) for k, y in enumerate(ys)]
f.parts.append(path(pts, BLUE, 3))
f.text(42, 62, "최대로 들이쉰 끝", 13, GRAY, "start")
f.text(42, 217, "평소 들숨 끝", 13, GRAY, "start")
f.text(42, 293, "평소 날숨 끝", 13, GRAY, "start")
f.text(42, 413, "최대로 내쉰 끝", 13, GRAY, "start")
f.text(42, 508, "공기 0", 13, GRAY, "start")
f.box(460, TOP, 120, INS - TOP, ["IRV", "들숨예비량"], LBLUE, BLUE)
f.box(460, INS, 120, EXP - INS, ["VT 일회호흡량"], LRED, RED, 14)
f.box(460, EXP, 120, RES - EXP, ["ERV", "날숨예비량"], LTEAL, TEAL)
f.box(460, RES, 120, ZERO - RES, ["RV", "잔기량"], LAMBER, AMBER)
f.box(605, TOP, 75, EXP - TOP, ["IC", "들숨용량"], LPURPLE, PURPLE, 14)
f.box(605, EXP, 75, ZERO - EXP, ["FRC", "기능", "잔기용량"], LPURPLE, PURPLE, 14)
f.box(690, TOP, 70, RES - TOP, ["VC", "폐활량"], LPURPLE, PURPLE, 14)
f.box(770, TOP, 70, ZERO - TOP, ["TLC", "총폐용량"], LPURPLE, PURPLE, 14)
f.text(40, 535, "모식도. 높이의 비율은 측정값이 아니다. RV가 든 용량(FRC, TLC)은 폐활량계로 재지 못한다.", 13, GRAY, "start")
f.save("C04_volumes.svg")

f = Fig(860, 560, "압력-용적 곡선과 시간상수")
f.text(215, 35, "① 압력-용적 곡선", 16, GRAY, "middle", True)
f.arrow([(60, 460), (60, 65)], GRAY)
f.arrow([(60, 460), (405, 460)], GRAY)
f.text(70, 72, "부피", 14, GRAY, "start")
f.text(400, 484, "압력", 14, GRAY, "end")
sx = [60 + i for i in range(0, 325, 3)]
sig = lambda x: 445 - 330 / (1 + math.exp(-(x - 215) / 34))
f.parts.append(path([(x, sig(x)) for x in sx], BLUE, 4))
for a, b, c in ((75, 115, AMBER), (197, 233, TEAL), (320, 360, RED)):
    f.parts.append(path([(a, sig(a)), (b, sig(b))], c, 9))
f.text(72, 405, "덜 펴짐", 15, AMBER, "start", True)
f.text(72, 385, "유순도 낮음", 13, GRAY, "start")
f.text(240, 285, "평소 숨의 자리", 15, TEAL, "start", True)
f.text(240, 305, "유순도 높음", 13, GRAY, "start")
f.text(340, 85, "과팽창", 15, RED, "middle", True)
f.text(340, 103, "유순도 낮음", 13, GRAY, "middle")

f.text(645, 35, "② 날숨에 비는 속도", 16, GRAY, "middle", True)
f.arrow([(480, 460), (480, 65)], GRAY)
f.arrow([(480, 460), (840, 460)], GRAY)
f.text(490, 72, "남은 부피", 14, GRAY, "start")
f.text(838, 484, "시간", 14, GRAY, "end")
H = 350
for tau, col in ((35, BLUE), (105, PURPLE)):
    f.parts.append(path([(480 + t, 460 - H * math.exp(-t / tau)) for t in range(0, 341, 3)], col, 4))
    y = 460 - H * math.exp(-1)
    f.parts.append(f'<circle cx="{480 + tau}" cy="{y:.1f}" r="6" fill="{col}"/>')
y = 460 - H * math.exp(-1)
f.parts.append(path([(480, y), (840, y)], "#c8c8c8", 1, "5 4"))
f.text(838, y - 8, "1τ: 63%가 비고 37%가 남는다", 13, GRAY, "end")
f.text(560, 170, "τ가 길다 (R × C가 크다)", 14, PURPLE, "start", True)
f.text(560, 190, "날숨이 짧으면 공기가 남는다", 13, GRAY, "start")
f.text(490, 482, "τ가 짧다", 14, BLUE, "start", True)
f.text(490, 500, "뻣뻣한 폐", 13, GRAY, "start")
f.text(40, 540, "모식도. ②는 지수 감소식으로 그렸고 축의 눈금은 임의다. 3τ에 95%가 빈다.", 13, GRAY, "start")
f.save("C04_mechanics.svg")
