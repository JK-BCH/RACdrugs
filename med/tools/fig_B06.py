#!/usr/bin/env python3
"""B06 그림: 내피 신호와 평활근 표적, MLCK-MLCP 균형."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def signal():
    f = Fig(860, 560, "내피가 내는 네 신호와 평활근의 표적 모식도")
    f.text(30, 30, "내피가 내는 신호와 평활근의 표적 (모식도)", 16, GRAY, "start", True)
    f.box(95, 48, 750, 44, ["자극: acetylcholine · bradykinin · 전단응력"], LTEAL, TEAL)
    f.text(30, 152, "내피", 15, TEAL, "start", True)
    f.text(30, 172, "세포", 15, TEAL, "start", True)
    f.box(95, 124, 180, 62, ["eNOS", "L-arginine → NO"], LTEAL, TEAL)
    f.box(285, 124, 180, 62, ["COX", "PGI2 합성효소"], LTEAL, TEAL)
    f.box(475, 124, 180, 62, ["내피의존 과분극", "H2O2 등"], LTEAL, TEAL)
    f.box(665, 124, 180, 62, ["전환효소", "ET-1"], LRED, RED)
    for x in (185, 375, 565, 755):
        f.arrow([(x, 92), (x, 124)])
    f.parts.append(f'<path d="M30 214 L845 214" stroke="#bbbbbb" stroke-width="1.4" stroke-dasharray="6 6"/>')
    f.text(30, 272, "평활근", 15, GRAY, "start", True)
    f.box(95, 240, 180, 62, ["sGC", "cGMP → PKG"], LBLUE, BLUE)
    f.box(285, 240, 180, 62, ["IP 수용체", "cAMP → PKA"], LBLUE, BLUE)
    f.box(475, 240, 180, 62, ["K 통로 열림", "막 과분극"], LBLUE, BLUE)
    f.box(665, 240, 180, 62, ["ETA 수용체", "Ca ↑ · RhoA"], LRED, RED)
    for x, c in ((185, TEAL), (375, TEAL), (565, TEAL), (755, RED)):
        f.arrow([(x, 186), (x, 240)], c)
    for x, t, c, lf, ls in ((155, "이완", BLUE, LBLUE, BLUE), (345, "이완", BLUE, LBLUE, BLUE),
                            (535, "이완", BLUE, LBLUE, BLUE), (725, "수축", RED, LRED, RED)):
        f.box(x, 340, 120, 42, [t], lf, ls)
    for x, c in ((215, BLUE), (405, BLUE), (595, BLUE), (785, RED)):
        f.arrow([(x, 302), (x, 340)], c)
    f.box(95, 416, 750, 44, ["PDE5가 cGMP를 분해해 신호를 끝낸다 · sildenafil이 PDE5를 막는다"], LAMBER, AMBER)
    f.arrow([(300, 416), (300, 322), (240, 322), (240, 304)], GRAY)
    f.text(30, 500, "굵은 전도동맥은 NO가, 작은 저항혈관은 EDH가 주로 맡는다(관상동맥 등 체순환 자료).", 14)
    f.text(30, 522, "내피의 ETB 수용체는 NO와 PGI2를 내게 해 오히려 이완시킨다.", 14)
    f.text(30, 544, "칸의 크기는 신호의 세기가 아니다.", 13)
    f.save("B06_signal.svg")


def balance():
    f = Fig(860, 560, "평활근의 힘을 정하는 MLCK와 MLCP의 균형 모식도")
    f.text(30, 30, "평활근의 힘: MLCK와 MLCP의 균형 (모식도)", 16, GRAY, "start", True)
    f.box(40, 58, 250, 54, ["Ca 상승", "전압의존 통로 · IP3 수용체"], LBLUE, BLUE)
    f.box(40, 150, 250, 54, ["MLCK가 켜진다", "MLC에 인산을 붙인다"], LBLUE, BLUE)
    f.box(570, 58, 250, 54, ["MLCP", "MYPT1 + PP1c"], LTEAL, TEAL)
    f.box(570, 150, 250, 54, ["인산을 뗀다", "이완"], LTEAL, TEAL)
    f.box(330, 240, 200, 70, ["MLC 인산화 수준", "= 수축하는 힘"], LRED, RED)
    f.arrow([(165, 112), (165, 150)], BLUE)
    f.arrow([(695, 112), (695, 150)], TEAL)
    f.arrow([(165, 204), (165, 275), (330, 275)], BLUE, 4)
    f.arrow([(695, 204), (695, 275), (530, 275)], TEAL, 4)
    f.arrow([(215, 430), (215, 345), (380, 345), (380, 312)], RED, 4)
    f.arrow([(645, 430), (645, 345), (480, 345), (480, 312)], PURPLE, 4)
    f.text(372, 332, "힘 ↑", 14, RED, "end", True)
    f.text(488, 332, "힘 ↓", 14, PURPLE, "start", True)
    f.text(430, 400, "칼슘 감작: Ca이 그대로여도 힘이 는다", 15, GRAY, "middle", True)
    f.box(40, 430, 350, 86, ["MLCP를 막는 길", "RhoA–ROCK → MYPT1 Thr-696 · Thr-853", "CPI-17 인산화"], LRED, RED)
    f.box(470, 430, 350, 86, ["MLCP를 푸는 길", "NO → cGMP → PKG", "Ca 방출 ↓ · CPI-17 인산화 ↓"], LPURPLE, PURPLE)
    f.text(430, 544, "ROCK은 내피에서 eNOS 발현과 Ser1177 인산화도 낮춘다.", 14, GRAY, "middle")
    f.save("B06_balance.svg")


if __name__ == "__main__":
    signal()
    balance()
