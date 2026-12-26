from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 진단 순서와 혈역학 분기
f = Fig(860, 600, "폐고혈압의 진단 순서: 의심, 심초음파, 폐 검사, V/Q, 우심도자와 혈역학 유형")
f.text(430, 28, "진단 순서와 혈역학 유형 (WSPH 2024를 바탕으로 정리)", 17, GRAY, "middle", True)
f.box(30, 48, 370, 62, ["1. 의심", "병력, 심전도, X선, SpO2, NT-proBNP"], LBLUE, BLUE)
f.arrow([(215, 110), (215, 134)], GRAY)
f.box(30, 136, 370, 62, ["2. 심초음파", "TRV와 다른 징후로 가능성을 정함"], LBLUE, BLUE)
f.arrow([(215, 198), (215, 222)], GRAY)
f.box(30, 224, 370, 62, ["3. 폐 검사", "폐기능, DLCO, 혈액가스, 흉부 CT"], LBLUE, BLUE)
f.arrow([(215, 286), (215, 310)], GRAY)
f.box(30, 312, 370, 62, ["4. V/Q 스캔", "음성이면 CTEPH 배제"], LBLUE, BLUE)
f.arrow([(215, 374), (215, 398)], GRAY)
f.box(30, 400, 370, 62, ["5. 우심도자", "mPAP &gt; 20 mmHg이면 PH"], LPURPLE, PURPLE)
f.arrow([(400, 79), (500, 79), (500, 134)], RED)
f.box(460, 136, 370, 62, ["우심부전 징후 + PAH·CTEPH 의심", "기다리지 않고 PH 센터로"], LRED, RED)
f.arrow([(400, 255), (458, 255)], TEAL)
f.box(460, 224, 370, 62, ["2·3단계에서 좌심·폐질환을 찾음", "2군·3군: 원인 질환 치료"], LTEAL, TEAL)
f.arrow([(400, 343), (458, 343)], TEAL)
f.box(460, 312, 370, 62, ["결손이 있으면 CTEPH 평가", "4군: 전문 센터 다학제 회의"], LTEAL, TEAL)
f.arrow([(215, 462), (215, 494)], PURPLE)
f.text(232, 484, "PAWP와 PVR로 나눈다", 14, PURPLE)
f.box(20, 496, 196, 76, ["전모세혈관성", "PAWP ≤ 15, PVR &gt; 2", "1·3·4군"], LRED, RED)
f.box(228, 496, 196, 76, ["순수 후모세혈관성", "PAWP &gt; 15, PVR ≤ 2", "2군"], LBLUE, BLUE)
f.box(436, 496, 196, 76, ["혼합형", "PAWP &gt; 15, PVR &gt; 2", "2군"], LPURPLE, PURPLE)
f.box(644, 496, 196, 76, ["미분류", "PAWP ≤ 15, PVR ≤ 2", "고혈류 등을 찾음"], "#f4f6f8", GRAY)
f.save("B21_dx.svg")

# 2. 네 경로와 위험도별 치료
f = Fig(860, 660, "1군의 네 경로 약과 위험도별 치료 순서")
f.text(430, 28, "네 경로의 표적", 17, GRAY, "middle", True)
cols = [(20, "Endothelin", "수용체 차단: ERA", "수축·증식 신호 ↓", LRED, RED),
        (230, "NO–cGMP", "PDE5 억제제 또는 riociguat", "cGMP ↑ (둘은 병용 금기)", LBLUE, BLUE),
        (440, "PGI2–cAMP", "PPA: 주사·흡입·경구", "cAMP ↑", LTEAL, TEAL),
        (650, "Activin–Smad2/3", "sotatercept", "증식 신호 ↓", LPURPLE, PURPLE)]
for x, a, b, c, lf, s in cols:
    f.box(x, 44, 190, 78, [a, b, c], lf, s, 14)
f.text(430, 158, "치료 순서 (WSPH 2024를 바탕으로 정리)", 17, GRAY, "middle", True)
f.box(270, 174, 320, 60, ["1군 확진: 진단 때 위험 평가", "특발성·유전성·약물 유발은 반응성 검사"], "#f4f6f8", GRAY)
f.arrow([(270, 204), (135, 204), (135, 262)], TEAL)
f.arrow([(430, 234), (430, 262)], BLUE)
f.arrow([(590, 204), (725, 204), (725, 262)], RED)
f.box(20, 264, 230, 74, ["혈관반응성 양성", "고용량 CCB", "부족하면 PAH 약을 씀"], LTEAL, TEAL)
f.box(290, 264, 280, 74, ["고위험이 아님", "ERA + PDE5 억제제", "동반 질환이 있으면 단독부터"], LBLUE, BLUE)
f.box(610, 264, 230, 74, ["고위험", "주사 PPA + ERA", "+ PDE5 억제제, 이식 평가"], LRED, RED)
f.arrow([(430, 338), (430, 374)], GRAY)
f.arrow([(725, 338), (725, 402), (592, 402)], GRAY)
f.box(270, 376, 320, 56, ["3–4개월 뒤 4단계로 재평가", "WHO-FC, 6MWD, NT-proBNP"], LAMBER, AMBER)
f.parts.append(f'<path d="M430 432 L430 458 M115 458 L745 458" fill="none" stroke="{GRAY}" stroke-width="3"/>')
for x in (115, 325, 535, 745):
    f.arrow([(x, 458), (x, 484)], GRAY)
f.box(20, 486, 190, 96, ["낮음", "유지"], LTEAL, TEAL)
f.box(230, 486, 190, 96, ["중간-낮음", "sotatercept 추가", "경구·흡입 PPA 추가", "riociguat로 교체"], LBLUE, BLUE)
f.box(440, 486, 190, 96, ["중간-높음", "주사 PPA 또는", "sotatercept 추가"], LPURPLE, PURPLE)
f.box(650, 486, 190, 96, ["높음", "주사 PPA", "이식 평가"], LRED, RED)
f.text(430, 616, "대상: mPAP ≥ 25 mmHg, PVR &gt; 3 WU인 분명한 PAH. 2군·3군에는 적용하지 않는다.", 14, GRAY, "middle")
f.text(430, 640, "주사 PPA는 정맥·피하 epoprostenol 또는 treprostinil이다.", 14, GRAY, "middle")
f.save("B21_tx.svg")
