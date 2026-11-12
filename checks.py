"""Checks on Tables 2, 3 and 8 of PMC8107202, beyond the cell-by-cell replay in replay.py.

Part 1 needs no random-number generator: patterns in the published numbers themselves.
Part 2 records the searches behind every "not reproduced" statement in the README.

Run:  python checks.py
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(fn):
    rows = list(csv.DictReader(open(HERE / fn, encoding="utf-8")))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "row"}


t2, t3 = load("table2.csv"), load("table3.csv")
BLOCKS = [slice(b * 10, b * 10 + 10) for b in range(5)]
label = lambda b: f"rows {b*10+1}-{b*10+10}"
corr = lambda x, y: float(np.corrcoef(x, y)[0, 1])

print("PART 1. Patterns in the published values (no generator)\n")

print("1. Table 3, R and G against B in each 10-row block (published values)")
for b, s in enumerate(BLOCKS):
    gb, rb = t3["G"][s] - t3["B"][s], t3["R"][s] - t3["B"][s]
    print(f"   {label(b):11s} G - B from {gb.min():+.3f} to {gb.max():+.3f};  "
          f"R - B from {rb.min():+.3f} to {rb.max():+.3f};  corr(B, G) = {corr(t3['B'][s], t3['G'][s]):.4f}")

print("\n2. Table 3, texture features that move together within a block (Pearson r, published values)")
for b, s in enumerate(BLOCKS):
    print(f"   {label(b):11s} r(E, Re) = {corr(t3['E'][s], t3['Re'][s]):.4f};  "
          f"r(En, I) = {corr(t3['En'][s], t3['I'][s]):.4f};  r(E, En) = {corr(t3['E'][s], t3['En'][s]):+.4f}")

print("\n3. Table 3, A and C within a block: exact straight line through the published pairs?")
for b, s in enumerate(BLOCKS):
    keep = np.ones(10, bool)
    if b == 4:
        keep[[3, 9]] = False            # rows 44 and 50
    A, C = t3["A"][s][keep], t3["C"][s][keep]
    co = np.polyfit(A, C, 1)
    res = np.abs(C - np.polyval(co, A)).max()
    note = " (rows 44 and 50 left out)" if b == 4 else ""
    print(f"   {label(b):11s} C = {co[1]:9.4f} + {co[0]:+.6f} * A; largest residual {res:.4f}{note}")
s = BLOCKS[4]
co = np.polyfit(np.delete(t3["A"][s], [3, 9]), np.delete(t3["C"][s], [3, 9]), 1)
for i in (3, 9):
    print(f"   row {41+i}: published C {t3['C'][s][i]:.3f}; the line through the other 8 rows gives "
          f"{np.polyval(co, t3['A'][s][i]):.3f} for its A {t3['A'][s][i]:.3f}")

print("\n4. Table 3, N (bubble count) against A (bubble area) within a block")
print("   N is never higher in a row with a larger A (rank order kept)?")
for b, s in enumerate(BLOCKS):
    A, N = t3["A"][s], t3["N"][s]
    o = np.argsort(A)
    viol = [int(b * 10 + o[j + 1] + 1) for j in range(9) if N[o][j + 1] > N[o][j]]
    print(f"   {label(b):11s} N in order of increasing A: {' '.join(str(int(x)) for x in N[o])}"
          f"  -> {'kept' if not viol else 'broken at row(s) ' + ', '.join(map(str, viol))}")

print("\n5. Table 2, ranges of each column and Table 8's 'Predicted ash content of clean coal (%)'")
t8 = {"class a": "10-11", "class b": "11-14", "class c": "8.5-10", "class d": "14-18"}
maps = {"1:3": "10 + 1*u -> 10 to 11", "2:3": "(not reproduced)", "0.5:3": "8.5 + 1.5*u -> 8.5 to 10",
        "1:4": "15 + 3*u -> 15 to 18", "1:2": "6.9 + 1.4*u -> 6.9 to 8.3"}
for c, v in t2.items():
    print(f"   {c:>5}: published {v.min():6.3f} to {v.max():6.3f}; generator map {maps[c]}")
print("   Table 8 intervals: " + "; ".join(f"{k} {v}" for k, v in t8.items()))

print("\n6. Table 2, column '2:3' against column '1:3' (= 10 + u)")
r = corr(t2["2:3"], t2["1:3"])
rank = lambda x: np.argsort(np.argsort(x))
print(f"   Pearson r = {r:.4f}; Spearman rho = {corr(rank(t2['2:3']), rank(t2['1:3'])):.4f}")
print("   column 2:3 sorted by column 1:3: " + " ".join(f"{x:.3f}" for x in t2["2:3"][np.argsort(t2["1:3"])]))

# --------------------------------------------------------------------------------------------
print("\nPART 2. Searches for the cells replay.py does not reproduce (MATLAB default stream, seed 5489)\n")
STREAM = np.random.RandomState(5489).random_sample(2010)
U = STREAM[:50].reshape(5, 10).T            # MATLAB: rng('default'); U = rand(10,5)


def best_affine(y, start_max=2000):
    """Smallest worst-case residual of y = a + b*u over all 10-draw windows u starting at 0..start_max-1."""
    best = (np.inf, None)
    for o in range(start_max):
        x = STREAM[o:o + len(y)]
        X = np.c_[np.ones_like(x), x]
        c, *_ = np.linalg.lstsq(X, y, rcond=None)
        m = np.abs(y - X @ c).max()
        if m < best[0]:
            best = (m, o)
    return best


def best_two(y):
    """Smallest worst-case residual of y = a + b*U(:,1) + c*U(:,k), k = 2..5."""
    out = []
    for k in range(1, 5):
        X = np.c_[np.ones(10), U[:, 0], U[:, k]]
        c, *_ = np.linalg.lstsq(X, y, rcond=None)
        out.append((np.abs(y - X @ c).max(), k + 1))
    return min(out)


tests = [("Table 2 column 2:3", t2["2:3"], 0.0005),
         ("Table 3 En rows 41-50", t3["En"][40:50], 0.0005)]
tests += [(f"Table 3 N {label(b)}", t3["N"][s], 0.5) for b, s in enumerate(BLOCKS)]
print("7. Best straight-line fit value = a + b*u, u any 10 consecutive draws from positions 0-2009,")
print("   and a + b*U(:,1) + c*U(:,k). A match needs the worst residual below half the printed step.")
for name, y, tol in tests:
    m, o = best_affine(y)
    m2, k = best_two(y)
    print(f"   {name:24s} one window: {m:.4f} (positions {o}-{o+9});  "
          f"U(:,1) and U(:,{k}): {m2:.4f};  needed < {tol}")

print("\n8. Rows 44 and 50 of Table 3: the block's map (rows 41-50: A = 5000 - 850*U(:,1), "
      "C = 500 - 125*U(:,1)) against the published cells")
for i in (3, 9):
    gA, gC = 5000 - 850 * U[i, 0], 500 - 125 * U[i, 0]
    pA, pC = t3["A"][40 + i], t3["C"][40 + i]
    print(f"   row {41+i}: U(:,1) = {U[i,0]:.4f};  A published {pA:.3f}, map {gA:.3f}, difference {pA-gA:.3f};  "
          f"C published {pC:.3f}, map {gC:.3f}, difference {pC-gC:.3f}")
print("   The other six columns of rows 44 and 50 (E, I, Re, R, G, B) are reproduced (replay.py).")

print("\n9. N against the first draws U(:,1) in each block: rows out of rank order")
for b, s in enumerate(BLOCKS):
    o = np.argsort(U[:, 0])
    N = t3["N"][s][o]
    viol = [int(b * 10 + o[j + 1] + 1) for j in range(9) if N[j + 1] < N[j]]
    print(f"   {label(b):11s} N sorted by U(:,1): {' '.join(str(int(x)) for x in N)}"
          f"  -> {'monotone' if not viol else 'out of order at row(s) ' + ', '.join(map(str, viol))}")
print("   (Item 4 shows that N also keeps the rank order of the published A in all five blocks,")
print("   including rows 44 and 50.)")
