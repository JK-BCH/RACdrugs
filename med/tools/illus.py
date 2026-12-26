"""삽화 공용 도구. Servier Medical Art(CC BY 3.0, Bioicons 배포본)에 한국어 표기와 화살표를 얹는다.

그림 함수는 illus_A.py, illus_B.py, illus_C.py에 있다. 실행: python tools/illus_B.py b13 b14 (이름을 빼면 전부)
쓴 원본 SVG는 tools/art/에 모은다. 없으면 refs/_src/img/bio(Bioicons 사본)에서 한 번 꺼내 온다.
"""
import base64
import math
import pathlib
import re
import subprocess
import sys

from figs import AMBER, BLUE, GRAY, LAMBER, LBLUE, LPURPLE, LRED, LTEAL, PURPLE, RED, TEAL, Fig  # noqa: F401

HERE = pathlib.Path(__file__).resolve().parent
ART, BIO = HERE / "art", HERE.parent / "refs" / "_src" / "img"
INK, P = "#222", math.pi
CRED = "그림 소재: Servier Medical Art(smart.servier.com), CC BY 3.0, 조합·변형함."
OWN = "모든 그림을 직접 그렸다."


def grab(n):
    f = ART / f"{n}.svg"
    if not f.exists():
        ps = [a for a in (BIO / "bio.txt").read_text(encoding="utf-8").splitlines() if a.endswith(f"/{n}.svg") and "/Servier/" in a]
        ART.mkdir(exist_ok=True)
        f.write_bytes(subprocess.check_output(["git", "-C", str(BIO / "bio"), "show", "HEAD:" + ps[0]]))
    return f


def src(n):
    """원본 viewBox가 그림 끝을 자르는 경우가 있어 clipPath 범위까지 넓힌다."""
    t = grab(n).read_text(encoding="utf-8")
    m = re.search(r'<path d="M([\d.-]+) ([\d.-]+)h([\d.]+)v([\d.]+)H', t)
    if m:
        x, y, w, h = map(float, m.groups())
        t = re.sub(r'viewBox="[^"]+"', f'viewBox="0 0 {x + w:.1f} {y + h:.1f}"', t, count=1)
    return t


class ViewBox(dict):
    def __missing__(self, n):
        v = re.search(r'viewBox="([^"]+)"', src(n)).group(1).split()
        self[n] = (float(v[2]), float(v[3]))
        return self[n]


VB = ViewBox()


