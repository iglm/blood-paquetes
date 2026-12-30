# adler-suma

Adler-32 components over an aggregated sum: a=(1+sum) mod 65521, b=(b+a) mod 65521, value=b*65536+a. Honest subset: does not iterate bytes; the caller aggregates the sum and accumulates b per step.

Cold-verified with Blood 0.0.26 on 2026-12-30 (Muse 6 blood-cripto-fix12): compiles and passes known-value tests; public functions and strengthened tests added at integration.
