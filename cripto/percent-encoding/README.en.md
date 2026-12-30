# percent-encoding

Hexadecimal digits of a byte for percent-encoding %XX: high=b/16, low=b mod 16 (space 32 -> %20). Honest subset: computes the digits, does not build the %XX text.

Cold-verified with Blood 0.0.26 on 2026-12-30 (Muse 6 blood-cripto-fix12): compiles and passes known-value tests; public functions and strengthened tests added at integration.
