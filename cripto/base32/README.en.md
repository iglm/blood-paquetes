# base32

Real RFC 4648 base32 encoding over text: `codificar("f")` is
`"MY======"` and `codificar("foobar")` is `"MZXW6YTBOI======"`, padded
with `=` to a multiple of 8. Muse 6 supplied the alphabet and symbol
index; the house completed string encoding on 2026-12-30 because the
delivery only returned the index. Cold-verified with Blood 0.0.26,
tests that call the functions.
