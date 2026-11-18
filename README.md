# Reproducing data in "A new froth image classification method based on the MRMR-SSGMM hybrid model for recognition of reagent dosage condition in the coal flotation process" with a random number generator

## Summary

- **476 of the 550 numbers in Tables 2 and 3 are reproduced exactly**, to all three printed
  decimals, by MATLAB's default random stream (Mersenne Twister, seed 5489). That is 40 of 50 ash
  contents in Table 2 and 436 of 500 froth-image features in Table 3.
- **The recipe.** Each column of Table 2, and each 10-row block of Table 3, restarts the stream.
  Every value is `a + b*rand` with round constants, for example `10 + 1*rand(10,1)` for the ash
  content at ratio 1:3.
- **What the paper says.** Table 2 is ash content that was "sampled and measured". Table 3 is
  features extracted from 50 froth images. The paper doesn't say that any values were simulated.
- **Four more cells are generated values plus a whole number.** In rows 44 and 50 of Table 3, A
  and C keep the generated decimals but are 400, 110, 80 and 21 higher. Table 8's "predicted" ash
  intervals for classes a and c (10–11, 8.5–10) are exactly the limits of two Table 2 recipes.

## Paper

Wenyan Cao, Ranfeng Wang, Minqiang Fan, Xiang Fu, Haoran Wang, Yulong Wang. "A new froth image
classification method based on the MRMR-SSGMM hybrid model for recognition of reagent dosage
condition in the coal flotation process." *Applied Intelligence* 52(1):732–752 (2022; online
10 May 2021). [doi:10.1007/s10489-021-02328-z](https://doi.org/10.1007/s10489-021-02328-z) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC8107202).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Tables

**Table 2**, "Ash content of clean coal under different reagent dosage ratios", has 10 values for
each of five collector/frother ratios (1:3, 2:3, 0.5:3, 1:4, 1:2). Section 5.1.1 says: "Each
experiment group was performed 10 times, and one froth image sample was collected each time.
Simultaneously, the ash content of clean coal at this time, corresponding to each froth image, was
sampled and measured, as shown in Table 2."

**Table 3**, "Comprehensive image feature set of coal flotation froth", has 50 rows: "We extracted
10 features, N, A, C, R, G, B, E, En, I, and Re, from the 50 froth images collected above, and
formed a subset of comprehensive features, including morphology, colour, and texture, as shown in
Table 3." The features are:
- morphology, "the number of bubbles, N; their area, A; and their circumference, C";
- colour, the R, G and B components;
- texture, "energy E, entropy En, moment of inertia I, and relevance Re".

The two tables feed the method. The ash contents are the class information, and "the extracted 10
froth image features were used as the comprehensive froth image feature set" for MRMR selection.
That selection keeps four features: "the best number of the froth image features finally selected
is 4, these features include: C, En, N, R".

The article has no data availability statement and doesn't call any of these values simulated.

## Finding

This MATLAB recipe reproduces both tables. Each block starts from a fresh stream. Table 3 has five
blocks of 10 rows (10 images per ratio; the paper doesn't say which block is which ratio).

```matlab
% Tables 2 and 3 of Cao et al., Applied Intelligence 52:732-752 (2022), from MATLAB's default stream.
% Every column and every 10-row block restarts the stream (Mersenne Twister, seed 5489).

% Table 2: ash content of clean coal, one column per dosage ratio (column 2:3 is not reproduced)
rng('default'); ash_13  = 10  + 1.0*rand(10,1);   % ratio 1:3
rng('default'); ash_053 = 8.5 + 1.5*rand(10,1);   % ratio 0.5:3
rng('default'); ash_14  = 15  + 3.0*rand(10,1);   % ratio 1:4
rng('default'); ash_12  = 6.9 + 1.4*rand(10,1);   % ratio 1:2
T2 = [ash_13 ash_053 ash_14 ash_12];

% Table 3: columns E, En, I, Re, R, G, B, A, C (N is not reproduced); five blocks of 10 rows
T3 = NaN(50, 9);

% Rows 1-10
rng('default'); U = rand(10,5);
B  = 91 + 12*U(:,1);     G = B - 1 + 0.5*U(:,2);   R = B - 2 + 2.3*U(:,3);
A  = 1180 - 106*U(:,1);  C = 168 - 10*U(:,1);
E  = 0.156 + 0.018*U(:,3);  Re = 0.41 + 0.02*U(:,3);
En = 2.30 + 0.06*U(:,3);    I  = 0.20 + 0.03*U(:,3);
T3(1:10,:) = [E En I Re R G B A C];

% Rows 11-20
rng('default'); U = rand(10,5);
B  = 86 + 6*U(:,1);      G = B - 1 + 0.2*U(:,2);   R = B - 2 + 0.3*U(:,3);
A  = 2000 - 300*U(:,1);  C = 330 - 62*U(:,1);
E  = 0.128 + 0.026*U(:,2);  Re = 0.38 + 0.04*U(:,2);
En = 2.40 + 0.06*U(:,4);    I  = 0.26 + 0.08*U(:,4);
T3(11:20,:) = [E En I Re R G B A C];

% Rows 21-30
rng('default'); U = rand(10,5);
B  = 109 + 12*U(:,1);    G = B - 1 + 0.5*U(:,2);   R = B - 2 + 1.2*U(:,3);
A  = 3000 - 900*U(:,1);  C = 264 - 44*U(:,1);
E  = 0.18 + 0.019*U(:,4);   Re = 0.426 + 0.022*U(:,4);
En = 2.25 + 0.04*U(:,2);    I  = 0.17 + 0.02*U(:,2);
T3(21:30,:) = [E En I Re R G B A C];

% Rows 31-40
rng('default'); U = rand(10,5);
B  = 88 - 8*U(:,1);      G = B - 1 + 0.2*U(:,2);   R = B - 2 + 0.6*U(:,3);
A  = 407 - 117*U(:,1);   C = 114 - 39*U(:,1);
E  = 0.09 + 0.025*U(:,1);   Re = 0.28 + 0.06*U(:,1);
En = 2.48 + 0.06*U(:,5);    I  = 0.40 + 0.21*U(:,5);
T3(31:40,:) = [E En I Re R G B A C];

% Rows 41-50 (En is not reproduced here; A and C in rows 44 and 50 are not reproduced)
rng('default'); U = rand(10,5);
B  = 116 + 15*U(:,1);    G = B - 1 + 0.6*U(:,2);   R = B - 2 + 2.0*U(:,3);
A  = 5000 - 850*U(:,1);  C = 500 - 125*U(:,1);
E  = 0.227 + 0.035*U(:,5);  Re = 0.456 + 0.032*U(:,5);
I  = 0.15 + 0.02*U(:,1);   En = NaN(10,1);
T3(41:50,:) = [E En I Re R G B A C];

fprintf('Table 2 (1:3, 0.5:3, 1:4, 1:2)\n');  fprintf('%.3f %.3f %.3f %.3f\n', T2');
fprintf('Table 3 (E, En, I, Re, R, G, B, A, C)\n');  fprintf('%.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f\n', T3');
```

- **Table 2.** Columns 1:3, 0.5:3, 1:4 and 1:2 are uniform over 10–11, 8.5–10, 15–18 and 6.9–8.3.
  They use the same 10 draws, so all four columns rise and fall together row by row. Column 2:3
  is not reproduced.
- **Table 3, colour.** B is uniform over a range of 6 to 15 units. G and R are the unrounded B,
  minus 1 or 2, plus a fraction of a second or third column of `U`.
- **Table 3, morphology.** A and C use the same draws as B, so C is an exact linear function of
  A in every block. N is not reproduced.
- **Table 3, texture.** E and Re always share one column of `U`, and En and I share another.
  Which columns they use changes from block to block.
- **Stream positions.** Every block uses only positions 0–49.

`python replay.py` (or `replay.m` in Octave) prints counts per block and ends with:

    476 of 476 claimed cells (40 in Table 2, 436 in Table 3) reproduced exactly as printed (3 decimals).

## Published vs generated values

Built from `compare.csv` (exact values for all 476 cells), printed as the paper prints them. A dash
marks a cell that is not reproduced.

**Table 2** (column 2:3 left out; not reproduced).

<table>
  <thead>
    <tr>
      <th rowspan="2">Row</th>
      <th colspan="2">1:3</th>
      <th colspan="2">0.5:3</th>
      <th colspan="2">1:4</th>
      <th colspan="2">1:2</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>10.815</td><td>10.815</td><td>9.722</td><td>9.722</td><td>17.444</td><td>17.444</td><td>8.041</td><td>8.041</td></tr>
    <tr><td>2</td><td>10.906</td><td>10.906</td><td>9.859</td><td>9.859</td><td>17.717</td><td>17.717</td><td>8.168</td><td>8.168</td></tr>
    <tr><td>3</td><td>10.127</td><td>10.127</td><td>8.69</td><td>8.69</td><td>15.381</td><td>15.381</td><td>7.078</td><td>7.078</td></tr>
    <tr><td>4</td><td>10.913</td><td>10.913</td><td>9.87</td><td>9.87</td><td>17.74</td><td>17.74</td><td>8.179</td><td>8.179</td></tr>
    <tr><td>5</td><td>10.632</td><td>10.632</td><td>9.449</td><td>9.449</td><td>16.897</td><td>16.897</td><td>7.785</td><td>7.785</td></tr>
    <tr><td>6</td><td>10.098</td><td>10.098</td><td>8.646</td><td>8.646</td><td>15.293</td><td>15.293</td><td>7.037</td><td>7.037</td></tr>
    <tr><td>7</td><td>10.278</td><td>10.278</td><td>8.918</td><td>8.918</td><td>15.835</td><td>15.835</td><td>7.29</td><td>7.29</td></tr>
    <tr><td>8</td><td>10.547</td><td>10.547</td><td>9.32</td><td>9.32</td><td>16.641</td><td>16.641</td><td>7.666</td><td>7.666</td></tr>
    <tr><td>9</td><td>10.958</td><td>10.958</td><td>9.936</td><td>9.936</td><td>17.873</td><td>17.873</td><td>8.241</td><td>8.241</td></tr>
    <tr><td>10</td><td>10.965</td><td>10.965</td><td>9.947</td><td>9.947</td><td>17.895</td><td>17.895</td><td>8.251</td><td>8.251</td></tr>
  </tbody>
</table>

**Table 3** (first and last row of each block, five of ten columns, plus row 44).

<table>
  <thead>
    <tr>
      <th rowspan="2">Row</th>
      <th colspan="2">E</th>
      <th colspan="2">En</th>
      <th colspan="2">B</th>
      <th colspan="2">A</th>
      <th colspan="2">C</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>0.168</td><td>0.168</td><td>2.339</td><td>2.339</td><td>100.777</td><td>100.777</td><td>1093.639</td><td>1093.639</td><td>159.853</td><td>159.853</td></tr>
    <tr><td>10</td><td>0.159</td><td>0.159</td><td>2.31</td><td>2.31</td><td>102.579</td><td>102.579</td><td>1077.722</td><td>1077.722</td><td>158.351</td><td>158.351</td></tr>
    <tr><td>11</td><td>0.132</td><td>0.132</td><td>2.442</td><td>2.442</td><td>90.888</td><td>90.888</td><td>1755.583</td><td>1755.583</td><td>279.487</td><td>279.487</td></tr>
    <tr><td>20</td><td>0.153</td><td>0.153</td><td>2.402</td><td>2.402</td><td>91.789</td><td>91.789</td><td>1710.533</td><td>1710.533</td><td>270.177</td><td>270.177</td></tr>
    <tr><td>21</td><td>0.193</td><td>0.193</td><td>2.256</td><td>2.256</td><td>118.777</td><td>118.777</td><td>2266.749</td><td>2266.749</td><td>228.152</td><td>228.152</td></tr>
    <tr><td>30</td><td>0.181</td><td>0.181</td><td>2.288</td><td>2.288</td><td>120.579</td><td>120.579</td><td>2131.6</td><td>2131.6</td><td>221.545</td><td>221.545</td></tr>
    <tr><td>31</td><td>0.11</td><td>0.11</td><td>2.506</td><td>2.506</td><td>81.482</td><td>81.482</td><td>311.677</td><td>311.677</td><td>82.226</td><td>82.226</td></tr>
    <tr><td>40</td><td>0.114</td><td>0.114</td><td>2.525</td><td>2.525</td><td>80.281</td><td>80.281</td><td>294.108</td><td>294.108</td><td>76.369</td><td>76.369</td></tr>
    <tr><td>41</td><td>0.242</td><td>0.242</td><td>2.219</td><td>–</td><td>128.221</td><td>128.221</td><td>4307.485</td><td>4307.485</td><td>398.16</td><td>398.16</td></tr>
    <tr><td>44</td><td>0.255</td><td>0.255</td><td>2.05</td><td>–</td><td>129.701</td><td>129.701</td><td>4623.631</td><td>–</td><td>465.828</td><td>–</td></tr>
    <tr><td>50</td><td>0.253</td><td>0.253</td><td>2.206</td><td>–</td><td>130.473</td><td>130.473</td><td>4289.845</td><td>–</td><td>400.389</td><td>–</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **R, G and B move together.** In every block, G − B lies between −1 and −0.4, and R − B
   between −2 and +0.15. B and G correlate at r ≥ 0.9993.
2. **Texture features in pairs.** Within each block, E and Re correlate at r ≥ 0.9976. En and I
   correlate at r ≥ 0.9989 in rows 1–40.
3. **Area and circumference.** In each block, C is a straight-line function of A within the
   printed rounding (largest residual 0.0005). Rows 44 and 50 are the only exceptions.
4. **Rows 44 and 50.** The published A is the recipe's value plus exactly 400.000 and 110.000.
   The published C is the recipe's value plus 80.000 and 21.000. The other six reproduced columns
   of these rows (E, I, Re, R, G, B) match the recipe exactly.
5. **N follows A.** In all five blocks, N never rises as A rises, rows 44 and 50 included. Leave
   those two rows out, and N never falls as `U(:,1)` rises.
6. **Table 8's "predicted" intervals.** Table 8 gives a "Predicted ash content of clean coal (%)"
   per class: a 10-11, b 11-14, c 8.5-10, d 14-18. Its footnote says "the empirical ash content is
   obtained when the froth image is obtained".
   - Classes a and c are exactly the limits of the recipes for 1:3 (10–11) and 0.5:3 (8.5–10).
   - Class d contains the 1:4 recipe's 15–18, and class b contains column 2:3 (11.243–13.856).
   - The paper doesn't state which ratio is which class; this pairing follows its froth descriptions.
7. **Column 2:3 tracks the same draws.** It correlates with column 1:3 (`10 + rand`) at
   r = 0.9803 (Spearman 0.8667), but no affine map reproduces it.

## Not explained

- **Table 2, column 2:3** (10 cells). No straight-line map of 10 consecutive draws from
  positions 0–2009 fits it: the best misses by 0.398, against 0.0005 needed. Adding a second
  column of `U` gets to 0.315.
- **Table 3, N** (50 whole numbers). A single run of draws fits no block, missing by 0.56–1.30
  against the 0.5 needed. Adding a second column of `U` fits rows 1–20 within 0.5, with unround
  constants, and still fails rows 21–50. Ten whole numbers are easy to fit with three free
  constants, so this is not counted as reproduced. N keeps A's rank order (item 5), so it may be
  derived from A or from the same draws.
- **Table 3, En in rows 41–50** (10 cells). The best single run of draws misses by 0.059, and the
  best pair of `U` columns by 0.110.
- **Table 3, A and C in rows 44 and 50** (4 cells). They equal the recipe plus whole numbers (item
  4). Why is unknown; one possibility is a later edit of the integer digits.
- An `rngdetect` screen of these columns against every indexed generator and seed found nothing
  (`screen/`).

## Open checks

- Recompute the MRMR ranking in Fig. 7 ("C>En> N > R > I > G > B > A > E >Re") and the
  classification results (Tables 4, 6, 7) from Tables 2 and 3.
- Look for an earlier version (the first author's PhD thesis, Taiyuan University of Technology);
  none was found openly.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## Technical notes

- MATLAB's `rand` in a fresh session (or after `rng('default')`) is MT19937 seeded with 5489. Its
  doubles equal NumPy's `RandomState(5489).random_sample()`. Octave loads the same state from
  `mt19937_seed5489_state.txt`.
- `rand(10,5)` fills column by column, so `U(:,k)` holds stream positions 10(k−1) to 10k−1.
- The constants in `replay.py` are the roundest that reproduce every printed digit; nearby values
  also work. The replay establishes the stream positions and the form of each map.
- The screen found 7 blocks (four Table 2 columns; B, C and A in rows 1–10, 11–20 and 21–30). The
  other 41 Table 3 column blocks came from fitting every column against positions 0–49.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column '1:3' | `np.random.seed(5489)`, then `10 + 1 * np.random.random_sample(10)` | `rng('default')`, then `10 + 1 * rand(10, 1)` | 0–9 | 10 of 10 |
| F1B2 | Table 2, column '0.5:3' | `np.random.seed(5489)`, then `8.5 + 1.5 * np.random.random_sample(10)` | `rng('default')`, then `8.5 + 1.5 * rand(10, 1)` | 0–9 | 10 of 10 |
| F1B3 | Table 2, column '1:4' | `np.random.seed(5489)`, then `15 + 3 * np.random.random_sample(10)` | `rng('default')`, then `15 + 3 * rand(10, 1)` | 0–9 | 10 of 10 |
| F1B4 | Table 2, column '1:2' | `np.random.seed(5489)`, then `6.9 + 1.4 * np.random.random_sample(10)` | `rng('default')`, then `6.9 + 1.4 * rand(10, 1)` | 0–9 | 10 of 10 |
| F2B1 | Table 3, column 'B' | `np.random.seed(5489)`, then `91 + 12 * np.random.random_sample(10)` | `rng('default')`, then `91 + 12 * rand(10, 1)` | 0–9 | 10 of 10 |
| F2B2 | Table 3, column 'A' | `np.random.seed(5489)`, then `3000 + -900 * np.random.random_sample(10)` | `rng('default')`, then `3000 + -900 * rand(10, 1)` | 0–9 | 10 of 10 |
| F2B3 | Table 3, column 'C' | `np.random.seed(5489)`, then `330 + -62 * np.random.random_sample(10)` | `rng('default')`, then `330 + -62 * rand(10, 1)` | 0–9 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table2.csv`, `table3.csv` | Tables 2 and 3 as printed |
| `replay.py` | regenerates and checks the 476 cells (NumPy); writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | patterns in the published values, and the searches behind "Not explained" |
| `compare.csv` | table, row, column, published, generated (exact), diff (published − generated) |
| `screen/` | `rngdetect` screen of the unreproduced columns (no hits) |
| `requirements.txt` | `numpy` |
| `sources/` | local reference material; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
