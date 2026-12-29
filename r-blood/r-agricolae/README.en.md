# r_agricolae — agricolae in Blood

Field-trial statistics reimplemented from scratch with public formulas.
**License:** agricolae is GPL; zero code copied, only public ideas and
formulas.

Functions: completely randomized design, randomized complete blocks
(two-factor ANOVA without interaction), basic Latin square, LSD, Tukey HSD,
Duncan with critical ranges as documented parameters, coefficient of
variation, standard error, means, trapezoidal AUDPC, incidence, severity
and disease index. **SNK:** documented as a concept without inventing its
table; implemented once the official table is passed as a parameter.

Generic coffee-trial example hand-computed in lib_tests.blood: total SS 60,
treatment SS 56, error SS 4, F 42.

Status: not compiled on Muse 10's machine; Muse 1 cold-compiles with
blood test on Blood 0.0.26.
