from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 심초음파의 폐고혈압 가능성
f = Fig(860, 560, "심초음파로 폐고혈압 가능성을 정하는 순서: 삼첨판 역류 속도와 다른 징후로 낮음, 중간, 높음을 가른다")
f.text(430, 28, "폐고혈압의 심초음파 가능성 (ESC/ERS 2022를 바탕으로 정리)", 17, GRAY, "middle", True)
f.box(230, 46, 400, 60, ["삼첨판 역류 최고 속도(TRV)를 잰다", "여러 창에서 가장 높은 값"], LBLUE, BLUE)
f.arrow([(300, 106), (150, 140)], GRAY)
f.arrow([(430, 106), (430, 140)], GRAY)
f.arrow([(560, 106), (710, 140)], GRAY)
f.box(20, 142, 260, 58, ["2.8 m/s 이하", "또는 잴 수 없음"], LBLUE, BLUE)
f.box(300, 142, 260, 58, ["2.9–3.4 m/s"], LBLUE, BLUE)
f.box(580, 142, 260, 58, ["3.4 m/s 초과"], LBLUE, BLUE)
f.arrow([(150, 200), (150, 226)], GRAY)
f.arrow([(430, 200), (430, 226)], GRAY)
f.box(20, 228, 540, 44, ["다른 징후가 A, B, C 중 두 범주 이상에서 나오는가?"], LPURPLE, PURPLE)
f.arrow([(80, 272), (80, 318)], GRAY)
f.text(90, 300, "아니오", 14, GRAY)
f.arrow([(220, 272), (220, 318)], PURPLE)
f.text(230, 300, "예", 14, PURPLE)
f.arrow([(370, 272), (370, 318)], GRAY)
f.text(380, 300, "아니오", 14, GRAY)
f.arrow([(530, 272), (530, 296), (620, 296), (620, 318)], PURPLE)
f.text(540, 290, "예", 14, PURPLE)
f.arrow([(740, 200), (740, 318)], RED)
f.text(750, 262, "징후와 무관", 14, RED)
f.box(20, 320, 130, 48, ["낮음"], LTEAL, TEAL)
f.box(170, 320, 270, 48, ["중간"], LAMBER, AMBER)
f.box(580, 320, 260, 48, ["높음"], LRED, RED)
f.arrow([(85, 368), (85, 394)], TEAL)
f.arrow([(305, 368), (305, 394)], GRAY)
f.arrow([(710, 368), (710, 394)], RED)
f.box(20, 396, 130, 76, ["다른 진단을", "찾는다"], LTEAL, TEAL)
f.box(170, 396, 390, 76, ["심초음파 추적", "위험인자(PAH, 만성 혈전색전)가 있으면", "더 검사"], LAMBER, AMBER)
f.box(580, 396, 260, 76, ["더 검사", "치료가 달라지면", "우심도자"], LRED, RED)
f.text(20, 500, "A 심실: RV/LV 비 &gt; 1.0, 편심 지수 &gt; 1.1, TAPSE/PASP &lt; 0.55", 14, GRAY)
f.text(20, 522, "B 폐동맥: 가속시간 &lt; 105 ms 또는 절흔, 폐동맥판 역류 &gt; 2.2 m/s, 지름 &gt; 25 mm 또는 근부보다 큼", 14, GRAY)
f.text(20, 544, "C 하대정맥 &gt; 21 mm와 허탈 감소, 우심방 면적 &gt; 18 cm²", 14, GRAY)
f.save("B19_echo_prob.svg")

# 2. 도관이 지나는 네 위치의 파형(모식도)
g = Fig(860, 560, "우심도자의 네 파형 모식도: 우심방, 우심실, 폐동맥, 쐐기압")
g.text(430, 28, "도관이 지나는 네 위치의 압력 파형 (모식도, 측정 자료 아님)", 17, GRAY, "middle", True)
X0, X1, Y0 = 70, 840, 400
S = 11.0  # px/mmHg
y = lambda p: Y0 - p * S
for p in (0, 5, 10, 15, 20, 25):
    g.parts.append(f'<line x1="{X0}" y1="{y(p)}" x2="{X1}" y2="{y(p)}" stroke="#ddd" stroke-width="1"/>')
    g.text(X0 - 8, y(p) + 5, str(p), 14, GRAY, "end")
