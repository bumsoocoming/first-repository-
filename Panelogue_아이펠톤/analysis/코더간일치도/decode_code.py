# -*- coding: utf-8 -*-
"""코더가 보낸 결과 코드를 코딩시트 CSV 로 되돌린다.
   사용: python decode_code.py "PANELOGUE-KAPPA B 4,1,2,..."
"""
import csv, io, os, re, sys
from collections import Counter
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

CATS = ["수치·사실·근거", "반례·실패·위험", "피해·공정성·책임", "성과·실행 가능성",
        "권력·자본·제도 구조", "조건·비용·절충", "양보·부분 인정",
        "감정·도덕적 압박", "사회자 질문·선택 압박", "일반 주장"]
D = os.path.dirname(os.path.abspath(__file__))

raw = " ".join(sys.argv[1:])
m = re.search(r"PANELOGUE-KAPPA\s+([AB])\s+([0-9,\-\s]+)", raw)
assert m, "코드 형식을 못 읽음 — 'PANELOGUE-KAPPA A 1,2,...' 형태여야 한다"
who = m.group(1)
nums = [t.strip() for t in m.group(2).split(",") if t.strip()]

name = "코딩시트_%s.csv" % who
path = os.path.join(D, name)

rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
assert len(nums) == len(rows), "항목 수가 안 맞음 — 코드 %d개 / 시트 %d행" % (len(nums), len(rows))

col = "▶ 범주 (여기에 적으세요)"
blank = 0
for r, t in zip(rows, nums):
    if t == "-" or not t.isdigit():
        r[col] = ""; blank += 1; continue
    k = int(t)
    assert 1 <= k <= len(CATS), "범위를 벗어난 번호: %s" % t
    r[col] = CATS[k - 1]

def dump(p):
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
dump(path); where = os.path.basename(D)

print("코더 %s — %d건 저장 (미기입 %d건)" % (who, len(nums) - blank, blank))
print("  저장 위치: %s" % where)
print("\n범주 분포")
for k, v in Counter(r[col] for r in rows if r[col]).most_common():
    print("  %-22s %2d" % (k, v))