class Il(Fig):
    def __init__(self, *a):
        super().__init__(*a)
        self.defs = {}

    def raw(self, x):
        self.parts.append(x)

    def art(self, n, x, y, w, h, op=1, rot=0, cx=None, cy=None, stretch=False):
        """그림 n을 (x,y,w,h)에 놓고 (cx,cy)를 중심으로 rot도 돌린다."""
        self.defs.setdefault(n, base64.b64encode(src(n).encode()).decode())
        cx, cy = x + w / 2 if cx is None else cx, y + h / 2 if cy is None else cy
        t = f' transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"' if rot else ""
        par = "none" if stretch else "xMidYMid meet"
        self.raw(f'<g{t} opacity="{op}"><svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                 f'viewBox="0 0 {VB[n][0]} {VB[n][1]}" preserveAspectRatio="{par}"><use href="#a-{n}"/></svg></g>')

    def tube(self, d, c, hi, w=16):
        self.raw(f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="#333" stroke-width="{w + 2.4}"/>'
                 f'<path d="{d}" stroke="{c}" stroke-width="{w}"/><path d="{d}" stroke="{hi}" stroke-width="{w * .28:.1f}" '
                 f'transform="translate({-w * .2:.1f} {-w * .12:.1f})"/></g>')

    def flow(self, d, c, w=4):
        self.raw(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w + 4}" stroke-linecap="round" opacity=".9"/>'
                 f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#m{c[1:]})"/>')

    def lab(self, x, y, t, size=15, c=INK, anchor="start", bold=True, halo="#fff"):
        self.raw(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{c}" '
                 f'stroke="{halo}" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{t}</text>')

    def sub(self, x, y, t, anchor="start", size=13.5):
        self.lab(x, y, t, size, GRAY, anchor, False)

    def lead(self, x1, y1, x2, y2):
        self.raw(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#222" stroke-width="1.1"/><circle cx="{x2}" cy="{y2}" r="2.6" fill="#222"/>')

    def badge(self, x, y, n, c):
        self.raw(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">{n}</text>')

    def out(self, name):
        ims = "".join(f'<image id="a-{n}" width="{VB[n][0]}" height="{VB[n][1]}" preserveAspectRatio="none" '
                      f'href="data:image/svg+xml;base64,{b}"/>' for n, b in self.defs.items())
        self.parts.insert(0, f"<defs>{ims}</defs>")
        self.save(name)


def disc(f, x, y, r, c, st="none"):
    f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{st}"/>')


def around(f, n, cx, cy, r, num, w, h, off=0, op=1):
    side = 1 if n == "cell-squamos" else -1   # 내피는 기저막이 바깥을 보게 놓는다
    for i in range(num):
        f.art(n, cx - w / 2, cy + side * r - h / 2, w, h, op, 360 * i / num + off, cx, cy, True)


def wavy(f, cx, cy, r, n, amp, w):
    pts = [(cx + (r + amp * math.sin(n * t)) * math.cos(t), cy + (r + amp * math.sin(n * t)) * math.sin(t))
           for t in (2 * P * i / 360 for i in range(361))]
    f.raw('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'Z" fill="none" stroke="#6b5a2a" stroke-width="{w}"/>')


def lip(f, x, y, a, s=1):
    """인지질 1개. 머리는 (x,y), 꼬리는 a도 방향."""
    f.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({s})"><path d="M3 -2C7 -4 9 0 14 -2.5M3 2C7 0 9 4 14 1.5" '
          'fill="none" stroke="#b98a00" stroke-width="1.5"/><circle r="3.6" fill="#f3b61f" stroke="#7a5a00" stroke-width=".8"/></g>')


def lamellar(f, x, y, r):
    for i, q in enumerate((1, .74, .48, .22)):
        f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * q:.1f}" fill="{"none" if i else "#fff3c4"}" stroke="#a87900" stroke-width="{min(1.5, r * .12):.2f}"/>')


def alveolus(f, cx, cy, rf, n1, at2, film):
    """rf(각도)는 벽 안쪽 반지름, at2는 AT2의 각도. film이 없으면 RDS로 그린다."""
    def pt(t, d=0):
        return cx + (rf(t) + d) * math.cos(t), cy + (rf(t) + d) * math.sin(t)

    def path(d):
        return "M" + "L".join("%.1f %.1f" % pt(2 * P * i / 240, d) for i in range(240)) + "Z"

    def walk(d, step):
        run, prev = 0, pt(0, d)
        for i in range(1, 1200):
            t = 2 * P * i / 1200
            q = pt(t, d)
            run += math.dist(prev, q)
            prev = q
            if run > step:
                run = 0
                yield t, q

    f.raw(f'<path d="{path(38)}" fill="#f6dfe3" stroke="#d9aab3"/><path d="{path(24)}" fill="none" stroke="#333" stroke-width="20"/>'
          f'<path d="{path(24)}" fill="none" stroke="#e98f8f" stroke-width="17.5"/>')
    for t, q in walk(24, 27):
        f.art("erythrocyte", q[0] - 7, q[1] - 7, 14, 14, 1, math.degrees(t))
    f.raw(f'<path d="{path(6)}" fill="#dff1fb" stroke="#8d3f57" stroke-width="9"/><path d="{path(6)}" fill="none" stroke="#f0a9ba" stroke-width="7"/>')
    for i in range(n1):
        t = 2 * P * (i + .5) / n1
        q = pt(t, 5)
        f.raw(f'<ellipse cx="{q[0]:.1f}" cy="{q[1]:.1f}" rx="9" ry="5" transform="rotate({math.degrees(t) + 90:.0f} {q[0]:.1f} {q[1]:.1f})" '
              'fill="#77709f" stroke="#443" stroke-width=".8"/>')
    f.raw(f'<path d="{path(-9)}" fill="#fff"/>')
    if not film:
        f.raw(f'<path d="{path(-7)}" fill="none" stroke="#c2185b" stroke-opacity=".55" stroke-width="10" stroke-dasharray="70 10 40 6"/>')
    for a in at2:
        q, r = pt(math.radians(a), -6), math.radians(a + 90)
        f.art("cell-cuboid-1", q[0] - 20, q[1] - 20, 40, 40, 1, a + 90)
        for dx, dy in ((-13, -13), (13, -13), (13, 12), (-13, 12)) if film else ((-13, -13),):
            lamellar(f, q[0] + dx * math.cos(r) - dy * math.sin(r), q[1] + dx * math.sin(r) + dy * math.cos(r), 5)
    if film:
        for t, q in walk(-10, 9):
            if all(abs((t - math.radians(a) + P) % (2 * P) - P) * rf(t) > 27 for a in at2):
                lip(f, *q, math.degrees(t) + 180, .8)


def put(f, n, x, y, w, **k):
    """n을 가로 w로 놓고, 그림 안의 자리(가로·세로 %)를 좌표로 바꾸는 함수를 돌려준다."""
    h = w * VB[n][1] / VB[n][0]
    f.art(n, x, y, w, h, **k)
    return lambda px, py: (x + w * px / 100, y + h * py / 100)


def foot(f, y, note, own=""):
    """맨 아래 두 줄: 모식도 설명과 그림 출처. own이 없으면 전부 직접 그린 그림이다."""
    f.text(16, y, note, 11.5)
    f.text(16, y + 20, f"{CRED} {own}" if own else OWN, 11.5)


def run(space):
    for name in sys.argv[1:] or [k for k in space if re.fullmatch(r"[abc]\d\d\w*", k)]:
        space[name]()
