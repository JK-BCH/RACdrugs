#!/usr/bin/env python3
"""교과서 그림(SVG)을 assets/fig/에 만든다. 장별 함수를 추가해서 쓴다.

    D:/RAC/.venv/Scripts/python.exe tools/figs.py
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "fig"
RED, BLUE, PURPLE, GRAY, TEAL, AMBER = "#b3261e", "#1f4e9c", "#6b3fa0", "#444444", "#0f5f5c", "#8a6d00"
LRED, LBLUE, LPURPLE, LTEAL, LAMBER = "#fbeae8", "#e8eefb", "#f1ebf8", "#e6f4f2", "#fff8e1"
FONT = "'Malgun Gothic','Apple SD Gothic Neo','Noto Sans KR',sans-serif"


class Fig:
    def __init__(self, w, h, title):
        self.w, self.h, self.title, self.parts = w, h, title, []

    def box(self, x, y, w, h, lines, fill="#f4f6f8", stroke=GRAY, size=15):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        top = y + h / 2 - (len(lines) - 1) * (size + 4) / 2 + size * 0.36
        for i, t in enumerate(lines):
            self.text(x + w / 2, round(top + i * (size + 4), 1), t, size if i == 0 else size - 1, "#1a1a1a", "middle", i == 0)

    def text(self, x, y, t, size=14, color=GRAY, anchor="start", bold=False):
        weight = 700 if bold else 400
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{t}</text>')

    def arrow(self, pts, color=GRAY, width=3):
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" marker-end="url(#m{color[1:]})"/>')

    def save(self, name):
        marks = "".join(f'<marker id="m{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="13" markerHeight="13" '
                        f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
                        for c in (RED, BLUE, PURPLE, GRAY, TEAL, AMBER))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" font-family="{FONT}" role="img">'
               f'<title>{self.title}</title><defs>{marks}</defs><rect width="{self.w}" height="{self.h}" fill="#fff"/>\n'
               + "\n".join(self.parts) + "\n</svg>\n")
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(svg, encoding="utf-8")
        print(name)


def c08_fetal():
    f = Fig(860, 690, "태아순환 모식도: 만삭 근처 태아의 혈류 분배와 산소포화도")
    f.box(330, 20, 220, 50, ["머리·상체"])
    f.box(40, 330, 130, 50, ["하대정맥", "SaO2 40–45%"], LBLUE, BLUE)
    f.box(210, 200, 130, 56, ["우심방"], LBLUE, BLUE)
    f.box(210, 330, 130, 56, ["우심실", "SaO2 55%"], LBLUE, BLUE)
    f.box(540, 200, 130, 56, ["좌심방"], LRED, RED)
    f.box(540, 330, 130, 56, ["좌심실", "SaO2 65%"], LRED, RED)
    f.box(385, 300, 110, 56, ["폐", "혈류 16%"])
    f.box(640, 455, 180, 56, ["하행대동맥 55%", "SaO2 60%"], LPURPLE, PURPLE)
    f.box(270, 565, 170, 50, ["하체·복부 장기"])
    f.box(640, 565, 180, 50, ["태반", "가스교환 담당"], LTEAL, TEAL)
    f.arrow([(340, 216), (540, 216)], RED, 4)
    f.text(440, 204, "① 난원공 29%", 15, RED, "middle", True)
    f.arrow([(275, 256), (275, 330)], BLUE)
    f.arrow([(340, 350), (385, 335)], BLUE, 2)
    f.arrow([(495, 310), (556, 256)], RED, 2)
    f.arrow([(605, 256), (605, 330)], RED)
    f.arrow([(275, 386), (275, 483), (640, 483)], PURPLE, 5)
    f.text(450, 473, "② 동맥관 41%", 15, PURPLE, "middle", True)
    f.text(290, 420, "주폐동맥 56%", 14, BLUE)
    f.arrow([(670, 358), (760, 358), (760, 45), (550, 45)], RED, 4)
    f.text(752, 130, "상행대동맥 41%", 14, RED, "end")
    f.arrow([(760, 358), (760, 455)], RED, 2)
    f.arrow([(330, 45), (250, 45), (250, 200)], BLUE)
    f.text(242, 130, "상대정맥 29%", 14, BLUE, "end")
    f.arrow([(670, 511), (670, 540), (355, 540), (355, 565)], PURPLE)
    f.arrow([(760, 511), (760, 565)], PURPLE)
    f.text(752, 556, "제대동맥", 14, PURPLE, "end")
    f.arrow([(270, 590), (130, 590), (130, 380)], BLUE)
    f.arrow([(730, 615), (730, 650), (70, 650), (70, 380)], RED, 4)
    f.text(450, 642, "제대정맥 29% · SaO2 70–80%", 14, RED, "middle")
    f.text(60, 470, "③", 15, RED, "end", True)
    f.text(60, 490, "정맥관", 13, RED, "end", True)
    f.arrow([(105, 330), (105, 228), (210, 228)], BLUE, 4)
    f.text(12, 680, "혈류 %는 만삭 근처 태아 40명 MRI(Prsa 2014), SaO2는 Morton 2016. 다른 자료를 합친 그림이라 합이 딱 맞지 않는다.", 12.5)
    f.save("C08_fetal.svg")


def c08_transition():
    f = Fig(860, 630, "출생 전환 순서도")
    f.box(110, 20, 260, 50, ["첫 숨 · 폐에 공기가 찬다"], LTEAL, TEAL)
    f.box(510, 20, 240, 50, ["제대 결찰"], LTEAL, TEAL)
    f.box(110, 115, 260, 56, ["폐혈관저항(PVR) ↓", "공기 + 산소 + NO·PGI2"])
    f.box(110, 216, 260, 56, ["폐혈류 ↑", "폐정맥 환류 ↑"])
    f.box(110, 317, 260, 50, ["좌심방압 ↑"])
    f.box(400, 115, 190, 56, ["태반이 빠진다", "체혈관저항(SVR) ↑"])
    f.box(630, 115, 200, 56, ["제대정맥 환류가", "끊긴다"])
    f.box(630, 216, 170, 56, ["우심방압 ↓"])
    f.box(400, 216, 190, 56, ["대동맥압 &gt;", "폐동맥압"])
    f.box(110, 430, 260, 60, ["① 난원공이 눌려 닫힌다", "좌심방압 &gt; 우심방압"], LRED, RED)
    f.box(400, 430, 190, 60, ["② 동맥관 혈류 역전", "좌 → 우"], LPURPLE, PURPLE)
    f.box(630, 430, 200, 60, ["③ 정맥관이 닫힌다", "혈류 감소"], LRED, RED)
    f.box(340, 545, 310, 60, ["동맥관 평활근 수축 → 영구 폐쇄", "산소 ↑ + PGE2 ↓"], LPURPLE, PURPLE)
    for x, y1, y2 in ((240, 70, 115), (240, 171, 216), (240, 272, 317), (240, 367, 430),
                      (495, 171, 216), (495, 272, 430), (495, 490, 545), (715, 171, 216)):
        f.arrow([(x, y1), (x, y2)])
    f.arrow([(590, 70), (590, 92), (495, 92), (495, 115)])
    f.arrow([(680, 70), (680, 92), (730, 92), (730, 115)])
    f.arrow([(817, 171), (817, 430)])
    f.arrow([(715, 272), (715, 395), (330, 395), (330, 430)])
    f.arrow([(370, 143), (385, 143), (385, 244), (400, 244)])
    f.save("C08_transition.svg")


def a07_loop():
    f = Fig(860, 560, "RDS 악순환")
    f.box(300, 20, 260, 56, ["미숙한 폐", "surfactant 부족"], LTEAL, TEAL)
    f.box(590, 130, 240, 56, ["표면장력 ↑", "호기말에 폐포가 허탈"])
    f.box(590, 250, 240, 56, ["FRC ↓ · 유순도 ↓", "호흡일 ↑"])
    f.box(590, 370, 240, 56, ["환기-관류 불균형", "폐내 단락"])
    f.box(300, 480, 260, 56, ["저산소 · 고탄산 · 산증"], LRED, RED)
    f.box(30, 370, 240, 56, ["폐혈관 수축 · PVR ↑", "동맥관·난원공 우좌단락"])
    f.box(30, 250, 240, 56, ["상피·내피 손상", "+ 인공환기의 물리적 손상"])
    f.box(30, 130, 240, 56, ["단백 누출 · 유리질막", "surfactant 기능 억제"])
    f.arrow([(560, 48), (710, 48), (710, 130)])
    f.arrow([(710, 186), (710, 250)])
    f.arrow([(710, 306), (710, 370)])
    f.arrow([(710, 426), (710, 508), (560, 508)])
    f.arrow([(300, 508), (150, 508), (150, 426)])
    f.arrow([(270, 398), (420, 398), (420, 480)])
    f.arrow([(340, 480), (340, 278), (270, 278)])
    f.arrow([(150, 250), (150, 186)])
    f.arrow([(150, 130), (150, 48), (300, 48)])
    f.box(360, 130, 200, 110, ["끊는 지점", "산전 스테로이드", "surfactant 투여", "CPAP · PEEP"], LAMBER, AMBER)
    f.save("A07_loop.svg")


def a07_decision():
    f = Fig(860, 640, "RDS 치료 판단 순서도 (유럽 2022 지침 기준)")
    f.box(270, 20, 320, 56, ["조산아 출생", "제대 결찰 60초 이상 미룸 · 체온 유지"], LTEAL, TEAL)
    f.box(300, 120, 260, 56, ["자발호흡이 있나?"], LAMBER, AMBER)
    f.box(60, 235, 300, 60, ["CPAP 6 cmH2O 이상", "산소는 SpO2 목표에 맞춰 조절"])
    f.box(520, 235, 300, 60, ["환기(T-piece) → 안 되면 삽관", "PIP 20–25 cmH2O"])
    f.box(60, 345, 300, 60, ["CPAP 6 이상인데 FiO2 &gt; 0.30?", "또는 폐초음파가 필요를 시사"], LAMBER, AMBER)
    f.box(520, 345, 300, 60, ["30주 미만인데 안정화로 삽관", "→ surfactant 투여"], LPURPLE, PURPLE)
    f.box(30, 460, 170, 60, ["CPAP 유지", "반복 평가"])
    f.box(250, 460, 270, 60, ["surfactant 투여", "자발호흡이면 LISA 우선"], LPURPLE, PURPLE)
    f.box(250, 565, 570, 56, ["RDS가 이어지고 산소가 계속 필요하면 2회, 드물게 3회", "기흉 등 다른 원인부터 확인 · 가능한 한 빨리 발관해 비침습으로"])
    f.arrow([(430, 76), (430, 120)])
    f.arrow([(300, 148), (210, 148), (210, 235)])
    f.text(225, 138, "예", 15, TEAL, "start", True)
    f.arrow([(560, 148), (670, 148), (670, 235)])
    f.text(605, 138, "아니오", 15, RED, "start", True)
    f.arrow([(210, 295), (210, 345)])
    f.arrow([(670, 295), (670, 345)])
    f.arrow([(115, 405), (115, 460)])
    f.text(75, 440, "아니오", 14, RED, "middle", True)
    f.arrow([(320, 405), (320, 460)])
    f.text(330, 440, "예", 15, TEAL, "start", True)
    f.arrow([(385, 520), (385, 565)])
    f.arrow([(670, 405), (670, 565)])
    f.save("A07_decision.svg")


if __name__ == "__main__":
    c08_fetal()
    c08_transition()
    a07_loop()
    a07_decision()
