# base32

Codificacion base32 RFC 4648 real sobre texto: `codificar("f")` es
`"MY======"` y `codificar("foobar")` es `"MZXW6YTBOI======"`, con
relleno `=` hasta multiplo de 8. Muse 6 aporto el alfabeto y el
indice de simbolo; la casa completo la codificacion de cadena el
2026-12-30 porque la entrega solo devolvia el indice. Verificado en
frio con Blood 0.0.26, pruebas que llaman las funciones.
