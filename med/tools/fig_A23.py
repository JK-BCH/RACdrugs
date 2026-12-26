from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 단락 방향의 해석과 iNO 무반응의 감별
f = Fig(860, 600, "난원공과 동맥관의 단락 방향에 따른 해석, iNO에 반응하지 않을 때 찾을 원인")
f.text(430, 28, "단락 방향을 읽고 치료를 고른다", 17, GRAY, "middle", True)
f.box(230, 46, 400, 66, ["심초음파", "구조, 폐정맥 4개, 심실 기능, 단락 방향"], LAMBER, AMBER)
f.arrow([(290, 112), (145, 148)], BLUE)
f.arrow([(430, 112), (430, 148)], TEAL)
f.arrow([(570, 112), (715, 148)], RED)
f.box(20, 150, 260, 106, ["PFO 우좌·양방향", "PDA 우좌·양방향", "= 폐고혈압", "폐 모집 뒤 iNO"], LBLUE, BLUE)
f.box(300, 150, 260, 106, ["PFO 좌우", "PDA 좌우", "= 폐내 단락(폐질환)", "폐를 먼저 고친다"], LTEAL, TEAL)
f.box(580, 150, 260, 106, ["PFO 좌우", "PDA 우좌", "= 좌심실 부전", "폐혈관 확장제가 해로울 수 있다"], LRED, RED)
f.text(430, 284, "PFO가 우좌로만 흐르면 TAPVC를 배제한다", 15, PURPLE, "middle", True)
f.text(430, 330, "iNO에 반응하지 않을 때 찾는 순서", 17, GRAY, "middle", True)
xs = [15, 227, 439, 651]
b = [(["1. 기계와 폐", "iNO 전달, 관 위치", "기흉, 폐 부피", "먼저 X선"], LBLUE, BLUE),
     (["2. 심장과 순환", "좌심실·우심실 부전", "저혈압", "심초음파 다시"], LTEAL, TEAL),
     (["3. 구조 이상", "TAPVC, TGA", "대동맥궁 이상", "폐정맥 다시 확인"], LAMBER, AMBER),
     (["4. 폐의 발달 이상", "ACDMPV, 저형성", "surfactant 단백 결핍", "유전자 검사, 생검"], LPURPLE, PURPLE)]
for x, (t, l, c) in zip(xs, b):
    f.box(x, 350, 194, 106, t, l, c)
for x in xs[:3]:
    f.arrow([(x + 194, 403), (x + 211, 403)], GRAY)
f.box(130, 486, 600, 86, ["찾는 동안", "OI와 추세를 보고 ECMO 병원과 일찍 연락한다", "반응 없는 iNO는 오래 끌지 않되, 갑자기 끊지 않는다"], LRED, RED)
f.save("A23_shunt.svg")

# 2. 단계적 치료와 OI
g = Fig(860, 600, "PPHN의 단계적 치료와 산소화지수 경계")
g.text(430, 28, "단계적 치료와 OI (읽은 지침과 시험 기준을 모은 정리)", 17, GRAY, "middle", True)
g.text(100, 58, "OI의 대략", 15, GRAY, "middle", True)
rows = [
    ("모든 아기", 72, 106, ["1. 폐와 산소", "뒤쪽 갈비뼈 8–9개, 과환기 금지, 최소 자극", "전동맥관 SpO2 91–95% 또는 92–97%", "폐실질 질환이면 surfactant (OI 15부터 시험됨)"], LBLUE, BLUE),
    ("함께", 200, 66, ["2. 혈압과 심장", "정상 혈압과 관류. 정상보다 높게 밀어 올리지 않는다"], LTEAL, TEAL),
    ("20–25", 288, 86, ["3. iNO 20 ppm", "먼저 심초음파로 동맥관 의존 심장병과 좌심실 부전 배제", "반응: P/F 20 mmHg 이상 상승"], LAMBER, AMBER),
    ("반응 부족", 396, 86, ["4. 원인을 다시 찾고 2차 약", "심실 기능과 혈압이 좋으면 sildenafil", "좌심실 부전에 혈압이 유지되면 milrinone"], LPURPLE, PURPLE),
    ("≥ 40", 504, 86, ["5. ECMO", "OI 40 이상 4시간, 또는 20 초과 24시간(병원 지침)", "이 값에 닿기 전에 ECMO 병원과 의논"], LRED, RED),
]
for i, (lab, y, h, t, l, c) in enumerate(rows):
    g.text(100, y + h / 2 + 5, lab, 17, c, "middle", True)
    g.box(190, y, 640, h, t, l, c)
    if i < 4:
        g.arrow([(510, y + h), (510, rows[i + 1][1] - 2)], GRAY)
g.save("A23_steps.svg")
