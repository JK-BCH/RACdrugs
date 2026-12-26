"""B09 그림: 손상에서 회복까지의 시기, AT2 재생의 단계와 갈림."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def timeline():
    f = Fig(860, 560, "급성 폐손상에서 회복까지의 시기와 주요 세포 모식도")
    f.text(30, 34, "사람 ARDS의 병리 시기", 17, GRAY, "start", True)
    cols = [(30, "급성기 1–6일", LRED, RED), (300, "아급성기 7–14일", LAMBER, AMBER),
            (570, "만성기 14일 뒤", LTEAL, TEAL)]
    for x, t, fill, stroke in cols:
        f.box(x, 52, 255, 42, [t], fill, stroke, 16)
    rows = [
        ("상피", ["AT1 파괴, 탈락", "기저막 노출"], ["AT2 증식", "이행 상태 세포"], ["AT1 보충", "또는 이행 상태 지속"]),
        ("폐포액", ["단백 많은 부종", "유리막"], ["일부 흡수"], ["상피가 이어지면", "나머지 흡수"]),
        ("면역", ["호중구, 단핵구", "leukotriene"], ["호중구 자멸사", "lipoxin, Treg"], ["호중구 감소", "대식세포"]),
        ("기질", ["간질 부종"], ["섬유모세포 침윤", "일부 콜라겐"], ["많은 환자는 해소", "일부는 섬유화"]),
    ]
    y = 128
    for name, *cells in rows:
        f.text(30, y - 8, name, 15, GRAY, "start", True)
        for (x, _, fill, stroke), lines in zip(cols, cells):
            f.box(x, y, 255, 58, lines, "#ffffff", stroke)
        for x in (285, 555):
            f.arrow([(x, y + 29), (x + 15, y + 29)], GRAY)
        y += 97
    f.text(430, 520, "사람 병리의 시기에 동물 실험에서 본 매개체(lipoxin, Treg)를 겹쳐 놓은 모식도다.", 13.5, GRAY, "middle")
    f.text(430, 543, "단계는 서로 겹치고, 날짜는 대략의 구분이다.", 13.5, GRAY, "middle")
    f.save("B09_timeline.svg")


def fork():
    f = Fig(860, 560, "AT2 재생의 단계와 회복 또는 실패의 갈림 모식도")
    f.text(30, 34, "AT2에서 AT1으로 가는 단계(마우스)", 17, GRAY, "start", True)
    f.box(30, 90, 150, 62, ["AT2", "증식"], LTEAL, TEAL)
    f.box(240, 90, 150, 62, ["세포주기 정지"], LAMBER, AMBER)
    f.box(450, 90, 170, 62, ["이행 상태", "KRT8 높음"], LAMBER, AMBER)
    f.box(680, 90, 150, 62, ["AT1", "회복"], LBLUE, BLUE)
    f.arrow([(180, 121), (240, 121)], TEAL)
    f.arrow([(390, 121), (450, 121)], TEAL)
    f.arrow([(620, 121), (680, 121)], BLUE)
    f.text(130, 192, "TGF-β 신호", 14.5, PURPLE, "start", True)
    f.parts.append(f'<path d="M130 250 C200 250 240 184 330 184 C420 184 470 200 540 218 C620 234 700 236 830 236" fill="none" stroke="{PURPLE}" stroke-width="3"/>')
    f.text(330, 210, "정지에 필요", 13.5, PURPLE, "middle")
    f.text(755, 224, "꺼져야 분화", 13.5, PURPLE, "middle")
    f.box(400, 300, 270, 62, ["이행 상태에 머묾", "노화 표지, 섬유화와 함께"], LRED, RED)
    f.arrow([(560, 152), (560, 300)], RED)
    f.text(572, 268, "IL-1β·TGF-β 지속, 섬유화 지속", 13.5, RED)
    f.box(30, 300, 270, 62, ["기도 쪽 전구세포 유입", "AT2가 모자랄 때"], LPURPLE, PURPLE)
    f.box(30, 425, 270, 62, ["AT2·AT1로 분화", "Notch가 꺼진다"], LBLUE, BLUE)
    f.box(400, 425, 270, 62, ["Krt5+ 세포가 남음", "Notch 지속, 작은 낭"], LRED, RED)
    f.arrow([(75, 152), (75, 300)], PURPLE)
    f.arrow([(165, 362), (165, 425)], BLUE)
    f.arrow([(300, 340), (350, 340), (350, 456), (400, 456)], RED)
    f.text(430, 522, "마우스 실험을 모은 모식도다. 곡선은 측정값이 아니다.", 13.5, GRAY, "middle")
    f.text(430, 545, "사람의 초기 ARDS에서는 이행 상태 세포가 섬유화 없이도 보인다.", 13.5, GRAY, "middle")
    f.save("B09_fork.svg")


if __name__ == "__main__":
    timeline()
    fork()
