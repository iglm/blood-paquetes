# fisher-yates-indice

Fisher-Yates index: j=floor(i*random) with random in [0,1) and i remaining positions; j lands in [0,i-1]. Honest subset: computes the index, does not shuffle the vector.

Cold-verified with Blood 0.0.26 on 2026-12-30 (Muse 6 blood-cripto-fix12): compiles and passes known-value tests; public functions and strengthened tests added at integration.
