from figs import Fig, RED, BLUE, PURPLE, GRAY, TEAL, AMBER, LRED, LBLUE, LPURPLE, LTEAL, LAMBER

# 1. 전색전이 우심실에 거는 부하와 순환이 무너지는 순서
f = Fig(860, 560, "폐색전에서 우심실 압력부하가 순환을 무너뜨리는 순서")
f.text(430, 26, "전색전 → 우심실 압력부하 → 스스로 도는 고리", 17, GRAY, "middle", True)
f.box(300, 42, 260, 50, ["폐동맥 폐쇄 + 혈관수축", "PVR ↑"], LTEAL, TEAL)
f.box(600, 130, 240, 56, ["우심실 확장", "벽 장력 ↑ · 산소 요구 ↑"], LBLUE, BLUE)
f.box(600, 250, 240, 56, ["중격이 좌심실을 민다", "좌심실 충만 ↓"], LBLUE, BLUE)
f.box(600, 370, 240, 56, ["심박출량 ↓", "혈압 ↓"], LRED, RED)
f.box(310, 468, 240, 56, ["우심실 관류압 ↓", "+ 심낭의 조임"], LRED, RED)
f.box(20, 370, 240, 56, ["우심실 허혈"], LRED, RED)
f.box(20, 250, 240, 56, ["우심실 수축 ↓"], LRED, RED)
f.box(20, 130, 240, 72, ["끊는 지점", "재관류 · 평균동맥압 유지", "수액 500 mL 이하 · 산소"], LAMBER, AMBER)
f.arrow([(560, 67), (720, 67), (720, 130)], TEAL, 4)
f.arrow([(720, 186), (720, 250)], BLUE)
f.arrow([(720, 306), (720, 370)], BLUE)
f.arrow([(720, 426), (720, 496), (550, 496)], RED)
f.arrow([(310, 496), (140, 496), (140, 426)], RED)
f.arrow([(140, 370), (140, 306)], RED)
f.arrow([(260, 278), (285, 278), (285, 398), (600, 398)], RED, 4)
f.text(430, 388, "고리가 돈다", 14, RED, "middle", True)
f.arrow([(140, 202), (140, 250)], AMBER, 4)
f.text(430, 236, "저산소는 중증도의", 14, GRAY, "middle")
f.text(430, 256, "단독 지표가 아니다", 14, GRAY, "middle")
f.text(430, 294, "환기-관류 불균형 +", 13, GRAY, "middle")
f.text(430, 312, "낮은 혼합정맥 산소포화도", 13, GRAY, "middle")
f.text(12, 548, "모식도. 순서는 2026 AHA/ACC 지침을 옮긴 2026 종설(10.3389/fcvm.2026.2002611)과 우심실부전 종설을 따랐다.", 12.5)
f.save("B23_cascade.svg")

# 2. A-E 범주별 치료 수위
f = Fig(860, 560, "2026 AHA/ACC A-E 범주에 따른 치료 수위 결정")
f.text(430, 26, "범주를 매기고 치료 수위를 고른다", 17, GRAY, "middle", True)
f.box(240, 42, 380, 50, ["모든 범주: 항응고를 먼저 시작한다", "LMWH &gt; UFH · DOAC &gt; 비타민 K 길항제"], LTEAL, TEAL)
rows = [("A · B", "무증상 또는 낮은 점수", "외래·조기 퇴원", LTEAL, TEAL),
        ("C1 · C2", "점수 상승, 우심실·표지자 한쪽까지", "항응고 단독", LBLUE, BLUE),
        ("C3", "우심실 + 표지자 둘 다 이상", "감시 + 구조 계획", LAMBER, AMBER),
        ("D1 · D2", "일시적 저혈압 · 정상압 쇼크", "재관류 고려 가능", LAMBER, AMBER),
        ("E1 · E2", "지속 저혈압 · 불응성 쇼크", "재관류 + 순환 보조", LRED, RED)]
for i, (a, b, c, lf, s) in enumerate(rows):
    y = 108 + i * 76
    f.box(20, y, 110, 62, [a], lf, s)
    f.box(140, y, 330, 62, [b], "#f4f6f8", GRAY, 14)
    f.box(480, y, 200, 62, [c], lf, s, 14)
f.box(690, 108, 150, 138, ["전신 혈전용해는", "해롭다", "(3등급)"], LRED, RED, 14)
f.box(690, 260, 150, 138, ["카테터 치료는", "이득 불확실", "(2b)"], LAMBER, AMBER, 14)
f.box(690, 412, 150, 62, ["혈전용해 2a", "ECMO는 가교"], LRED, RED, 14)
f.text(430, 508, "수위를 올릴 때 확인: lactate · PERT 소집(C-E는 1등급) · 진정과 삽관을 피한다", 14, GRAY, "middle", True)
f.text(12, 540, "모식도. 범주와 등급은 2026 AHA/ACC 지침을 옮긴 종설(10.3389/fcvm.2026.2002611)과 PERT 논평(10.1016/j.jacadv.2026.103354)을 따랐다.", 12.5)
f.save("B23_decision.svg")
