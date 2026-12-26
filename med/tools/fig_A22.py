from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 관류와 원인으로 나누는 접근
f = Fig(860, 640, "낮은 혈압의 접근: 측정 확인, 관류 평가, 되돌릴 원인, 병태에 맞춘 치료")
f.text(430, 28, "낮은 혈압을 본 뒤의 순서 (공부용 정리)", 17, GRAY, "middle", True)
f.box(230, 46, 400, 66, ["낮은 혈압 또는 나빠 보이는 아기", "커프 폭, 동맥압 파형, 영점을 확인"], LBLUE, BLUE)
f.arrow([(430, 112), (430, 138)], GRAY)
f.box(230, 140, 400, 86, ["관류가 나쁜가?", "CRT, 심박수, 젖산 추세, 소변량", "심초음파: 수축력, 박출량, 단락"], LAMBER, AMBER)
f.arrow([(630, 183), (664, 183)], TEAL)
f.text(653, 122, "아니오", 15, TEAL, "middle", True)
f.box(676, 130, 170, 106, ["지켜보며 재평가", "첫 사흘 미숙아", "구제 기준을", "미리 정한다"], LTEAL, TEAL)
f.arrow([(430, 226), (430, 262)], RED)
f.text(442, 250, "예", 15, RED, "start", True)
f.box(230, 264, 400, 66, ["되돌릴 원인을 먼저 찾는다", "환기 설정과 흉부 사진도 함께 본다"], LRED, RED)
xs = [14, 184, 354, 524, 694]
rows = [(["저혈량", "출혈, 장 손실", "용적 보충", "출혈이면 적혈구"], LBLUE, BLUE),
        (["심장성", "HIE, 심근염", "강심제", "수액은 조심"], LPURPLE, PURPLE),
        (["분포성", "패혈증, NEC", "혈관수축제", "항생제"], LAMBER, AMBER),
        (["폐쇄성", "긴장성 기흉", "심장눌림증", "바늘로 배출"], LRED, RED),
        (["동맥관 의존", "HLHS, CoA", "대퇴맥 확인", "PGE1 시작"], LTEAL, TEAL)]
for x, (ls, a, b) in zip(xs, rows):
    f.arrow([(430, 330), (430, 356), (x + 76, 356), (x + 76, 382)] if x != 354 else [(430, 330), (430, 382)], GRAY)
    f.box(x, 384, 152, 106, ls, a, b)
    f.arrow([(x + 76, 490), (x + 76, 532)], GRAY)
f.box(14, 534, 832, 86, ["혈압이 아니라 관류로 다시 판정한다", "CRT, 젖산, 소변량, 심초음파가 좋아졌는가?", "좋아지지 않으면 진단과 약을 다시 본다. 원인은 둘 이상 겹칠 수 있다"], LBLUE, BLUE)
f.save("A22_approach.svg")

# 2. 병태에 따라 먼저 떠올릴 약
g = Fig(860, 600, "수축기와 이완기 혈압, 심초음파로 병태를 추정하고 약을 고르는 그림")
g.text(430, 28, "병태에 따라 먼저 떠올릴 약 (단위 µg/kg/min, 2024년 종설을 정리)", 17, GRAY, "middle", True)
cols = [(14, "수축기가 낮다", ["수축기가 낮다", "좌심실 박출 저하", "심장성, PPHN, 패혈증"], LPURPLE, PURPLE),
        (300, "이완기가 낮다", ["이완기가 낮다", "낮은 저항 또는 용적 부족", "패혈증, PDA, 저혈량"], LAMBER, AMBER),
        (586, "둘 다 낮다", ["둘 다 낮다", "섞였거나 진행한 상태", "심초음파로 우세한 쪽 확인"], LRED, RED)]
for x, _, ls, a, b in cols:
    g.box(x, 48, 260, 86, ls, a, b)
    g.arrow([(x + 130, 134), (x + 130, 168)], GRAY)
g.box(14, 170, 260, 128, ["수축력을 올린다", "dobutamine 5–20", "저용량 epinephrine 0.02–0.1", "후부하가 높으면 milrinone", "수액은 조심"], LPURPLE, PURPLE)
g.box(300, 170, 260, 128, ["원인 교정 + 혈관수축", "용적 부족이면 10–20 mL/kg", "norepinephrine 0.01–0.3", "vasopressin (U 단위)", "PDA는 심초음파로 확인"], LAMBER, AMBER)
g.box(586, 170, 260, 128, ["약을 겹쳐 쓰는 일이 많다", "epinephrine 0.05–1.0", "dopamine 2–20", "불응: hydrocortisone", "원인을 다시 찾는다"], LRED, RED)
g.text(430, 334, "약의 작용 방향 (모식도: 측정값이 아니다)", 16, GRAY, "middle", True)
hx = [150, 330, 470, 610, 750]
for x, t in zip(hx, ["약", "수축력", "SVR", "심박수", "PVR"]):
    g.text(x, 364, t, 15, GRAY, "middle", True)
tab = [("dobutamine", "↑↑", "↓", "↑", "↓ 또는 변화 적음"), ("dopamine", "↑", "↑ (고용량)", "↑", "↑ 가능"),
       ("epinephrine", "↑↑", "저 ↓, 고 ↑", "↑↑", "용량에 따라"), ("norepinephrine", "↑ (약함)", "↑↑", "변함", "다양"),
       ("milrinone", "↑", "↓", "↑ 가능", "↓"), ("vasopressin", "0", "↑↑", "0", "사람 자료 부족")]
for i, r in enumerate(tab):
    for x, t in zip(hx, r):
        g.text(x, 392 + 26 * i, t, 15, GRAY, "middle", x == 150)
g.box(100, 536, 660, 48, ["용량은 자료마다 다르다. 처방은 기관의 지침과 약사 확인을 따른다"], LBLUE, BLUE)
g.save("A22_drugs.svg")
