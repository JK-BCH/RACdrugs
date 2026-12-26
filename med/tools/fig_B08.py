"""B08 그림: HIF 조절, ROS 단계."""
from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER


def hif():
    f = Fig(860, 560, "산소가 충분할 때와 부족할 때 HIF-α의 운명")
    f.text(215, 66, "산소가 충분하다", 17, BLUE, "middle", True)
    f.text(645, 66, "산소가 부족하다", 17, RED, "middle", True)
    f.box(75, 84, 280, 48, ["HIF-α는 늘 만들어진다"], LPURPLE, PURPLE)
    f.box(505, 84, 280, 48, ["HIF-α는 늘 만들어진다"], LPURPLE, PURPLE)
    f.arrow([(215, 132), (215, 166)], BLUE, 3)
    f.box(75, 168, 280, 62, ["PHD가 프롤린을 수산화", "산소·Fe2+·α-KG가 필요"], LBLUE, BLUE)
    f.arrow([(215, 230), (215, 264)], BLUE, 3)
    f.box(75, 266, 280, 62, ["VHL이 알아보고", "ubiquitin을 붙인다"], LBLUE, BLUE)
    f.arrow([(215, 328), (215, 362)], BLUE, 3)
    f.box(75, 364, 280, 62, ["proteasome에서 분해", "표적 유전자 꺼짐"], LBLUE, BLUE)
    f.arrow([(645, 132), (645, 166)], RED, 3)
    f.box(505, 168, 280, 62, ["PHD가 느려진다", "수산화가 줄어든다"], LRED, RED)
    f.arrow([(645, 230), (645, 264)], RED, 3)
    f.box(505, 266, 280, 62, ["HIF-α가 쌓여", "HIF-β와 짝을 이룬다"], LRED, RED)
    f.arrow([(645, 328), (645, 362)], RED, 3)
    f.box(505, 364, 280, 62, ["HRE에 붙어 유전자를 켠다", "해당과정·EPO·VEGF"], LRED, RED)
    f.box(60, 456, 740, 76, ["산소가 있어도 HIF가 오르는 경우",
                              "철 킬레이터 · 코발트 · DMOG · PHD 억제제 · VHL 돌연변이"], LAMBER, AMBER)
    f.save("B08_hif.svg")


def ros():
    f = Fig(860, 560, "활성산소종이 생기고 없어지는 단계")
    f.box(20, 200, 120, 60, ["O2"], LBLUE, BLUE)
    f.box(230, 200, 150, 60, ["O2•−", "superoxide"], LRED, RED)
    f.box(470, 200, 130, 60, ["H2O2"], LAMBER, AMBER)
    f.box(720, 200, 120, 60, ["H2O"], LTEAL, TEAL)
    f.arrow([(140, 230), (228, 230)], RED, 3)
    f.text(184, 218, "전자 1개", 14, RED, "middle")
    f.arrow([(380, 230), (468, 230)], TEAL, 3)
    f.text(424, 218, "SOD", 15, TEAL, "middle", True)
    f.arrow([(600, 230), (718, 230)], TEAL, 3)
    f.text(659, 176, "catalase", 14, TEAL, "middle", True)
    f.text(659, 196, "GPX", 14, TEAL, "middle", True)
    f.text(659, 216, "peroxiredoxin", 14, TEAL, "middle", True)
    f.box(20, 80, 300, 62, ["만드는 곳", "미토콘드리아 · NOX"], "#ffffff", GRAY)
    f.arrow([(184, 142), (184, 200)], GRAY, 2)
    f.arrow([(305, 260), (305, 338)], RED, 3)
    f.text(317, 304, "+ NO", 15, RED, "start", True)
    f.box(190, 340, 230, 62, ["peroxynitrite", "NO가 줄어든다"], LRED, RED)
    f.arrow([(535, 260), (535, 338)], RED, 3)
    f.text(547, 304, "+ Fe2+", 15, RED, "start", True)
    f.box(440, 340, 230, 62, ["•OH", "지질·DNA 손상"], LRED, RED)
    f.box(440, 80, 400, 62, ["H2O2가 적으면 신호, 많으면 손상", "1–10 nM / 100 nM 초과"], "#ffffff", GRAY)
    f.box(60, 446, 740, 76, ["SOD의 위치: SOD1 세포질 · SOD2 미토콘드리아 · SOD3 세포 밖",
                              "산화 스트레스 → KEAP1이 NRF2를 놓침 → 항산화 유전자 증가"], LTEAL, TEAL)
    f.save("B08_ros.svg")


if __name__ == "__main__":
    hif()
    ros()
