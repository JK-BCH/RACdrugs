"""B04 그림: AM의 발생 시간표와 신호, 빈자리 채우기."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, LRED, LBLUE, LPURPLE, LTEAL, LAMBER, AMBER


def origin():
    f = Fig(860, 560, "마우스 AM의 발생 시간표와 신호 (모식도)")
    f.text(40, 40, "마우스 AM은 태아 때 들어와 생후 1주에 완성된다 (모식도, 시간 간격은 실제 비율이 아니다)", 15, GRAY, bold=True)
    f.arrow([(40, 235), (825, 235)], GRAY, 3)
    xs = [(50, "E12.5 무렵", ["원시 대식세포", "먼저 들어옴"], LBLUE, BLUE),
          (250, "E16.5 무렵", ["태아 단핵구", "Ly6C 높음"], LBLUE, BLUE),
          (450, "E18.5 낭포기", ["preAM", "분화 시작"], LPURPLE, PURPLE),
          (650, "PND1–3", ["성숙 AM", "SiglecF·CD11c", "높음"], LTEAL, TEAL)]
    for x, t, lines, fill, st in xs:
        f.box(x, 95, 155, 90, lines, fill, st)
        f.text(x + 77, 218, t, 15, GRAY, "middle", True)
    f.arrow([(627, 80), (627, 200)], RED, 2)
    f.text(627, 72, "출생", 15, RED, "middle", True)
    f.text(727, 262, "약 1주에 걸쳐 완성", 14, GRAY, "middle")

    f.text(40, 310, "폐포가 주는 신호", 16, GRAY, bold=True)
    f.box(40, 330, 190, 66, ["GM-CSF", "폐 상피가 만든다"], LAMBER, AMBER)
    f.box(40, 430, 190, 66, ["TGF-β", "AM이 스스로 만든다"], LAMBER, AMBER)
    f.box(320, 380, 130, 66, ["PPARγ", "전사인자"], LPURPLE, PURPLE)
    f.box(520, 380, 110, 66, ["EGR2", "전사인자"], LPURPLE, PURPLE)
    f.box(690, 370, 140, 86, ["AM의 정체성", "유지와 회복"], LTEAL, TEAL)
    f.arrow([(230, 363), (316, 400)], GRAY, 3)
    f.arrow([(230, 463), (316, 426)], GRAY, 3)
    f.arrow([(450, 413), (516, 413)], GRAY, 3)
    f.arrow([(630, 413), (686, 413)], GRAY, 3)
    f.arrow([(385, 446), (385, 508), (760, 508), (760, 460)], GRAY, 2)
    f.text(575, 530, "지질 처리 유전자 (EGR2 없이도 유지된다)", 14, GRAY, "middle")
    f.save("B04_origin.svg")


def niche():
    f = Fig(860, 560, "AM의 빈자리를 누가 채우나 (모식도)")
    f.text(40, 40, "AM의 빈자리를 누가 채우나 (마우스 연구를 정리한 모식도)", 16, GRAY, bold=True)
    f.box(340, 65, 180, 56, ["폐포의 AM이 줄었다"], "#f4f6f8", GRAY)
    f.arrow([(340, 93), (200, 93), (200, 146)], TEAL, 3)
    f.arrow([(520, 93), (660, 93), (660, 146)], RED, 3)
    f.text(210, 83, "조금 줄었을 때", 14, TEAL)
    f.text(560, 83, "크게 다쳤을 때", 14, RED)
    f.box(70, 150, 260, 66, ["남은 상주 AM이 증식", "GM-CSF·M-CSF 필요"], LTEAL, TEAL)
    f.box(530, 150, 260, 66, ["혈액 단핵구가 들어온다", "CCR2 양성, CCL2를 따라"], LRED, RED)
    f.arrow([(200, 216), (200, 416)], TEAL, 3)
    f.arrow([(660, 216), (660, 256)], RED, 3)
    f.box(530, 260, 260, 86, ["갓 생긴 Mo-AM", "염증·섬유화 유전자 높음", "(bleomycin 모델)"], LRED, RED)
    f.arrow([(660, 346), (660, 416)], PURPLE, 3)
    f.text(645, 387, "폐포에 오래 머문다 (1년)", 14, PURPLE, "end")
    f.box(70, 420, 260, 66, ["TR-AM", "무처치 14개월에 95% 이상"], LTEAL, TEAL)
    f.box(530, 420, 260, 66, ["TR-AM과 비슷해진 Mo-AM", "AM의 약 50%"], LPURPLE, PURPLE)
    f.text(430, 459, "차이가 작다", 14, GRAY, "middle", True)
    f.text(430, 530, "출신과 머문 시간을 함께 보아야 세포의 상태를 말할 수 있다", 15, GRAY, "middle")
    f.save("B04_niche.svg")


origin()
niche()
