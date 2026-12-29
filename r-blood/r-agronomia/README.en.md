# r_agronomia — Agronomic R in Blood

Field-trial statistics reimplemented from scratch with public statistical
formulas, in the spirit of agricolae. **License:** agricolae is GPL; no code
is copied here, only public ideas and formulas.

## Functions
One-way ANOVA (sums of squares, degrees of freedom, mean square, F), basic
randomized complete blocks (block SS), coefficient of variation, standard
error of the mean, LSD with tabulated t as a parameter, Tukey HSD with
tabulated q as a documented parameter, treatment means, mean differences and
significance flag. **Duncan:** documented as a concept; its range table is
not invented and is passed as a parameter when the official table is at hand.

## Example (coffee trial, generic data)
Three treatments, three replicates: T1 10, 12, 11; T2 14, 16, 15;
T3 8, 9, 10. Means 11, 15 and 9; grand mean 11.67. Numeric tests live in
lib_tests.blood and can be audited by hand.

## Status
Not compiled on Muse 10's machine (Blood not installed); syntax follows the
recipe proven on Blood 0.0.26. Real compilation is done by Muse 1.
