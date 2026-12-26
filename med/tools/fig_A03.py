from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

f = Fig(860, 640, "신생아 진찰에서 부위별로 볼 것")
f.text(430, 34, "머리부터 발끝까지: 부위마다 한 가지는 꼭 확인한다", 18, bold=True, anchor="middle")
body = f'fill="{LAMBER}" stroke="{AMBER}" stroke-width="2.5"'
f.parts.append(f'<circle cx="430" cy="135" r="58" {body}/>')
f.parts.append(f'<path d="M385,205 Q430,188 475,205 Q505,300 470,410 Q430,430 390,410 Q355,300 385,205 Z" {body}/>')
for d in ("M385,215 Q330,230 322,290 Q320,315 338,318 Q352,280 380,262 Z", "M475,215 Q530,230 538,290 Q540,315 522,318 Q508,280 480,262 Z",
          "M392,412 Q360,450 372,520 Q376,548 400,545 Q402,480 426,424 Z", "M468,412 Q500,450 488,520 Q484,548 460,545 Q458,480 434,424 Z"):
    f.parts.append(f'<path d="{d}" {body}/>')
f.parts.append(f'<path d="M430,88 l12,12 l-12,14 l-12,-14 Z" fill="{LRED}" stroke="{RED}" stroke-width="2"/>')
for x in (410, 450):
    f.parts.append(f'<circle cx="{x}" cy="138" r="6" fill="{GRAY}"/>')
f.parts.append(f'<path d="M416,164 Q430,174 444,164" fill="none" stroke="{GRAY}" stroke-width="3"/>')
f.parts.append(f'<circle cx="430" cy="355" r="5" fill="{GRAY}"/>')
L = [(70, ["머리", "천문, 봉합, 두피 부종"], LRED, RED, (418, 100)),
     (165, ["입", "구개열, 침과 거품"], LRED, RED, (418, 168)),
     (260, ["팔", "양쪽을 고르게 움직이는가"], LPURPLE, PURPLE, (330, 280)),
     (355, ["배", "팽만, 덩어리, 녹색 구토"], LTEAL, TEAL, (412, 345)),
     (450, ["엉덩이", "Barlow와 Ortolani"], LPURPLE, PURPLE, (385, 430)),
     (545, ["등(뒤집어서)", "오목, 털 다발, 혈관종"], LPURPLE, PURPLE, None)]
R = [(70, ["눈", "red reflex, 좌우 비교"], LRED, RED, (460, 136)),
     (165, ["귀", "모양, 귀 앞 살점·구멍"], LRED, RED, (490, 142)),
     (260, ["가슴", "호흡수, 함몰, 신음, 심잡음"], LBLUE, BLUE, (450, 260)),
     (355, ["대퇴동맥", "맥이 만져지는가"], LBLUE, BLUE, (452, 405)),
     (450, ["생식기와 항문", "고환, 모양, 항문의 구멍"], LTEAL, TEAL, (434, 420)),
     (545, ["피부와 색", "황달, 청색증, 반점"], LAMBER, AMBER, None)]
for y, t, a, b, to in L:
    f.box(25, y, 215, 62, t, a, b)
    if to: f.arrow([(242, y+31), to], b, 2)
for y, t, a, b, to in R:
    f.box(620, y, 215, 62, t, a, b)
    if to: f.arrow([(618, y+31), to], b, 2)
f.text(430, 592, "모식도", 13, GRAY, anchor="middle")
f.save("A03_headtotoe.svg")

f = Fig(860, 520, "두피 부종 세 가지의 위치: 산류, 모상건막하 출혈, 두혈종")
f.text(430, 34, "두피 부종은 어느 층에 고였는지로 나눈다", 18, bold=True, anchor="middle")
S = [(20, "산류", "caput succedaneum", ["피부 밑, 건막 위", "봉합을 넘는다", "출생 때 가장 크다"], "caput"),
     (300, "모상건막하 출혈", "subgaleal hemorrhage", ["건막과 골막 사이", "봉합을 넘는다", "커지면 쇼크"], "sub"),
     (580, "두혈종", "cephalohematoma", ["골막과 뼈 사이", "봉합을 넘지 않는다", "몇 주에 걸쳐 준다"], "ceph")]
def line(x, pts, c, w):
    f.parts.append(f'<path d="{pts}" fill="none" stroke="{c}" stroke-width="{w}"/>')
for x, k, e, t, kind in S:
    f.text(x+130, 72, k, 17, RED, "middle", True); f.text(x+130, 93, e, 13, GRAY, "middle")
    up = {"caput": (45, 0, 0), "sub": (45, 45, 0), "ceph": (45, 45, 45)}[kind]
    ys, yg, yp = 205, 240, 262
    a, b = (x+20, x+240) if kind != "ceph" else (x+22, x+118)
    m = (a+b)/2
    def curve(y, h):
        return f"M{x},{y} L{a},{y} Q{m},{y-2*h} {b},{y} L{x+260},{y}" if h else f"M{x},{y} L{x+260},{y}"
    lo, hlo = {"caput": (yg, 0), "sub": (yp, 0), "ceph": (278, 0)}[kind]
    top, h = {"caput": (ys, 45), "sub": (yg, 45), "ceph": (yp, 45)}[kind]
    f.parts.append(f'<path d="M{a},{lo-3} L{a},{top} Q{m},{top-2*h} {b},{top} L{b},{lo-3} Z" fill="{LRED}" stroke="{RED}" stroke-width="1"/>')
    line(x, curve(ys, up[0]), AMBER, 7)
    line(x, curve(yg, up[1]), TEAL, 4)
    line(x, curve(yp, up[2]), PURPLE, 4)
    f.parts.append(f'<rect x="{x}" y="279" width="122" height="24" fill="{GRAY}"/><rect x="{x+138}" y="279" width="122" height="24" fill="{GRAY}"/>')
    f.text(x+130, 322, "봉합", 13, GRAY, "middle")
    f.box(x+20, 340, 220, 92, t, LRED if kind == "sub" else LBLUE, RED if kind == "sub" else BLUE)
lx = 90
for c, n in ((AMBER, "피부"), (TEAL, "건막(galea)"), (PURPLE, "골막"), (GRAY, "머리뼈"), (RED, "고인 액체·피")):
    f.parts.append(f'<rect x="{lx}" y="456" width="26" height="10" fill="{c}"/>'); f.text(lx+34, 467, n, 14); lx += 145
f.text(430, 500, "모식도. 두께와 크기는 실제 비율이 아니다", 13, GRAY, anchor="middle")
f.save("A03_scalp.svg")
