# r_emmeans — estimated marginal means in Blood

Estimated marginal means for field trials, reimplemented from scratch with
public formulas. **License:** emmeans and agricolae are GPL; zero code
copied.

14 real functions: treatment mean, marginal means adjusted over 2 and 3
blocks, standard error of the mean, difference between means, standard
error of the difference, lower and upper interval bounds with tabulated t
as a documented parameter, simple linear contrast, contrast standard
error, t statistic, letter grouping with LSD as a parameter, grand mean
and treatment effect.

Hand-computed known values (generic coffee trial, 3 treatments, 3
blocks): marginals T1 11, T2 15, T3 9; grand mean 11.67; T2-T1 difference
4; T2 versus average of T1 and T3 contrast 5; with MSE 0.6667 and n 3 the
standard error is 0.4714.

Status: cold-compiled and verified with Blood 0.0.26 on 2026-12-30
(blood test: 1 test, 17 assertions against hand-computed values, all 14
functions covered). Mechanical fixes on integration: house package.blood
format, raiz() replaced by std.f64.sqrt, public functions and quoted
test names.
