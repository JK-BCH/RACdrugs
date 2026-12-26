import math
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 단계 올리기와 삽관 판단
f = Fig(860, 690, "비침습 보조 중 악화할 때의 판단: 기구, 기흉, surfactant, 단계 올리기, 삽관")
f.text(430, 28, "비침습 보조에서 나빠질 때 (문턱은 유럽 지침과 시험 기준)", 17, GRAY, "middle", True)
f.box(230, 48, 400, 66, ["CPAP 6–8 cmH2O 또는 NIPPV로 시작", "SpO2 90–94%"], LBLUE, BLUE)
f.arrow([(430, 114), (430, 140)], GRAY)
f.box(230, 142, 400, 66, ["FiO2가 오르거나 호흡이 힘들다", "프롱, 입, 분비물, 위 팽창을 먼저 본다"], LAMBER, AMBER)
f.arrow([(630, 175), (672, 175)], PURPLE)
f.box(674, 132, 172, 86, ["갑자기 나빠짐", "기흉을 찾는다", "투과조명, 초음파"], LPURPLE, PURPLE)
f.arrow([(430, 208), (430, 234)], GRAY)
f.box(230, 236, 400, 66, ["RDS이고 CPAP 6 이상에서", "FiO2 &gt; 0.30인가?"], LAMBER, AMBER)
f.arrow([(230, 269), (188, 269)], TEAL)
f.text(209, 258, "예", 15, TEAL, "middle", True)
f.box(14, 226, 172, 86, ["surfactant", "자발호흡이 있으면", "LISA"], LTEAL, TEAL)
f.arrow([(430, 302), (430, 328)], GRAY)
f.box(230, 330, 400, 66, ["단계 올리기", "압력을 올리거나 NIPPV로. HFNC면 CPAP으로"], LBLUE, BLUE)
f.arrow([(100, 312), (100, 363), (228, 363)], TEAL)
f.arrow([(430, 396), (430, 422)], GRAY)
f.box(150, 424, 560, 128, ["허용한 최대 보조에서도 하나라도 해당하는가?", "산소: FiO2 0.40 이상이 이어짐", "산증: pH 7.20 이하 + CO2 60 mmHg 초과", "무호흡: 자극 6시간에 6회, 양압환기 24시간에 2회", "호흡이 지치거나 순환이 무너짐"], LAMBER, AMBER)
f.arrow([(300, 552), (220, 590)], TEAL)
f.text(222, 580, "아니오", 15, TEAL, "end", True)
f.arrow([(560, 552), (640, 590)], RED)
f.text(644, 580, "예", 15, RED, "start", True)
f.box(40, 592, 340, 66, ["비침습 보조를 이어 간다", "원인을 치료하고 자주 다시 본다"], LTEAL, TEAL)
f.box(480, 592, 340, 66, ["삽관", "환기 설정은 A21"], LRED, RED)
f.save("A20_failure.svg")

# 2. 네 방식의 압력 모양(모식도)
g = Fig(860, 560, "CPAP, NIPPV, HFNC, NHFOV의 압력-시간 모식도")
g.text(430, 28, "네 방식의 압력 모양 (모식도, 실제로 잰 값이 아니다)", 17, GRAY, "middle", True)

def panel(x, y, title, note1, note2, color, fn, dash=False):
    w, h = 340, 120
    g.text(x, y, title, 16, color, "start", True)
    g.arrow([(x, y + 14 + h), (x, y + 14)], GRAY, 1.5)
    g.arrow([(x, y + 14 + h), (x + w + 14, y + 14 + h)], GRAY, 1.5)
    pts = []
    for i in range(0, w * 2 + 1):
        t = i / 2
        pts.append(f"{x + t:.1f},{y + 14 + h - fn(t):.1f}")
    d = ' stroke-dasharray="7 6"' if dash else ""
    g.parts.append(f'<path d="M {" L ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.5"{d}/>')
    g.text(x, y + 14 + h + 24, note1, 15, GRAY)
    g.text(x, y + 14 + h + 46, note2, 15, GRAY)

breath = lambda t: 4 * math.sin(2 * math.pi * t / 56)

def nippv(t):
    p = t % 112
    if p < 6: return 44 + 56 * p / 6
    if p < 28: return 100
    if p < 36: return 100 - 56 * (p - 28) / 8
    return 44 + 3 * math.sin(2 * math.pi * t / 56)

panel(50, 66, "CPAP", "일정한 압력. 잔물결은 아기의 숨", "시작 6–8 cmH2O", BLUE, lambda t: 46 + breath(t))
panel(470, 66, "NIPPV", "CPAP 위에 압력을 주기적으로 더함", "PIP 15–22, PEEP 5–8 cmH2O", PURPLE, nippv)
panel(50, 320, "HFNC", "압력이 생기지만 재지 못한다(점선)", "2–8 L/min, 사강의 CO2를 씻어 냄", TEAL, lambda t: 30 + 2 * breath(t), True)
panel(470, 320, "NHFOV", "CPAP 위에 작은 진동. 시작 10 Hz", "MAP 6 또는 10 cmH2O로 시작", RED, lambda t: 52 + breath(t) + 14 * math.sin(2 * math.pi * t / 9))
g.text(62, 92, "압력", 15, GRAY)
g.text(430, 540, "가로축은 시간, 세로축은 코로 준 압력이다. 폐에 닿는 압력은 누출 때문에 더 낮을 수 있다.", 15, GRAY, "middle")
g.save("A20_modes.svg")
