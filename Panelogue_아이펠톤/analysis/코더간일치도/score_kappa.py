# -*- coding: utf-8 -*-
"""채워온 코딩시트 두 장으로 Cohen's κ 를 계산한다.

  python score_kappa.py            # kappa/ 폴더의 코딩시트_A.csv · 코딩시트_B.csv
"""
import csv, io, os, sys
from collections import Counter, defaultdict
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))   # 이 파일이 있는 폴더에서 읽는다

def load(who):
    p = os.path.join(D, "코딩시트_%s.csv" % who)
    out = {}
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        v = (r.get("▶ 범주 (여기에 적으세요)") or "").strip()
        if v: out[int(r["번호"])] = v
    return out

A, B = load("A"), load("B")
KEY = {int(r["번호"]): r["자동코딩 범주"]
       for r in csv.DictReader(open(os.path.join(D, "_자동코딩_정답지.csv"), encoding="utf-8-sig"))}

both = sorted(set(A) & set(B))
if not both:
    print("두 시트에서 함께 채워진 항목이 없습니다. 범주 칸을 채운 뒤 다시 실행하세요.")
    sys.exit(0)
miss = sorted(set(KEY) - set(both))

def kappa(x, y):
    n = len(x)
    po = sum(1 for a, b in zip(x, y) if a == b) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] / n * cy[k] / n for k in set(cx) | set(cy))
    return po, pe, (po - pe) / (1 - pe) if pe < 1 else 1.0

xa = [A[i] for i in both]; xb = [B[i] for i in both]
po, pe, k = kappa(xa, xb)

print("=" * 66)
print("코더 간 일치도 — 코더 A vs 코더 B")
print("=" * 66)
print("  대상 %d건 (전체 %d건 중 %.0f%%)%s"
      % (len(both), len(KEY), len(both) / len(KEY) * 100,
         "   미기입 %d건 제외" % len(miss) if miss else ""))
print("  관찰 일치도 Po   %.3f  (%d / %d 건 일치)"
      % (po, sum(1 for a, b in zip(xa, xb) if a == b), len(both)))
print("  우연 일치도 Pe   %.3f" % pe)
print("  Cohen's κ       %.3f" % k)
LV = [(.81, "거의 완전 일치"), (.61, "상당한 일치"), (.41, "보통 일치"),
      (.21, "약한 일치"), (.00, "미미한 일치")]
print("  해석             %s (Landis & Koch)"
      % next(t for lo, t in LV if k >= lo))

print("\n" + "-" * 66)
print("두 코더가 갈린 항목")
print("-" * 66)
dis = [(i, A[i], B[i]) for i in both if A[i] != B[i]]
if not dis: print("  없음 — 전건 일치")
for i, a, b in dis: print("  %2d번   A: %-20s B: %s" % (i, a, b))

print("\n" + "=" * 66)
print("자동 코딩과의 일치도")
print("=" * 66)
for who, m in (("A", A), ("B", B)):
    s = sorted(set(m) & set(KEY))
    hit = sum(1 for i in s if m[i] == KEY[i])
    _, _, kk = kappa([m[i] for i in s], [KEY[i] for i in s])
    print("  코더 %s vs 자동   %2d/%2d 일치 (%.0f%%)   κ = %.3f"
          % (who, hit, len(s), hit / len(s) * 100, kk))
agree = [i for i in both if A[i] == B[i]]
if agree:
    hit = sum(1 for i in agree if A[i] == KEY[i])
    print("  두 사람이 합의한 %d건 중 자동 코딩과 같은 것 %d건 (%.0f%%)"
          % (len(agree), hit, hit / len(agree) * 100))

print("\n" + "-" * 66)
print("범주별 — 자동 코딩이 사람과 어긋난 곳")
print("-" * 66)
g = defaultdict(lambda: [0, 0])
for i in agree:
    g[KEY[i]][1] += 1
    if A[i] == KEY[i]: g[KEY[i]][0] += 1
for cat, (h, n) in sorted(g.items(), key=lambda x: -x[1][1]):
    bar = "" if h == n else "   ← 검토 필요"
    print("  %-22s %2d/%2d%s" % (cat, h, n, bar))

print("\n" + "=" * 66)
print("  논문·발표에 이렇게 쓰면 됩니다")
print("=" * 66)
print("  185건 중 무작위 %d건(20%%)을 연구자 2인이 독립 코딩한 결과" % len(KEY))
print("  코더 간 일치도는 Cohen's κ = %.2f (관찰 일치 %.0f%%)였다." % (k, po * 100))
