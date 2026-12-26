from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 출생 직후의 판단 순서
f = Fig(860, 640, "출생 직후의 판단 순서: 초기 처치, 60초 안의 양압환기, 환기 교정, 가슴압박")
f.text(430, 28, "출생 직후의 판단 순서 (AHA/AAP 2025를 바탕으로 정리)", 17, GRAY, "middle", True)
f.box(230, 48, 400, 66, ["출생: 만삭? 근긴장? 호흡·울음?", "하나라도 아니면 초기 처치로"], LBLUE, BLUE)
f.arrow([(430, 114), (430, 140)], GRAY)
f.box(230, 142, 400, 66, ["초기 처치", "보온, 닦기, 자극, 기도 자세, 필요하면 흡인"], LBLUE, BLUE)
f.arrow([(430, 208), (430, 234)], GRAY)
f.box(230, 236, 400, 66, ["무호흡·헐떡임 또는 심박수 &lt; 100", "60초 안에 PPV 시작"], LAMBER, AMBER)
f.arrow([(630, 269), (672, 269)], TEAL)
f.box(674, 226, 170, 86, ["해당 없음", "힘든 호흡이면", "SpO2 측정, CPAP"], LTEAL, TEAL)
f.arrow([(430, 302), (430, 328)], GRAY)
f.box(230, 330, 400, 66, ["심박수가 오르는가? 가슴이 움직이는가?", "오르지 않으면 환기를 고친다"], LAMBER, AMBER)
f.arrow([(230, 363), (188, 363)], PURPLE)
f.box(16, 310, 170, 106, ["환기 교정", "마스크, 자세, 흡인", "PIP 올리기", "대체 기도"], LPURPLE, PURPLE)
f.arrow([(100, 416), (100, 457), (228, 457)], PURPLE)
f.arrow([(630, 363), (672, 363)], TEAL)
f.box(674, 330, 170, 66, ["심박수 ≥ 100", "SpO2에 맞춰 줄임"], LTEAL, TEAL)
f.arrow([(430, 396), (430, 422)], GRAY)
f.box(230, 424, 400, 66, ["폐가 부푼 환기 30초 뒤 심박수", "60–99: PPV를 계속하며 다시 교정"], LAMBER, AMBER)
f.arrow([(430, 490), (430, 528)], RED)
f.text(442, 514, "&lt; 60", 15, RED, "start", True)
f.box(230, 530, 400, 86, ["가슴압박 3 : 1", "기관내관, 100% 산소, ECG", "제대정맥관 준비"], LRED, RED)
f.save("A19_algorithm.svg")

# 2. 압박 이후의 판단과 약 용량
g = Fig(860, 560, "압박 이후의 판단과 epinephrine의 경로별 용량")
g.text(430, 28, "압박 이후: epinephrine의 경로와 부피 (농도 0.1 mg/mL)", 17, GRAY, "middle", True)
g.box(230, 46, 400, 66, ["환기 + 압박에도 심박수 &lt; 60", "혈관을 잡는다: 제대정맥관, 안 되면 골내"], LRED, RED)
g.arrow([(330, 112), (210, 148)], BLUE)
g.arrow([(530, 112), (650, 148)], PURPLE)
g.box(30, 150, 380, 128, ["정맥·골내 (먼저)", "0.01–0.03 mg/kg = 0.1–0.3 mL/kg", "NRP 첫 용량 0.02 mg/kg = 0.2 mL/kg", "이어서 식염수 3 mL", "3–5분마다 반복 (ERC 4분)"], LBLUE, BLUE)
g.box(450, 150, 380, 128, ["기관내 (혈관을 잡는 동안)", "0.05–0.1 mg/kg = 0.5–1 mL/kg", "NRP 첫 용량 0.1 mg/kg = 1 mL/kg", "반응이 없고 혈관이 생기면", "간격을 기다리지 않고 정맥 투여"], LPURPLE, PURPLE)
g.arrow([(450, 214), (412, 214)], BLUE)
g.text(430, 312, "NRP 첫 용량의 계산값", 16, GRAY, "middle", True)
xs = [130, 300, 480, 690]
for x, t in zip(xs, ["체중", "정맥 mg", "정맥 mL", "기관내 mg = mL"]):
    g.text(x, 340, t, 15, GRAY, "middle", True)
for i, (w, a, b, c) in enumerate([("1 kg", "0.02", "0.2", "0.1 mg = 1 mL"), ("2 kg", "0.04", "0.4", "0.2 mg = 2 mL"), ("3 kg", "0.06", "0.6", "0.3 mg = 3 mL")]):
    for x, t in zip(xs, [w, a, b, c]):
        g.text(x, 366 + 24 * i, t, 15, GRAY, "middle")
g.arrow([(430, 428), (430, 452)], GRAY)
g.box(130, 454, 600, 88, ["그래도 심박수 &lt; 60", "환기를 다시 확인. 저혈량 단서가 있으면 10–20 mL/kg. 기흉도 생각", "심박수가 없으면 출생 뒤 20분쯤 중단을 의논"], LAMBER, AMBER)
g.save("A19_dose.svg")
