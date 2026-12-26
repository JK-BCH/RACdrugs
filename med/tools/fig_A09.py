from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER
import math


def wave(f, x0, y, segs, color, amp=16, per=22):
    """segs: [(길이 px, 진폭 배수)]. 진폭 0은 평평한 선."""
    pts, x = [], x0
    for ln, a in segs:
        n = int(ln / 2)
        for i in range(n + 1):
            xx = i * 2
            edge = min(1, xx / per, (ln - xx) / per) if a else 0
            pts.append((x + xx, y - amp * a * max(edge, 0) * math.sin(2 * math.pi * xx / per)))
        x += ln
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    f.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2"/>')


def spo2(f, x0, y, pts):
    d = f"M{x0} {y}"
    px, py = 0, 0
    for a, b in pts:
        m = (px + a) / 2
        d += f" C{x0+m:.0f} {y+py} {x0+m:.0f} {y+b} {x0+a} {y+b}"
        px, py = a, b
    f.parts.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="2.4"/>')


def panel(f, x, y, title, chest, flow, sat, shade, note, col, fill):
    f.parts.append(f'<rect x="{x}" y="{y}" width="405" height="222" rx="8" fill="#fff" stroke="{col}" stroke-width="1.6"/>')
    for a, b in shade:
        f.parts.append(f'<rect x="{x+85+a}" y="{y+36}" width="{b}" height="150" fill="{fill}"/>')
    f.text(x + 14, y + 25, title, 16, col, "start", True)
    f.text(x + 12, y + 67, "가슴", 13)
    f.text(x + 12, y + 114, "기류", 13)
    f.text(x + 12, y + 157, "SpO2", 13, RED)
    wave(f, x + 85, y + 62, chest, BLUE)
    wave(f, x + 85, y + 109, flow, TEAL)
    spo2(f, x + 85, y + 148, sat)
    f.text(x + 202, y + 208, note, 13, GRAY, "middle")


f = Fig(860, 540, "모식도: 중추성, 폐쇄성, 혼합성 무호흡과 주기호흡")
f.text(430, 26, "가슴 움직임과 기류로 유형을 나눈다 (모식도, 측정값이 아니다)", 16, "#1a1a1a", "middle", True)
dip = [(130, 0), (225, 26), (300, 0)]
panel(f, 15, 42, "중추성", [(88, 1), (132, 0), (88, 1)], [(88, 1), (132, 0), (88, 1)], dip,
      [(88, 132)], "가슴과 기류가 함께 멈춘다", BLUE, LBLUE)
panel(f, 440, 42, "폐쇄성", [(88, 1), (132, .75), (88, 1)], [(88, 1), (132, 0), (88, 1)], dip,
      [(88, 132)], "가슴은 움직이는데 기류가 없다", RED, LRED)
panel(f, 15, 280, "혼합성", [(88, 1), (66, 0), (66, .75), (88, 1)], [(88, 1), (132, 0), (88, 1)], dip,
      [(88, 132)], "중추성 멈춤 끝에 상기도가 닫힌다", PURPLE, LPURPLE)
pb = [(66, 1), (44, 0), (66, 1), (44, 0), (66, 1), (22, 0)]
panel(f, 440, 280, "주기호흡", pb, pb,
      [(80, 0), (118, 7), (165, 0), (190, 0), (228, 7), (275, 0), (300, 0)],
      [(66, 44), (176, 44)], "짧은 멈춤이 규칙적으로 되풀이된다", TEAL, LTEAL)
f.text(430, 526, "impedance 모니터는 가슴 움직임만 보므로 폐쇄성 무호흡을 놓친다", 14, RED, "middle", True)
f.save("A09_types.svg")

f = Fig(860, 640, "무호흡이 있는 미숙아에게 접근하는 순서")
f.box(300, 15, 260, 54, ["무호흡", "자세 교정·자극, 필요하면 양압환기"], LRED, RED)
f.box(300, 105, 260, 54, ["미숙 탓으로 돌리기 전에", "이차 원인을 찾는다"], LAMBER, AMBER)
f.box(20, 90, 220, 84, ["의심 단서", "첫날 또는 14일 이후 시작", "갑자기 늘었다, 아파 보인다"])
f.box(620, 90, 220, 84, ["찾을 것", "감염·NEC, IVH·경련, 혈당", "빈혈, PDA, 체온, 약물"])
f.box(620, 215, 220, 54, ["원인이 있으면", "그 원인을 치료한다"], LRED, RED)
f.box(300, 205, 260, 74, ["미숙아 무호흡(AOP)", "반복되거나", "서맥·저산소가 함께 오면 치료"], LBLUE, BLUE)
f.box(90, 325, 320, 74, ["caffeine citrate", "부하 20 mg/kg", "유지 5–10 mg/kg/일"], LTEAL, TEAL)
f.box(450, 325, 320, 74, ["CPAP 등 비침습 보조", "상기도를 열고 FRC를 높인다", "장치와 설정은 A20"], LTEAL, TEAL)
f.box(130, 445, 600, 54, ["중단 시도 (AAP 2016)", "양압 없이 5–7일 무호흡 없음, 또는 교정 33–34주 가운데 먼저 오는 때"], LPURPLE, PURPLE)
f.box(130, 545, 600, 74, ["퇴원 전 관찰", "흔히 5–7일. 재태 30주 이하이거나 늦게까지 무호흡이 있으면 더 길게", "caffeine은 끊은 뒤에도 5–10일 남는다"], LBLUE, BLUE)
f.arrow([(430, 69), (430, 105)])
f.arrow([(240, 132), (300, 132)])
f.arrow([(560, 132), (620, 132)])
f.arrow([(730, 174), (730, 215)], RED)
f.arrow([(430, 159), (430, 205)])
f.arrow([(380, 279), (270, 325)], TEAL)
f.arrow([(480, 279), (590, 325)], TEAL)
f.arrow([(270, 399), (270, 445)], PURPLE)
f.arrow([(590, 399), (590, 445)], PURPLE)
f.arrow([(430, 499), (430, 545)], BLUE)
f.save("A09_flow.svg")
