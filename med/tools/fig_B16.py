#!/usr/bin/env python3
"""B16 그림: 허혈 시간과 괴사 범위, 재관류손상의 경로."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def wavefront():
    f = Fig(860, 560, "허혈 시간과 심장벽의 괴사 범위")
    f.text(430, 34, "관상동맥을 막은 시간이 길수록 괴사가 바깥으로 번진다", 20, "#1a1a1a", "middle", True)
    f.text(430, 60, "개의 회선지 폐색(Reimer 1977). 막대 전체가 심장벽의 두께다", 14, GRAY, "middle")
    top, h, w = 110, 330, 110
    for i, (t, p) in enumerate([("40분", 38), ("3시간", 57), ("6시간", 71), ("24시간", 85)]):
        x = 170 + i * 160
        dead = h * p / 100
        f.parts.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{LTEAL}" stroke="{TEAL}" stroke-width="1.6"/>')
        f.parts.append(f'<rect x="{x}" y="{top + h - dead:.1f}" width="{w}" height="{dead:.1f}" fill="{RED}" fill-opacity="0.75" stroke="{RED}" stroke-width="1.6"/>')
        f.text(x + w / 2, top + h - dead / 2 + 8, f"{p}%", 24, "#fff", "middle", True)
        f.text(x + w / 2, top + h + 28, t, 17, "#1a1a1a", "middle", True)
    f.text(155, top + 16, "심외막 쪽", 15, TEAL, "end", True)
    f.text(155, top + h - 6, "심내막 쪽", 15, RED, "end", True)
    f.arrow([(110, top + h - 40), (110, top + 40)], RED, 4)
    f.text(98, top + h / 2, "괴사의", 14, RED, "end")
    f.text(98, top + h / 2 + 20, "진행", 14, RED, "end")
    f.parts.append(f'<rect x="230" y="492" width="16" height="16" fill="{LTEAL}" stroke="{TEAL}"/>')
    f.text(254, 505, "살아 있는 심근(구할 수 있는 부분)", 14)
    f.parts.append(f'<rect x="510" y="492" width="16" height="16" fill="{RED}" fill-opacity="0.75" stroke="{RED}"/>')
    f.text(534, 505, "괴사", 14)
    f.text(430, 540, "40분·3시간·6시간은 폐색 뒤 재관류, 24시간은 영구 결찰. 사람의 시간표가 아니다.", 13, GRAY, "middle")
    f.save("B16_wavefront.svg")


def reperfusion():
    f = Fig(860, 560, "재관류손상의 경로와 시험한 치료")
    f.text(430, 32, "재관류손상: 심근세포의 길과 혈관의 길", 20, "#1a1a1a", "middle", True)
    f.box(30, 60, 370, 84, ["허혈 중", "ATP 감소, 젖산 축적, 세포 안 Ca2+ 증가", "산성 pH가 mPTP를 닫아 둔다"], LBLUE, BLUE)
    f.box(460, 60, 370, 84, ["재관류 첫 몇 분", "산소가 들어와 ROS 급증, Ca2+ 과부하", "pH가 빠르게 정상으로 돌아온다"], LRED, RED)
    f.arrow([(400, 102), (456, 102)], RED, 4)
    f.box(90, 200, 300, 70, ["mPTP가 열린다 (첫 2–3분)", "미토콘드리아 부종, ATP 생산 중단"], LRED, RED)
    f.box(470, 200, 300, 70, ["미세혈관이 막힌다", "색전, 혈소판·백혈구, 부종, 수축"], LPURPLE, PURPLE)
    f.arrow([(560, 144), (560, 172), (240, 172), (240, 196)], RED)
    f.arrow([(650, 144), (650, 196)], PURPLE)
    f.box(90, 318, 300, 56, ["심근세포가 죽는다", "치명적 재관류손상"], "#fff", RED)
    f.box(470, 318, 300, 56, ["MVO와 심근내출혈", "큰 혈관은 열렸는데 조직에 피가 안 돈다"], "#fff", PURPLE)
    f.arrow([(240, 270), (240, 314)], RED)
    f.arrow([(620, 270), (620, 314)], PURPLE)
    f.box(280, 414, 300, 40, ["경색이 커지고 예후가 나빠진다"], LAMBER, AMBER)
    f.arrow([(240, 374), (240, 434), (276, 434)], RED)
    f.arrow([(620, 374), (620, 434), (584, 434)], PURPLE)
    f.box(30, 476, 800, 66, ["큰 임상시험에서 임상 결과를 개선하지 못한 방법",
                             "cyclosporine(CIRCUS) · 후처치(DANAMI-3-iPOST) · 원격허혈처치(CONDI-2) · 일상적 혈전흡인"],
          "#f4f6f8", GRAY)
    f.save("B16_reperfusion.svg")


if __name__ == "__main__":
    wavefront()
    reperfusion()