g.text(20, 90, "mmHg", 14, GRAY)
import math
W = 190
def beatpath(x0, fn, col, n=3, w=54):
    pts = []
    for i in range(n * 60 + 1):
        t = i / 60
        pts.append(f"{x0 + t * w:.1f},{y(fn(t % 1.0)):.1f}")
    g.parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.4"/>')
bump = lambda t, c, s, a: a * sum(math.exp(-((t - c + k) / s) ** 2) for k in (-1, 0, 1))
ra = lambda t: 2.4 + bump(t, .12, .08, 3.2) + bump(t, .62, .11, 2.4)
wedge = lambda t: 6.5 + bump(t, .24, .08, 2.6) + bump(t, .74, .11, 4.0)
def rv(t):
    if .2 <= t <= .6:
        return 5 + 19 * math.sin(math.pi * (t - .2) / .4) ** .7 if t < .5 else max(1, 5 + 19 * math.sin(math.pi * (t - .2) / .4) ** .7 - 0)
    if t > .6:
        return 1 + 3 * (t - .6) / .4 + 4 * math.exp(-(t - .6) / .03)
    return 4 + 1 * t / .2
def pa(t):
    if t < .24: return 11.6 - 2.6 * (t / .24)
    if t < .54: return 9 + 15 * math.sin(math.pi * (t - .24) / .42) ** .9
    v = 9 + 15 * math.sin(math.pi * .30 / .42) ** .9
    base = v - 1.6 - (v - 1.6 - 11.6) * ((t - .56) / .44) ** .8 if t >= .56 else v - 1.6 * (t - .54) / .02
    return base + (1.6 * math.exp(-((t - .61) / .03) ** 2) if t >= .56 else 0)
xs = [84, 280, 476, 672]
for x, fn, c in zip(xs, (ra, rv, pa, wedge), (BLUE, RED, PURPLE, TEAL)):
    beatpath(x, fn, c)
for x in xs[1:]:
    g.parts.append(f'<line x1="{x-17}" y1="70" x2="{x-17}" y2="{Y0+4}" stroke="#bbb" stroke-width="1" stroke-dasharray="4 4"/>')
for x, t, c in zip(xs, ("1 우심방", "2 우심실", "3 폐동맥", "4 쐐기"), (BLUE, RED, PURPLE, TEAL)):
    g.text(x + 81, 64, t, 17, c, "middle", True)
g.text(xs[0] + 54 * 1.12, y(5.6) - 10, "a", 15, BLUE, "middle", True)
g.text(xs[0] + 54 * 1.62, y(4.8) - 10, "v", 15, BLUE, "middle", True)
g.text(xs[3] + 54 * 1.24, y(9.1) - 10, "a", 15, TEAL, "middle", True)
g.text(xs[3] + 54 * 1.74, y(10.5) - 10, "v", 15, TEAL, "middle", True)
cols = [(["a파와 v파", "낮은 압력"], LBLUE, BLUE), (["이완기에", "0 가까이 내려감"], LRED, RED),
        (["수축기는 우심실과 같음", "이완기압이 올라감"], LPURPLE, PURPLE), (["다시 a파와 v파", "좌심방압을 전달"], LTEAL, TEAL)]
for x, (t, fl, st) in zip(xs, cols):
    g.box(x - 10, 422, 182, 60, t, fl, st)
g.text(430, 512, "우심실에서 폐동맥으로 넘어가면 이완기압이 올라간다.", 15, GRAY, "middle")
g.text(430, 536, "읽는 시점은 호기말이다. 호흡 변동이 크면 3–4주기 이상을 평균한다.", 15, GRAY, "middle")
g.save("B19_waveforms.svg")
