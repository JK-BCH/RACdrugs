from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 첫 평가 네 칸과 치료
f = Fig(860, 560, "급성 심부전의 첫 평가: 울혈과 관류로 나눈 네 칸과 첫 치료")
f.text(430, 28, "울혈(젖음)과 관류(차가움)로 나눈 첫 치료", 17, GRAY, "middle", True)
f.text(290, 60, "마름: 울혈 없음", 15, GRAY, "middle", True)
f.text(650, 60, "젖음: 울혈 있음", 15, GRAY, "middle", True)
f.text(20, 135, "따뜻함", 15, GRAY, "start", True)
f.text(20, 157, "관류 유지", 13, GRAY)
f.text(20, 285, "차가움", 15, GRAY, "start", True)
f.text(20, 307, "저관류", 13, GRAY)
f.box(120, 74, 340, 132, ["따뜻하고 마름 (123명)", "유발 원인을 고침", "먹는 약을 조절"], LTEAL, TEAL)
f.box(480, 74, 340, 132, ["따뜻하고 젖음 (222명)", "이뇨제", "혈압이 높으면 혈관확장제", "저산소증이면 산소, 비침습 환기"], LBLUE, BLUE)
f.box(120, 226, 340, 132, ["차갑고 마름 (16명)", "저혈량을 확인하고 조심스럽게 수액", "남은 저관류는 강심제를 검토"], LAMBER, AMBER)
f.box(480, 226, 340, 132, ["차갑고 젖음 (91명)", "쇼크 단계를 매김", "승압제·강심제로 관류를 회복", "이뇨제, 원인 치료"], LRED, RED)
f.text(430, 392, "이뇨제를 준 뒤", 16, GRAY, "middle", True)
f.box(20, 408, 240, 82, ["2시간", "소변 Na 50–70 mmol/L 이상?"], LBLUE, BLUE)
f.arrow([(260, 449), (306, 449)], GRAY)
f.box(310, 408, 240, 82, ["6시간", "소변 100–150 mL/h 이상?"], LBLUE, BLUE)
f.arrow([(550, 449), (596, 449)], GRAY)
f.box(600, 408, 240, 82, ["모자라면", "용량 두 배,", "그다음 다른 이뇨제 추가"], LPURPLE, PURPLE)
f.text(430, 522, "괄호의 수는 Nohria 2003의 452명이다. 칸별 치료는 교과서 수준의 정리다.", 14, GRAY, "middle")
f.save("B22_profile.svg")

# 2. 쇼크의 구분과 단계별 결정
f = Fig(860, 650, "쇼크의 네 유형 구분과 심인성 쇼크의 SCAI 단계별 결정")
f.text(430, 28, "쇼크: 심초음파와 혈역학으로 유형을 나눈다", 17, GRAY, "middle", True)
f.box(230, 44, 400, 58, ["저관류: 찬 사지, 소변 감소, lactate 상승", "혈압이 정상이어도 의심한다"], "#f4f6f8", GRAY)
f.parts.append(f'<path d="M430 102 L430 122 M115 122 L745 122" fill="none" stroke="{GRAY}" stroke-width="3"/>')
for x in (115, 325, 535, 745):
    f.arrow([(x, 122), (x, 144)], GRAY)
f.box(20, 146, 190, 104, ["저혈량", "CO ↓, 충만압 ↓", "SVR ↑", "수액·수혈, 지혈"], LAMBER, AMBER)
f.box(230, 146, 190, 104, ["심인성", "CO ↓, 쐐기압 ↑", "SVR ↑", "원인 치료, 단계 매김"], LRED, RED)
f.box(440, 146, 190, 104, ["폐쇄성", "CO ↓, 우심방압 ↑", "SVR ↑", "막힌 것을 푼다"], LPURPLE, PURPLE)
f.box(650, 146, 190, 104, ["분포성", "CO 정상·↑", "SVR ↓", "수액, 승압제, 항균제"], LBLUE, BLUE)
f.arrow([(325, 250), (325, 292)], RED)
f.text(345, 277, "심인성이면", 14, RED)
f.text(520, 277, "SCAI 단계와 할 일", 16, GRAY, "start", True)
st = [("A 위험", "쇼크 징후 없음", "감시, 원인 치료", LTEAL, TEAL),
      ("B 시작", "불안정, 관류는 유지", "자주 재평가", LTEAL, TEAL),
      ("C 전형", "저관류", "약, 혈역학 감시", LAMBER, AMBER),
      ("D 악화", "첫 치료에 실패", "약 추가, 기구 검토", LRED, RED),
      ("E 극한", "붕괴 또는 임박", "구조 치료, 목표 논의", LRED, RED)]
for i, (a, b, c, lf, s) in enumerate(st):
    f.box(14 + i * 168, 294, 160, 92, [a, b, c], lf, s, 14)
f.arrow([(430, 386), (430, 420)], GRAY)
f.box(230, 422, 400, 40, ["경색 쇼크면 어느 단계든 응급 재개통"], LRED, RED)
f.text(430, 494, "기구를 고르기 전에 확인할 것", 16, GRAY, "middle", True)
f.box(20, 508, 265, 92, ["미세축류 펌프", "STEMI, 좌심실 위주, 혼수 없음", "우심실부전이면 부적합"], LBLUE, BLUE)
f.box(298, 508, 265, 92, ["VA-ECMO", "양심실·호흡부전, 심정지", "일상적으로 쓰면 이득 없음"], LPURPLE, PURPLE)
f.box(576, 508, 265, 92, ["IABP", "기계적 합병증의 가교", "일상적으로 쓰면 이득 없음"], LTEAL, TEAL)
f.text(430, 630, "모식도. 단계는 SCAI 2022, 기구는 9절의 시험과 지침을 바탕으로 정리했다.", 14, GRAY, "middle")
f.save("B22_shock.svg")
