# punycode-basico

Punycode RFC 3492 real de una etiqueta, sin prefijo `xn--` de IDNA:
`codificar("bücher")` es `"bcher-kva"` y `codificar("mañana")` es
`"maana-pta"`. Una etiqueta solo ASCII lleva guion final segun el RFC
(`"abc"` da `"abc-"`). Muse 6 aporto delta y deteccion ASCII; la casa
completo el algoritmo el 2026-12-30. Verificado en frio Blood 0.0.26.
