from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 한 아기의 시간표
f = Fig(860, 560, "재태 23주 5일에 태어난 가상의 아기의 분만 전부터 2세까지의 시간표와 할 일")
f.text(430, 28, "재태 23주 5일에 태어난 가상의 아기: 때와 할 일", 17, GRAY, "middle", True)
W, H = 260, 200
P = [
 (20, 50, ["분만 전", "상담: 분모를 밝힌 숫자", "산전 스테로이드", "상급 병원으로 이송", "2.0 mm 기관내관 준비"], LPURPLE, PURPLE),
 (300, 50, ["첫 1시간", "탯줄 60초 이상 지연", "36.5–37.5 °C", "CPAP, 필요하면 surfactant", "카테터, 포도당, 배양"], LRED, RED),
 (580, 50, ["첫 72시간", "습도, 나트륨, 혈당", "PaCO2와 혈압의 급변 피하기", "머리 정중앙, 30도 올리기", "두부 초음파 예약"], LRED, RED),
 (580, 310, ["1–4주 (PMA 24–27주)", "PDA, 늦은 감염, NEC", "무호흡, 빈혈, 수유 늘리기", "발관 시도", "뼈 검사 시작"], LAMBER, AMBER),
 (300, 310, ["4주–PMA 36주", "생후 8주: 첫 ROP 검사", "4–6주: 두 번째 초음파", "생후 2개월: 예방접종", "PMA 36주: BPD 등급"], LBLUE, BLUE),
 (20, 310, ["퇴원과 그 뒤", "caffeine 중단 뒤 5–7일", "RSV 항체, 안전한 잠", "안과, 청력, 발달 추적", "교정 2세: 발달 평가"], LTEAL, TEAL),
]
for x, y, l, c, s in P:
    f.box(x, y, W, H, l, c, s)
f.arrow([(280, 150), (298, 150)], GRAY)
f.arrow([(560, 150), (578, 150)], GRAY)
f.arrow([(710, 250), (710, 308)], GRAY)
f.arrow([(580, 410), (562, 410)], GRAY)
f.arrow([(300, 410), (282, 410)], GRAY)
f.text(430, 540, "PMA: 월경후주수. 생후 12주 무렵이 PMA 36주다.", 15, GRAY, "middle")
f.save("A26_timeline.svg")

# 2. 22주 생존율과 분모
g = Fig(860, 560, "22주 출생아의 생존율: 산 출생 전체와 적극 치료를 받은 아기의 비교")
g.text(430, 28, "22주 생존율은 분모에 따라 달라진다", 17, GRAY, "middle", True)
B, S = 450, 5.0
for v in (0, 20, 40, 60):
    y = B - v * S
    g.text(78, y + 5, f"{v}%", 15, GRAY, "end")
D = [(215, "미국 NICHD", "2013–2018", 10.9, 30.0, "10.9%", "30.0%"),
     (455, "미국 VON", "2020–2022", 24.9, 35.4, "24.9%", "35.4%"),
     (695, "일본 전국 설문", "2018–2020", 53.7, 62.9, "약 54%*", "63%")]
for x, n, yr, a, b, ta, tb in D:
    g.box(x - 80, B - a * S, 72, a * S, [""], LBLUE, BLUE)
    g.box(x + 8, B - b * S, 72, b * S, [""], LAMBER, AMBER)
    g.text(x - 44, B - a * S - 8, ta, 15, BLUE, "middle", True)
    g.text(x + 44, B - b * S - 8, tb, 15, GRAY, "middle", True)
    g.text(x, B + 24, n, 15, GRAY, "middle", True)
    g.text(x, B + 44, yr, 15, GRAY, "middle")
g.box(110, 60, 24, 18, [""], LBLUE, BLUE)
g.text(142, 75, "분모: 산 출생 전체", 15, GRAY, "start")
g.box(110, 90, 24, 18, [""], LAMBER, AMBER)
g.text(142, 105, "분모: 적극 치료(생명유지 치료)를 받은 아기", 15, GRAY, "start")
g.text(430, 526, "* 183/341을 이 장에서 계산. 시기와 병원이 달라 나라의 순위로 읽지 않는다.", 15, GRAY, "middle")
g.save("A26_denominator.svg")
