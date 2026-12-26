#!/usr/bin/env python3
"""B07 그림: tip/stalk 되먹임, 망막과 폐의 VEGF 시기."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def tipstalk():
    f = Fig(860, 600, "VEGF 기울기 속의 tip 세포와 stalk 세포, Notch 되먹임, 안정화 신호 모식도")
    f.text(30, 32, "모세혈관 가지가 뻗는 순서 (모식도)", 16, GRAY, "start", True)
    # VEGF 기울기
    f.parts.append('<defs><linearGradient id="vg" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/>'
                   '<stop offset="1" stop-color="#f2b8b2"/></linearGradient></defs>')
    f.parts.append('<rect x="30" y="50" width="800" height="34" fill="url(#vg)" stroke="#cccccc"/>')
    f.text(44, 72, "VEGF 낮음", 14)
    f.text(816, 72, "VEGF 높음 (저산소 조직)", 14, RED, "end", True)
    # 혈관
    f.box(40, 130, 190, 90, ["안정된 혈관", "Ang1 → Tie2", "증식 거의 없음"], LTEAL, TEAL)
    f.box(230, 130, 150, 90, ["Stalk 세포", "농도에 따라 증식"], LBLUE, BLUE)
    f.box(380, 130, 150, 90, ["Stalk 세포", "Notch 켜짐"], LBLUE, BLUE)
    f.box(530, 130, 170, 90, ["Tip 세포", "기울기를 따라 이동"], LRED, RED)
    for y in (145, 175, 205):
        f.parts.append(f'<path d="M700 {y} C725 {y - 12} 745 {y + 10} 775 {y - 4}" fill="none" stroke="{RED}" stroke-width="3"/>')
    f.text(738, 240, "filopodia", 14, RED, "middle")
    f.box(70, 220, 130, 34, ["혈관주위세포"], LAMBER, AMBER)
    f.text(210, 243, "내피의 PDGF-B가 부른다", 14, AMBER)
    # 되먹임
    f.text(30, 306, "Tip 세포와 옆 세포 사이의 되먹임", 16, GRAY, "start", True)
    f.box(40, 330, 150, 60, ["① VEGF", "VEGFR2를 켠다"], LRED, RED)
    f.box(240, 330, 160, 60, ["② Tip의 Dll4 ↑", "세포막에 나온다"], LRED, RED)
    f.box(450, 330, 170, 60, ["③ 옆 세포의 Notch1", "켜진다"], LBLUE, BLUE)
    f.box(670, 330, 160, 60, ["④ VEGFR2 ↓", "stalk이 된다"], LBLUE, BLUE)
    f.arrow([(190, 360), (240, 360)], RED)
    f.arrow([(400, 360), (450, 360)], BLUE)
    f.arrow([(620, 360), (670, 360)], BLUE)
    # BMP
    f.box(40, 450, 300, 60, ["혈액의 BMP9/10 → ALK1", "BMPR-II·endoglin과 함께, Smad1/5/8"], LPURPLE, PURPLE)
    f.box(450, 450, 170, 60, ["HEY1, HEY2 ↑", "가지를 줄인다"], LPURPLE, PURPLE)
    f.arrow([(340, 480), (450, 480)], PURPLE)
    f.arrow([(535, 390), (535, 450)], BLUE)
    f.text(640, 476, "막으면 가지 과다,", 14, PURPLE)
    f.text(640, 496, "동정맥기형(AVM)", 14, PURPLE)
    f.text(430, 552, "Notch나 ALK1을 막으면 혈관은 늘지만 정상 혈관망이 되지는 않는다", 15, GRAY, "middle", True)
    f.text(430, 578, "Tip 자리는 고정되지 않고 세포끼리 계속 바뀐다", 14, GRAY, "middle")
    f.save("B07_tipstalk.svg")


def two_organs():
    f = Fig(860, 560, "미숙아의 망막과 폐에서 시기에 따른 VEGF 신호와 결과 모식도")
    f.text(30, 32, "같은 VEGF, 다른 시기 (모식도, 측정값이 아니다)", 16, GRAY, "start", True)
    f.parts.append(f'<path d="M130 56 L130 250 L830 250" fill="none" stroke="{GRAY}" stroke-width="1.6"/>')
    f.text(118, 72, "망막의", 14, GRAY, "end")
    f.text(118, 92, "VEGF", 14, GRAY, "end")
    f.parts.append('<path d="M130 160 L830 160" stroke="#bbbbbb" stroke-width="1" stroke-dasharray="5 5"/>')
    f.text(118, 165, "필요한 양", 14, GRAY, "end")
    f.parts.append(f'<path d="M130 160 C160 160 175 222 230 222 L360 222 C450 222 480 90 580 90 C680 90 720 150 825 158" fill="none" stroke="{RED}" stroke-width="4"/>')
    f.parts.append(f'<path d="M430 56 L430 250" stroke="{GRAY}" stroke-width="1.2" stroke-dasharray="4 4"/>')
    f.text(280, 74, "1단계: 모자람", 15, BLUE, "middle", True)
    f.text(630, 74, "2단계: 지나침", 15, RED, "middle", True)
    f.text(130, 272, "출생", 14)
    f.text(430, 272, "ROP 시작 PMA 약 30주", 14, GRAY, "middle")
    f.text(625, 272, "ROP 정점 36–38주", 14, GRAY, "middle")
    f.text(830, 272, "시간", 14, GRAY, "end")
    f.text(60, 336, "망막", 16, GRAY, "middle", True)
    f.box(130, 300, 285, 64, ["혈관 성장 정지, 일부 소실", "산소 과다, IGF-1 부족"], LBLUE, BLUE)
    f.box(445, 300, 385, 64, ["새는 혈관이 증식, 심하면 망막박리", "혈관 없는 망막의 저산소"], LRED, RED)
    f.text(60, 426, "폐", 16, GRAY, "middle", True)
    f.box(130, 390, 700, 64, ["폐포와 모세혈관을 계속 만드는 시기: VEGF가 필요하다", "동물에서 막으면 동맥 밀도 ↓, 폐포 ↓, 우심실비대"], LTEAL, TEAL)
    f.box(445, 484, 385, 56, ["눈의 항VEGF 약은 일부가 혈액으로 샌다", "폐고혈압과의 관계는 아직 불확실"], LAMBER, AMBER)
    f.arrow([(637, 484), (637, 454)], GRAY)
    f.save("B07_two_organs.svg")


if __name__ == "__main__":
    tipstalk()
    two_organs()
