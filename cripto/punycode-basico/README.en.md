# punycode-basico

Real RFC 3492 punycode for one label, without the IDNA `xn--` prefix:
`codificar("bücher")` is `"bcher-kva"` and `codificar("mañana")` is
`"maana-pta"`. An all-ASCII label gets a trailing hyphen per the RFC
(`"abc"` gives `"abc-"`). Muse 6 supplied delta and ASCII detection;
the house completed the algorithm on 2026-12-30. Cold-verified with
Blood 0.0.26.
