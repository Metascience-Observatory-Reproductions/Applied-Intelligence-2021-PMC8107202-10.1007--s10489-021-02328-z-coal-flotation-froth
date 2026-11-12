% Regenerate Tables 2 and 3 of PMC8107202 (Applied Intelligence 52:732-752, 2022).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same state is loaded from
% mt19937_seed5489_state.txt; the first two draws are then 0.8147 and 0.9058.
% Every block restarts the stream. Values are compared at the printed 3 decimals.

is_octave = exist('OCTAVE_VERSION', 'builtin') > 0;
if is_octave, S = load('mt19937_seed5489_state.txt'); end

T2 = dlmread('table2.csv', ',', 1, 0);   % row, 1:3, 2:3, 0.5:3, 1:4, 1:2
T3 = dlmread('table3.csv', ',', 1, 0);   % row, E, En, I, Re, R, G, B, N, A, C
same = @(g, p) round(1000*g) == round(1000*p);
ok = 0; n = 0;

% --- Table 2: ash content of clean coal; one column per dosage ratio ('2:3' not reproduced)
t2 = {'1:3', 2, 10, 1; '0.5:3', 4, 8.5, 1.5; '1:4', 5, 15, 3; '1:2', 6, 6.9, 1.4};
for j = 1:size(t2, 1)
  if is_octave, rand('state', S); else, rng('default'); end
  u = rand(10, 1);
  ash = t2{j,3} + t2{j,4}*u;
  k = same(ash, T2(:, t2{j,2}));
  fprintf('Table 2 %-5s %5.1f + %3.1f*rand(10,1): %d of 10\n', t2{j,1}, t2{j,3}, t2{j,4}, nnz(k));
  ok = ok + nnz(k); n = n + 10;
end

% --- Table 3: five blocks of 10 froth images; per block U = rand(10,5) from a fresh stream
% columns of T3: E=2 En=3 I=4 Re=5 R=6 G=7 B=8 N=9 A=10 C=11
P = struct();
P(1).B=[91 12];  P(1).G=0.5; P(1).R=2.3; P(1).A=[1180 -106]; P(1).C=[168 -10];
P(1).E={3,0.156,0.018}; P(1).En={3,2.30,0.06}; P(1).I={3,0.20,0.03}; P(1).Re={3,0.41,0.02};
P(2).B=[86 6];   P(2).G=0.2; P(2).R=0.3; P(2).A=[2000 -300]; P(2).C=[330 -62];
P(2).E={2,0.128,0.026}; P(2).Re={2,0.38,0.04}; P(2).En={4,2.40,0.06}; P(2).I={4,0.26,0.08};
P(3).B=[109 12]; P(3).G=0.5; P(3).R=1.2; P(3).A=[3000 -900]; P(3).C=[264 -44];
P(3).E={4,0.18,0.019}; P(3).Re={4,0.426,0.022}; P(3).En={2,2.25,0.04}; P(3).I={2,0.17,0.02};
P(4).B=[88 -8];  P(4).G=0.2; P(4).R=0.6; P(4).A=[407 -117]; P(4).C=[114 -39];
P(4).E={1,0.09,0.025}; P(4).Re={1,0.28,0.06}; P(4).En={5,2.48,0.06}; P(4).I={5,0.40,0.21};
P(5).B=[116 15]; P(5).G=0.6; P(5).R=2.0; P(5).A=[5000 -850]; P(5).C=[500 -125];
P(5).E={5,0.227,0.035}; P(5).Re={5,0.456,0.032}; P(5).En={}; P(5).I={1,0.15,0.02};
names = {'E','En','I','Re'}; tcol = [2 3 4 5];
for b = 1:5
  if is_octave, rand('state', S); else, rng('default'); end
  U = rand(10, 5);
  r = (b-1)*10 + (1:10);
  B = P(b).B(1) + P(b).B(2)*U(:,1);
  G = B - 1 + P(b).G*U(:,2);
  R = B - 2 + P(b).R*U(:,3);
  A = P(b).A(1) + P(b).A(2)*U(:,1);
  C = P(b).C(1) + P(b).C(2)*U(:,1);
  keep = true(10, 1);
  if b == 5, keep([4 10]) = false; end     % rows 44 and 50 of A and C: not reproduced
  k = [same(B, T3(r,8)); same(G, T3(r,7)); same(R, T3(r,6))];
  kA = same(A, T3(r,10)) & keep; kC = same(C, T3(r,11)) & keep;
  ok = ok + nnz(k) + nnz(kA) + nnz(kC); n = n + 30 + 2*nnz(keep);
  nt = 0; kt = 0;
  for j = 1:4
    p = P(b).(names{j});
    if isempty(p), continue; end
    v = p{2} + p{3}*U(:, p{1});
    kt = kt + nnz(same(v, T3(r, tcol(j)))); nt = nt + 10;
  end
  ok = ok + kt; n = n + nt;
  fprintf('Table 3 rows %2d-%2d: R,G,B %d of 30, A,C %d of %d, texture %d of %d\n', ...
          r(1), r(end), nnz(k), nnz(kA) + nnz(kC), 2*nnz(keep), kt, nt);
end
fprintf('\n%d of %d claimed cells reproduced exactly as printed (3 decimals) in MATLAB/Octave.\n', ok, n);
