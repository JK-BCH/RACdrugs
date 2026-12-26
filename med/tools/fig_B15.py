from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def patterns():
    f = Fig(860, 560, "정상, 동심성 비대, 편심성 비대의 좌심실 단면 모식도와 1975년 심도자 연구의 측정값")
    f.text(430, 34, "부하의 종류가 심실의 모양을 정한다", 18, bold=True, anchor="middle")
    items = [
        (150, "정상", "", 78, 50, LBLUE, BLUE,
         ["대조군(6명)", "최고 수축기압 117", "수축기 벽응력 151", "이완기말 벽응력 17"]),
        (430, "동심성 비대", "압력 부하", 88, 36, LRED, RED,
         ["압력 부하군(6명)", "최고 수축기압 220 ↑", "수축기 벽응력 161 (=)", "이완기말 벽응력 23 (=)"]),
        (710, "편심성 비대", "용적 부하", 108, 74, LPURPLE, PURPLE,
         ["용적 부하군(18명)", "벽두께/반지름 비 정상", "수축기 벽응력 (=)", "이완기말 벽응력 41 ↑"]),
    ]
    for cx, name, load, ro, ri, lc, c, lines in items:
        f.text(cx, 72, name, 17, c, "middle", True)
        if load:
            f.text(cx, 94, load, 15, c, "middle")
        f.parts.append(f'<circle cx="{cx}" cy="220" r="{ro}" fill="{lc}" stroke="{c}" stroke-width="2.5"/>')
        f.parts.append(f'<circle cx="{cx}" cy="220" r="{ri}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
        f.text(cx, 225, "내강", 14, GRAY, "middle")
        f.box(cx - 125, 350, 250, 104, lines, lc, c)
    f.arrow([(240, 220), (328, 220)], RED, 3)
    f.text(284, 208, "벽이 두껍다", 13, RED, "middle")
    f.arrow([(530, 220), (590, 220)], PURPLE, 3)
    f.text(558, 208, "내강이", 13, PURPLE, "middle")
    f.text(558, 244, "넓다", 13, PURPLE, "middle")
    f.text(430, 484, "압력은 mmHg, 벽응력은 ×10³ dyn/cm². (=)는 대조군과 유의한 차이가 없었다는 뜻이다.", 14, anchor="middle")
    f.text(430, 508, "원은 모식도다. 크기는 실제 비율이 아니다.", 14, anchor="middle")
    f.text(430, 536, "자료: Grossman 등 1975, 10.1172/JCI108079", 13, GRAY, "middle")
    f.save("B15_patterns.svg")


def loop():
    f = Fig(860, 560, "부하나 손상에서 벽응력, 신경호르몬, 비대, 섬유화, 염증을 거쳐 확장과 경직으로 가는 고리와 약이 겨냥하는 곳")
    f.text(430, 32, "리모델링의 고리와 약이 겨냥하는 곳 (모식도)", 18, bold=True, anchor="middle")
    f.box(290, 52, 280, 62, ["부하 또는 손상", "고혈압, 판막병, 심근경색"], LRED, RED)
    f.arrow([(430, 114), (430, 144)], RED, 3)
    f.box(290, 148, 280, 62, ["벽응력 증가, 심박출 감소", "신경호르몬이 켜진다"], LRED, RED)
    xs = [(40, "심근세포", "병적 비대, 세포 죽음"), (310, "섬유모세포", "ECM 축적, 섬유화"), (580, "대식세포", "단핵구가 들어온다")]
    for x, a, b in xs:
        f.box(x, 262, 240, 62, [a, b], LPURPLE, PURPLE)
    f.arrow([(340, 210), (190, 258)], PURPLE, 2.5)
    f.arrow([(430, 210), (430, 258)], PURPLE, 2.5)
    f.arrow([(520, 210), (670, 258)], PURPLE, 2.5)
    f.arrow([(160, 324), (320, 372)], PURPLE, 2.5)
    f.arrow([(430, 324), (430, 372)], PURPLE, 2.5)
    f.arrow([(700, 324), (540, 372)], PURPLE, 2.5)
    f.box(260, 376, 340, 62, ["심실 확장 또는 경직", "수축기·이완기 기능 저하 → 심부전"], LAMBER, AMBER)
    f.arrow([(600, 407), (836, 407), (836, 190), (574, 190)], RED, 3)
    f.text(716, 430, "다시 벽응력을 올린다", 14, RED, "middle")
    f.box(20, 128, 236, 104, ["신경호르몬을 겨냥한 약", "ACE 억제제, ARB, ARNI", "β차단제", "MRA"], LTEAL, TEAL)
    f.arrow([(256, 180), (286, 180)], TEAL, 3)
    f.text(430, 478, "SGLT2 억제제: 임상 이득은 확인됐지만 어디에 작용하는지는 논쟁이 남아 있다.", 14, TEAL, "middle")
    f.text(430, 504, "대식세포: 상주 세포는 적응을 돕는다는 마우스 자료가 있다. 모두 해롭지는 않다.", 14, PURPLE, "middle")
    f.text(430, 534, "약의 임상 결과는 10절에 있다. HFrEF와 HFpEF에서 근거의 세기가 다르다.", 13, GRAY, "middle")
    f.save("B15_loop.svg")


if __name__ == "__main__":
    patterns()
    loop()
