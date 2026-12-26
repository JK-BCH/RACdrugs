from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. AAP 2018, 35주 이상: 세 가지 접근
f = Fig(860, 600, "35주 이상 아기의 조기 패혈증 위험 평가: 세 가지 접근")
X = [20, 300, 580]
W = 260
f.box(X[0], 20, W, 46, ["① 범주형 평가"], LBLUE, BLUE, size=16)
f.box(X[1], 20, W, 46, ["② 위험도 계산기"], LPURPLE, PURPLE, size=16)
f.box(X[2], 20, W, 46, ["③ 강화 관찰"], LTEAL, TEAL, size=16)
# 범주형
f.box(X[0], 100, W, 70, ["아기가 아픈가?", "예 → 배양 + 항생제"], LRED, RED)
f.box(X[0], 210, W, 70, ["산모 체온 38 °C 이상?", "예 → 배양 + 항생제"], LRED, RED)
f.box(X[0], 320, W, 70, ["IAP가 필요했는데 부족?", "예 → 36–48시간 관찰"], LAMBER, AMBER)
f.box(X[0], 430, W, 50, ["통상 신생아 관리"], LTEAL, TEAL)
for y in (170, 280, 390):
    f.arrow([(X[0] + W / 2, y), (X[0] + W / 2, y + 38)], GRAY, 2)
    f.text(X[0] + W / 2 + 12, y + 26, "아니요", 13, GRAY, "start")
# 계산기
f.box(X[1], 100, W, 150, ["사전 확률", "지역 발생률, 재태주수", "산모 최고 체온", "양막 파열 시간, GBS 상태", "분만 중 항생제"], LPURPLE, PURPLE)
f.box(X[1], 290, W, 70, ["아기의 상태로 조정", "건강 / 애매함 / 아픔"], LPURPLE, PURPLE)
f.box(X[1], 400, W, 80, ["최종 위험도에 따라", "통상 → 배양·관찰 → 치료"], LAMBER, AMBER)
f.arrow([(X[1] + W / 2, 250), (X[1] + W / 2, 288)], GRAY, 2)
f.arrow([(X[1] + W / 2, 360), (X[1] + W / 2, 398)], GRAY, 2)
# 강화 관찰
f.box(X[2], 100, W, 70, ["아기가 아픈가?", "예 → 배양 + 항생제"], LRED, RED)
f.box(X[2], 210, W, 150, ["산모 체온 38 °C 이상", "또는 부족한 IAP?", "예 → 진찰과 활력징후를", "36–48시간 되풀이,", "아프면 배양 + 항생제"], LAMBER, AMBER)
f.box(X[2], 430, W, 50, ["통상 신생아 관리"], LTEAL, TEAL)
f.arrow([(X[2] + W / 2, 170), (X[2] + W / 2, 208)], GRAY, 2)
f.text(X[2] + W / 2 + 12, 196, "아니요", 13, GRAY, "start")
f.arrow([(X[2] + W / 2, 360), (X[2] + W / 2, 428)], GRAY, 2)
f.text(X[2] + W / 2 + 12, 400, "아니요", 13, GRAY, "start")
f.box(20, 510, 820, 66, ["어느 방법이든 되풀이하는 진찰이 중심이다", "처음에 건강해도 증상이 생기면 다시 평가한다"], "#ffffff", GRAY)
f.save("A11_approach.svg")

# 2. 배양에서 중단까지
f = Fig(860, 560, "패혈증이 의심될 때 배양에서 항생제 중단까지")
f.box(250, 20, 360, 70, ["패혈증 의심", "혈액배양 최소 1 mL를 먼저 뽑는다"], LRED, RED)
f.box(250, 130, 360, 70, ["경험적 항생제 시작", "EOS: ampicillin + gentamicin"], LBLUE, BLUE)
f.box(250, 240, 360, 70, ["36–48시간에 다시 본다", "배양 결과 + 진찰 + (참고로 CRP 추세)"], LAMBER, AMBER)
f.arrow([(430, 90), (430, 128)], GRAY, 2)
f.arrow([(430, 200), (430, 238)], GRAY, 2)
f.box(20, 370, 260, 96, ["배양 음성, 아기가 좋다", "항생제를 끊는다", "검사 이상만으로 늘리지 않는다"], LTEAL, TEAL)
f.box(300, 370, 260, 96, ["배양 음성, 계속 아프다", "감염 부위와 다른 원인을 찾고", "24시간마다 필요성을 다시 본다"], LPURPLE, PURPLE)
f.box(580, 370, 260, 96, ["배양 양성", "요추천자를 하고", "좁은 범위의 약으로 바꾼다"], LRED, RED)
f.arrow([(330, 310), (150, 368)], TEAL, 2)
f.arrow([(430, 310), (430, 368)], PURPLE, 2)
f.arrow([(530, 310), (710, 368)], RED, 2)
f.text(430, 505, "중단 시점은 지침마다 다르다: AAP 36–48시간, NICE EOS 36시간·LOS 48시간,", 14, GRAY, "middle")
f.text(430, 528, "스위스 24–36시간, UCSF 2026 24시간(건강) 또는 48시간(호흡 증상)", 14, GRAY, "middle")
f.save("A11_stop.svg")
