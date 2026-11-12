"""Regenerate Tables 2 and 3 of PMC8107202 from MATLAB's default random stream.

Paper: Cao W., Wang R., Fan M., Fu X., Wang H., Wang Y., "A new froth image classification method
based on the MRMR-SSGMM hybrid model for recognition of reagent dosage condition in the coal
flotation process", Applied Intelligence 52(1):732-752 (2022). https://doi.org/10.1007/s10489-021-02328-z

MATLAB's `rand` in a fresh session (or after `rng('default')`) is the Mersenne Twister seeded with
5489, and its doubles are bit-identical to NumPy's legacy `RandomState(5489).random_sample()`.
`replay.m` is the same recipe in MATLAB / GNU Octave.

Recipe: for every 10-row block, restart the stream and take U = rand(10,5) (MATLAB fills it
column by column, so U(:,1) is draws 1-10, U(:,2) draws 11-20, ..., U(:,5) draws 41-50).
Every reproduced column is then  a + b*U(:,k), or for R and G,  B - 2 + r*U(:,3)  and
B - 1 + g*U(:,2). The (a, b) below are the roundest values that reproduce every printed digit.
The paper prints three decimals and drops trailing zeros (0.220 is printed 0.22).

Run:  python replay.py      (numpy only; exits non-zero if any claimed cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def matlab_default_rand(rows, cols):
    """MATLAB: rng('default'); rand(rows, cols)  (column-major fill)."""
    return np.random.RandomState(5489).random_sample(rows * cols).reshape(cols, rows).T


def printed(x):
    """Three decimals, trailing zeros dropped, as the tables print them."""
    return f"{x:.3f}".rstrip("0").rstrip(".")


sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- Table 2: ash content of clean coal, 10 experiments per dosage ratio --------------------------
# Each column: rng('default'); u = rand(10,1); ash = a + b*u.  Column '2:3' is not reproduced.
TABLE2 = {"1:3": (10, 1), "0.5:3": (8.5, 1.5), "1:4": (15, 3), "1:2": (6.9, 1.4)}

# --- Table 3: ten image features for 50 froth images (five blocks of 10 rows) ---------------------
# (column, k, a, b): value = a + b*U(:,k).  R and G are built from the unrounded B.
TABLE3 = [
    {  # rows 1-10
        "B": (1, 91, 12), "G": ("B", 2, -1, 0.5), "R": ("B", 3, -2, 2.3),
        "A": (1, 1180, -106), "C": (1, 168, -10),
        "E": (3, 0.156, 0.018), "En": (3, 2.30, 0.06), "I": (3, 0.20, 0.03), "Re": (3, 0.41, 0.02)},
    {  # rows 11-20
        "B": (1, 86, 6), "G": ("B", 2, -1, 0.2), "R": ("B", 3, -2, 0.3),
        "A": (1, 2000, -300), "C": (1, 330, -62),
        "E": (2, 0.128, 0.026), "Re": (2, 0.38, 0.04), "En": (4, 2.40, 0.06), "I": (4, 0.26, 0.08)},
    {  # rows 21-30
        "B": (1, 109, 12), "G": ("B", 2, -1, 0.5), "R": ("B", 3, -2, 1.2),
        "A": (1, 3000, -900), "C": (1, 264, -44),
        "E": (4, 0.18, 0.019), "Re": (4, 0.426, 0.022), "En": (2, 2.25, 0.04), "I": (2, 0.17, 0.02)},
    {  # rows 31-40
        "B": (1, 88, -8), "G": ("B", 2, -1, 0.2), "R": ("B", 3, -2, 0.6),
        "A": (1, 407, -117), "C": (1, 114, -39),
        "E": (1, 0.09, 0.025), "Re": (1, 0.28, 0.06), "En": (5, 2.48, 0.06), "I": (5, 0.40, 0.21)},
    {  # rows 41-50 (En, and A and C in rows 44 and 50, are not reproduced)
        "B": (1, 116, 15), "G": ("B", 2, -1, 0.6), "R": ("B", 3, -2, 2.0),
        "A": (1, 5000, -850), "C": (1, 500, -125),
        "E": (5, 0.227, 0.035), "Re": (5, 0.456, 0.032), "I": (1, 0.15, 0.02)},
]
NOT_CLAIMED = {(44, "A"), (50, "A"), (44, "C"), (50, "C")}   # see README, "Not explained"
T3_ORDER = ["E", "En", "I", "Re", "R", "G", "B", "N", "A", "C"]


def generate():
    gen = {}   # (table, row, column) -> exact generated value
    for col, (a, b) in TABLE2.items():
        u = matlab_default_rand(10, 1)[:, 0]
        for i in range(10):
            gen[("Table 2", i + 1, col)] = a + b * u[i]
    for blk, spec in enumerate(TABLE3):
        U = matlab_default_rand(10, 5)
        B = spec["B"][1] + spec["B"][2] * U[:, 0]
        cols = {}
        for col, p in spec.items():
            if p[0] == "B":
                cols[col] = B + p[2] + p[3] * U[:, p[1] - 1]
            else:
                cols[col] = p[1] + p[2] * U[:, p[0] - 1]
        for col, v in cols.items():
            for i in range(10):
                row = blk * 10 + i + 1
                if (row, col) not in NOT_CLAIMED:
                    gen[("Table 3", row, col)] = v[i]
    return gen


def main():
    pub = {}
    for table, fn in (("Table 2", "table2.csv"), ("Table 3", "table3.csv")):
        for r in csv.DictReader(open(HERE / fn, encoding="utf-8")):
            for k, v in r.items():
                if k != "row":
                    pub[(table, int(r["row"]), k)] = v
    gen = generate()
    order = {"Table 2": list(TABLE2), "Table 3": T3_ORDER}
    keys = sorted(gen, key=lambda k: (k[0], order[k[0]].index(k[2]), k[1]))
    out, ok_by = [], {}
    for k in keys:
        p, g = pub[k], gen[k]
        ok = printed(g) == p
        tag = (k[0], k[2], (k[1] - 1) // 10 if k[0] == "Table 3" else 0)
        ok_by.setdefault(tag, [0, 0])
        ok_by[tag][0] += ok
        ok_by[tag][1] += 1
        out.append({"table": k[0], "row": k[1], "column": k[2], "published": p,
                    "generated": repr(float(g)), "diff": sci(float(p) - g)})
    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)

    print("Table 2 (each column: rng('default'); a + b*rand(10,1))")
    for col, (a, b) in TABLE2.items():
        n_ok, n = ok_by[("Table 2", col, 0)]
        print(f"  {col:>6}  {a} + {b}*u   {n_ok} of {n}")
    print("Table 3 (each 10-row block: rng('default'); U = rand(10,5)); cells reproduced per block")
    print("  rows    " + " ".join(f"{c:>5}" for c in T3_ORDER))
    for blk in range(5):
        cells = []
        for c in T3_ORDER:
            v = ok_by.get(("Table 3", c, blk))
            cells.append(f"{v[0]:>2}/{v[1]:<2}" if v else "    -")
        print(f"  {blk*10+1:>2}-{blk*10+10:<3}  " + " ".join(cells))
    n_ok = sum(v[0] for v in ok_by.values())
    n = sum(v[1] for v in ok_by.values())
    n2 = sum(v[1] for k, v in ok_by.items() if k[0] == "Table 2")
    print(f"\n{n_ok} of {n} claimed cells ({n2} in Table 2, {n - n2} in Table 3) reproduced "
          f"exactly as printed (3 decimals).")
    sys.exit(0 if n_ok == n else 1)


if __name__ == "__main__":
    main()
