#!/usr/bin/env python3
"""B14 그림: 병변이 자라는 순서와 두 갈래 종말, 동맥·정맥 혈전의 조성."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def lesion():
    f = Fig(860, 620, "죽상경화 병변이 자라는 순서와 파열·침식의 두 갈래")
    f.text(430, 30, "지질 침착에서 혈전까지", 20, "#1a1a1a", "middle", True)
    f.text(430, 54, "모식도. 시간 눈금은 없다", 13, GRAY, "middle")

    f.box(20, 80, 200, 70, ["① 내피 기능 이상", "흐트러진 흐름 · NF-kB", "접착분자 발현"], LBLUE, BLUE)
    f.box(240, 80, 200, 70, ["② LDL 통과와 잔류", "caveolae 수송(SR-B1 등)", "proteoglycan에 붙잡힘"], LBLUE, BLUE)
    f.box(460, 80, 200, 70, ["③ 산화·변형 LDL", "단핵구 불러들임", "scavenger 수용체로 삼킴"], LAMBER, AMBER)
    f.box(680, 80, 160, 70, ["④ 거품세포", "지방선조", "대식세포 + SMC"], LAMBER, AMBER)
    f.arrow([(220, 115), (240, 115)])
    f.arrow([(440, 115), (460, 115)])
    f.arrow([(660, 115), (680, 115)])

    f.box(560, 190, 280, 80, ["⑤ 섬유죽종", "대식세포 국소 증식 · 세포자멸",
                              "efferocytosis 실패 → 괴사핵", "SMC가 교원질로 섬유피막을 만든다"], LPURPLE, PURPLE)
    f.arrow([(760, 150), (760, 190)], PURPLE)

    f.box(560, 310, 280, 56, ["⑥ 피막이 얇아진다", "교원질 합성 ↓ · 분해 ↑ (MMP)"], LRED, RED)
    f.arrow([(700, 270), (700, 310)], RED)

    f.box(460, 410, 380, 60, ["파열 (plaque rupture)", "피막이 찢어져 괴사핵의 조직인자가 피에 닿는다"], LRED, RED)
    f.arrow([(650, 366), (650, 410)], RED)

    f.box(20, 310, 400, 80, ["다른 길: 얕은 침식 (superficial erosion)", "피막은 두껍고 지질은 적다",
                             "내피만 벗겨진다 · hyaluronan–TLR2 · 호중구와 NET"], LTEAL, TEAL)
    f.arrow([(560, 230), (470, 230), (470, 310)], TEAL)
    f.text(480, 292, "SMC 많고 대식세포 적은 내막", 13, TEAL, "start")

    f.box(20, 410, 400, 60, ["침식 (plaque erosion)", "온전한 내피 위가 아니라 벗겨진 자리에 혈소판 혈전"], LTEAL, TEAL)
    f.arrow([(220, 390), (220, 410)], TEAL)

    f.box(240, 510, 380, 60, ["⑦ 혈전", "막히면 경색 · 아물면 병변이 한 단계 커진다"], "#f4f6f8", GRAY)
    f.arrow([(220, 470), (220, 540), (240, 540)], TEAL)
    f.arrow([(650, 470), (650, 540), (620, 540)], RED)
    f.text(430, 596, "LDL 수송은 Chooi 2025 종설, efferocytosis 실패와 괴사핵은 Yurdagul 2017, 침식 기전은 Libby 2019를 따랐다.", 13, GRAY, "middle")
    f.save("B14_lesion.svg")


def thrombus():
    f = Fig(860, 560, "동맥 혈전·정맥 혈전·폐색전의 조성")
    f.text(430, 32, "같은 피로 만들어지는데 조성이 다르다", 20, "#1a1a1a", "middle", True)
    f.text(430, 56, "주사전자현미경으로 잰 부피 분율(%). 동맥 45개, 정맥 25개, 폐색전 10개 (Chernysh 2020)", 13, GRAY, "middle")

    data = [("섬유소", RED, (43.3, 35.0, 41.2)),
            ("혈소판", BLUE, (31.3, 0.4, 0.8)),
            ("적혈구", PURPLE, (17.1, 63.4, 48.6)),
            ("백혈구", TEAL, (1.5, 0.3, 5.4))]
    groups = ["동맥 혈전", "정맥 혈전", "폐색전"]
    base, scale = 440, 4.6
    f.arrow([(110, base), (110, 95)], GRAY, 2)
    for v in (0, 20, 40, 60):
        y = base - v * scale
        f.parts.append(f'<line x1="110" y1="{y}" x2="820" y2="{y}" stroke="#dddddd" stroke-width="1"/>')
        f.text(102, y + 5, f"{v}", 13, GRAY, "end")
    f.text(96, 92, "%", 13, GRAY, "end")

    for g, name in enumerate(groups):
        x0 = 150 + g * 230
        for i, (label, color, vals) in enumerate(data):
            v = vals[g]
            h = v * scale
            x = x0 + i * 44
            f.parts.append(f'<rect x="{x}" y="{base - h:.1f}" width="38" height="{h:.1f}" fill="{color}" '
                           f'fill-opacity="0.8" stroke="{color}" stroke-width="1.4"/>')
            f.text(x + 19, base - h - 8, f"{v}", 13, "#1a1a1a", "middle", True)
        f.text(x0 + 88, base + 26, name, 17, "#1a1a1a", "middle", True)

    for i, (label, color, _) in enumerate(data):
        x = 170 + i * 170
        f.parts.append(f'<rect x="{x}" y="{478}" width="16" height="16" fill="{color}" fill-opacity="0.8" stroke="{color}"/>')
        f.text(x + 24, 491, label, 15)

    f.box(150, 510, 290, 38, ["동맥: 높은 전단율, 혈소판 중심"], LRED, RED, 14)
    f.box(470, 510, 290, 38, ["정맥: 낮은 전단율, 적혈구 중심"], LBLUE, BLUE, 14)
    f.save("B14_thrombus.svg")


if __name__ == "__main__":
    lesion()
    thrombus()
