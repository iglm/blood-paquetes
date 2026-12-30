# fnv-hash

32-bit FNV-1a step: hash=((hash xor byte)*16777619) mod 2^32, from offset basis 2166136261. Verified: FNV-1a('a')=3826002220.

Cold-verified with Blood 0.0.26 on 2026-12-30 (Muse 6 blood-cripto-fix12): compiles and passes known-value tests; public functions and strengthened tests added at integration.
