"""A14 그림 2장: IVH 기전과 등급, 선별과 PHVD 판단 순서"""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def ivh():
    f = Fig(860, 560, "germinal matrix 출혈이 생기는 길과 등급")
    f.text(30, 36, "IVH가 생기는 길과 등급", 19, "#222", "start", True)
    f.box(30, 60, 250, 104, ["약한 혈관", "혈관주위세포 적음", "fibronectin · GFAP 적음", "VEGF · angiopoietin-2 높음"], LRED, RED, 14)
    f.box(305, 60, 250, 104, ["흔들리는 동맥 혈류", "압력수동 구간", "저관류 뒤 재관류", "pCO2 · 혈압의 빠른 변화"], LBLUE, BLUE, 14)
    f.box(580, 60, 250, 104, ["높은 정맥압", "기흉", "높은 평균기도압", "심한 RDS"], LPURPLE, PURPLE, 14)
    f.arrow([(155, 164), (155, 210), (300, 210)], RED, 2.5)
    f.arrow([(430, 164), (430, 184)], BLUE, 2.5)
    f.arrow([(705, 164), (705, 210), (560, 210)], PURPLE, 2.5)
    f.box(304, 188, 252, 50, ["1등급: GM에 국한된 출혈"], LAMBER, AMBER, 15)
    f.arrow([(430, 238), (430, 266)], GRAY, 2.5)
    f.box(304, 270, 252, 50, ["2등급: 뇌실 안, 확장 없음"], LAMBER, AMBER, 15)
    f.arrow([(430, 320), (430, 348)], GRAY, 2.5)
    f.box(304, 352, 252, 50, ["3등급: 뇌실을 채우고 늘림"], LAMBER, AMBER, 15)
    f.arrow([(556, 377), (606, 377)], PURPLE, 2.5)
    f.box(610, 332, 220, 90, ["말단정맥 배출이 막힘", "→ 백질 울혈", "→ 정맥경색"], LPURPLE, PURPLE, 15)
    f.arrow([(720, 422), (720, 456)], PURPLE, 2.5)
    f.box(610, 460, 220, 70, ["PVHI (이른바 4등급)", "90%가 한쪽"], LPURPLE, PURPLE, 15)
    f.arrow([(304, 377), (254, 377)], TEAL, 2.5)
    f.box(30, 332, 220, 90, ["CSF 흐름과 흡수 장애", "출혈 뒤 7–14일쯤", "PHVD 시작"], LTEAL, TEAL, 15)
    f.text(430, 470, "3등급에서 바로 4등급으로", 14, GRAY)
    f.text(430, 492, "번지는 것이 아니다", 14, GRAY)
    f.text(30, 548, "모식도. 출처: Ballabh 2014, Kluckow 2000, CPS 2020, Cizmeci 2020", 12, GRAY, "start")
    f.save("A14_ivh.svg")


def phvd():
    f = Fig(860, 560, "두부 초음파 선별과 PHVD 판단 순서")
    f.text(30, 36, "선별 초음파에서 PHVD 개입까지", 19, "#222", "start", True)
    f.box(30, 58, 250, 76, ["첫 초음파", "AAP 7–10일까지", "CPS 4–7일"], LBLUE, BLUE, 15)
    f.arrow([(280, 96), (301, 96)], BLUE, 2.5)
    f.box(305, 58, 250, 76, ["4–6주 초음파", "낭성 PVL, PHVD를 찾는다", "(낭은 손상 2–6주 뒤)"], LBLUE, BLUE, 15)
    f.arrow([(555, 96), (576, 96)], BLUE, 2.5)
    f.box(580, 58, 250, 76, ["만삭 연령 또는 퇴원 전", "CPS는 고위험에서만", "MRI는 선택"], LBLUE, BLUE, 15)
    f.arrow([(155, 134), (155, 168)], RED, 2.5)
    f.text(168, 156, "심한 IVH가 있으면", 14, RED, "start")
    f.box(30, 172, 800, 52, ["초음파를 반복해 VI · AHW · TOD를 잰다. 머리둘레와 증상을 기다리지 않는다"], LRED, RED, 15)
    for x, c in ((155, TEAL), (430, GRAY), (705, PURPLE)):
        f.arrow([(x, 224), (x, 256)], c, 2.5)
    f.box(30, 260, 250, 84, ["저위험", "낮은 문턱 아래"], LTEAL, TEAL, 15)
    f.box(305, 260, 250, 84, ["중등도위험", "VI &gt; 97백분위", "AHW &gt; 6 mm 또는 TOD &gt; 25 mm"], LAMBER, AMBER, 15)
    f.box(580, 260, 250, 84, ["고위험", "VI &gt; 97백분위 + 4 mm", "AHW &gt; 10 mm"], LPURPLE, PURPLE, 15)
    for x, c in ((155, TEAL), (430, GRAY), (705, PURPLE)):
        f.arrow([(x, 344), (x, 372)], c, 2.5)
    f.box(30, 376, 250, 96, ["초음파 주 2회 이상", "2주간 안정될 때까지"], LTEAL, TEAL, 15)
    f.box(305, 376, 250, 96, ["신경외과 상의", "요추천자 2–3회", "한 번에 10 mL/kg 목표"], LAMBER, AMBER, 15)
    f.box(580, 376, 250, 96, ["요추천자로 압력을 덜며", "reservoir나", "모상건막하 단락 준비"], LPURPLE, PURPLE, 15)
    f.text(430, 504, "ELVIS 1차 결과(단락술 또는 사망): 낮은 문턱 30%, 높은 문턱 37%, P=0.45", 15, "#222", "middle", True)
    f.text(30, 546, "위험 구역은 전문가 종설의 제안이다. 출처: AAP 2020(간접 확인), CPS 2020, de Vries 2019, El-Dib 2020", 12, GRAY, "start")
    f.save("A14_phvd.svg")


if __name__ == "__main__":
    ivh()
    phvd()
