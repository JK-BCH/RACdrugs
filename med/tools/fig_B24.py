from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 폐용적과 PVR의 U자 관계 (모식도)
f = Fig(860, 560, "폐용적과 폐혈관저항의 U자 관계 모식도: FRC 부근에서 가장 낮고 허탈과 과팽창에서 높다")
f.text(430, 28, "폐용적과 PVR (모식도, 실제 측정값이 아님)", 17, GRAY, "middle", True)
f.arrow([(110, 390), (110, 60)], GRAY)
f.arrow([(110, 390), (800, 390)], GRAY)
f.text(66, 70, "PVR", 16, GRAY, "middle", True)
f.text(760, 414, "폐용적", 16, GRAY, "middle", True)
f.parts.append(f'<path d="M150,110 C230,290 320,330 420,330 C540,330 650,270 750,90" fill="none" stroke="{PURPLE}" stroke-width="4"/>')
f.parts.append(f'<path d="M420,336 L420,390" fill="none" stroke="{GRAY}" stroke-width="2" stroke-dasharray="5 5"/>')
f.text(420, 414, "FRC 부근", 16, TEAL, "middle", True)
f.text(190, 414, "허탈", 16, BLUE, "middle", True)
f.text(640, 414, "과팽창", 16, RED, "middle", True)
f.box(215, 80, 200, 86, ["너무 작은 폐", "폐포 바깥 혈관이 좁음", "저산소 혈관수축"], LBLUE, BLUE)
f.box(450, 80, 200, 86, ["너무 큰 폐", "폐포벽 모세혈관이", "늘어나고 눌림"], LRED, RED)
f.box(320, 220, 200, 66, ["PVR이 가장 낮음", "우심실 부담이 작음"], LTEAL, TEAL)
f.box(40, 444, 380, 92, ["PEEP을 올려 허탈된 폐가 열리면", "PVR이 내려갈 수 있다", "(왼쪽에서 가운데로)"], LTEAL, TEAL)
f.box(440, 444, 380, 92, ["열릴 폐가 없는데 PEEP을 올리면", "과팽창으로 PVR이 오른다", "(가운데에서 오른쪽으로)"], LAMBER, AMBER)
f.save("B24_ucurve.svg")

# 2. 우심실 보호 환기와 폐고혈압 삽관
g = Fig(860, 640, "우심실을 보호하는 환기와 폐고혈압 환자의 삽관 순서")
g.text(215, 28, "ARDS에서 우심실이 커졌을 때", 17, GRAY, "middle", True)
g.text(645, 28, "심한 PH 환자를 삽관해야 할 때", 17, GRAY, "middle", True)
L = [(["심초음파: 면적비 &gt; 0.6 + 중격 이상", "급성 폐성심으로 본다"], LRED, RED),
     (["고원압과 구동압을 다시 잰다", "구동압 ≥ 18은 위험인자"], LAMBER, AMBER),
     (["PEEP: 폐가 열리는지 확인", "안 열리면 되돌린다"], LAMBER, AMBER),
     (["PaCO2 ≥ 48이면 원인을 고친다", "Vt가 너무 줄지 않았는지 본다"], LAMBER, AMBER),
     (["P/F &lt; 150이면 엎드린다", "16시간 이상"], LTEAL, TEAL),
     (["그래도 안 되면", "정맥-정맥 ECMO를 의논"], LPURPLE, PURPLE)]
R = [(["정말 필요한가?", "산소, 고유량 산소, 깨어 있는 ECMO"], LBLUE, BLUE),
     (["심초음파로 우심실을 본다", "늘어난 우심실에 수액을 붓지 않는다"], LAMBER, AMBER),
     (["norepinephrine", "저혈압이면 먼저 시작, 아니면 연결"], LRED, RED),
     (["유도: etomidate, propofol은 피함", "무호흡 동안에도 산소를 준다"], LAMBER, AMBER),
     (["평균기도압은 낮게", "무기폐·저산소·고탄산은 피함"], LTEAL, TEAL),
     (["나빠지면 흡입 NO와", "ECMO를 의논"], LPURPLE, PURPLE)]
for x, col in ((20, L), (450, R)):
    for i, (t, fill, st) in enumerate(col):
        y = 46 + 96 * i
        g.box(x, y, 390, 66, t, fill, st)
        if i < 5:
            g.arrow([(x + 195, y + 66), (x + 195, y + 94)], GRAY)
g.save("B24_rv.svg")
