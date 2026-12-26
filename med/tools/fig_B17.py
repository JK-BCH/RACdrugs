"""B17 그림: 부정맥의 세 기전(모식도), 맥이 있는 빈맥의 흐름도."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def path(f, d, color, w=2.5, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    f.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>')


def mech():
    f = Fig(860, 610, "자동능, 이른 후탈분극, 늦은 후탈분극, 재입을 비교한 모식도")
    f.text(30, 32, "부정맥의 세 길 (모식도, 측정값 아님)", 16, "#222", "start", True)
    # 자동능
    f.text(40, 68, "1. 자동능: 스스로 천천히 올라 문턱에 닿는다", 15, TEAL, "start", True)
    path(f, "M50 185 L130 160 C136 158 138 105 146 105 C158 105 160 185 172 185 L252 160 C258 158 260 105 268 105 C280 105 282 185 294 185 L374 160", TEAL)
    path(f, "M50 160 L385 160", GRAY, 1.2, "5 4")
    f.text(388, 152, "문턱", 13, GRAY, "end")
    f.text(210, 212, "4단계의 기울기가 속도를 정한다", 14, GRAY, "middle")
    # EAD
    f.text(460, 68, "2a. 이른 후탈분극: 재분극이 끝나기 전", 15, RED, "start", True)
    path(f, "M470 185 L500 185 L503 92 C530 100 560 102 580 120 C590 128 594 134 602 122 C612 104 622 108 632 135 C642 165 655 185 680 185 L800 185", RED)
    path(f, "M503 92 C530 100 550 102 566 130 C578 160 585 185 605 185", GRAY, 1.8, "5 4")
    f.text(620, 98, "EAD", 14, RED, "start", True)
    f.text(640, 212, "점선 = 정상 길이. 느린 맥, QT 연장", 14, GRAY, "middle")
    # DAD
    f.text(40, 262, "2b. 늦은 후탈분극: 재분극이 끝난 뒤", 15, PURPLE, "start", True)
    path(f, "M50 385 L80 385 L83 292 C105 300 125 302 140 330 C150 360 158 385 175 385 L215 385 C230 385 235 360 248 360 C262 360 266 385 282 385 L375 385", PURPLE)
    f.text(248, 350, "늦은 후탈분극", 14, PURPLE, "middle", True)
    f.text(210, 412, "칼슘 과부하, RyR2 누출", 14, GRAY, "middle")
    # 재입
    f.text(460, 262, "3. 재입: 돌아온 흥분이 회복된 곳을 만난다", 15, BLUE, "start", True)
    f.box(585, 325, 110, 46, ["흉터"], LAMBER, AMBER, 14)
    f.arrow([(520, 290), (520, 402)], GRAY, 3)
    f.text(510, 348, "한쪽", 13, GRAY, "end")
    f.text(510, 365, "차단", 13, GRAY, "end")
    path(f, "M506 296 L534 308 M534 296 L506 308", RED, 3)
    f.arrow([(530, 290), (750, 290), (750, 402)], BLUE, 3)
    f.arrow([(750, 406), (560, 406), (560, 312)], BLUE, 3)
    f.text(762, 345, "느린", 13, BLUE, "start")
    f.text(762, 362, "전도", 13, BLUE, "start")
    # 식
    f.box(40, 450, 780, 60, ["파장 = 전도 속도 × 유효 불응기", "전도가 느리거나 불응기가 짧으면 파장이 줄어 좁은 곳에서도 돈다"], LBLUE, BLUE)
    f.box(40, 530, 380, 56, ["방아쇠", "후탈분극이나 이소성 박동이 낸 이른 박동"], LRED, RED)
    f.box(440, 530, 380, 56, ["바탕", "흉터, 섬유화, 늘어난 심방, 부회로"], LAMBER, AMBER)
    f.save("B17_mech.svg")


def flow():
    f = Fig(860, 620, "맥이 있는 빈맥을 안정성, QRS 폭, 규칙성으로 나누는 흐름도")
    f.text(30, 30, "맥이 있는 빈맥 (성인 기준 학습용 흐름, 처방용 아님)", 16, "#222", "start", True)
    f.box(280, 50, 300, 54, ["쇼크 · 의식 저하 · 심부전?", "빈맥이 그 원인인가"], LPURPLE, PURPLE)
    f.box(640, 50, 190, 54, ["동기화 심율동전환", "준비되는 대로"], LRED, RED)
    f.arrow([(580, 77), (640, 77)], RED)
    f.text(610, 68, "예", 14, RED, "middle")
    f.arrow([(430, 104), (430, 150)], PURPLE)
    f.text(442, 132, "아니오", 14, PURPLE, "start")
    f.box(300, 150, 260, 54, ["12유도 심전도", "QRS가 좁은가 (120 ms 미만)"], LPURPLE, PURPLE)
    f.arrow([(300, 177), (215, 177), (215, 230)], BLUE)
    f.text(255, 168, "좁다", 14, BLUE, "middle")
    f.arrow([(560, 177), (645, 177), (645, 230)], RED)
    f.text(605, 168, "넓다", 14, RED, "middle")
    f.box(115, 230, 200, 44, ["규칙적인가?"], LBLUE, BLUE)
    f.box(545, 230, 200, 44, ["규칙적인가?"], LRED, RED)
    for x0, xs, c in ((215, (120, 325), BLUE), (645, (540, 745), RED)):
        for x, t in zip(xs, ("예", "아니오")):
            f.arrow([(x0, 274), (x0, 295), (x, 295), (x, 325)], c)
            f.text(x + 10, 316, t, 14, c, "start")
    f.box(25, 325, 190, 96, ["좁고 규칙적", "동빈맥 먼저 제외", "AVNRT · AVRT", "심방조동"], LBLUE, BLUE)
    f.box(230, 325, 190, 96, ["좁고 불규칙", "심방세동", "다소성 심방빈맥"], LBLUE, BLUE)
    f.box(445, 325, 190, 96, ["넓고 규칙적", "심실빈맥으로 본다", "각차단 겹친 SVT"], LRED, RED)
    f.box(650, 325, 190, 96, ["넓고 불규칙", "다형 심실빈맥", "부회로 타는 AF"], LRED, RED)
    for x, c in ((120, BLUE), (325, BLUE), (540, RED), (745, RED)):
        f.arrow([(x, 421), (x, 455)], c)
    f.box(25, 455, 190, 76, ["Valsalva", "영아는 얼굴 얼음물", "다음은 adenosine"], LTEAL, TEAL)
    f.box(230, 455, 190, 76, ["심박수 조절", "혈전 위험 점수", "항응고 결정"], LTEAL, TEAL)
    f.box(445, 455, 190, 76, ["verapamil 금지", "전문가와 상의", "언제든 전환 준비"], LTEAL, TEAL)
    f.box(650, 455, 190, 76, ["QT · 칼륨 · 약 확인", "WPW면 결절", "차단제를 피한다"], LTEAL, TEAL)
    f.text(430, 568, "맥이 없으면 이 그림을 쓰지 않는다. 심폐소생술과 제세동이 먼저다.", 15, RED, "middle", True)
    f.text(430, 594, "신생아의 QRS는 성인보다 짧다. 120 ms 경계를 그대로 쓰지 않는다.", 14, GRAY, "middle")
    f.save("B17_flow.svg")


if __name__ == "__main__":
    mech()
    flow()
