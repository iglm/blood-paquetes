# url-query-cookies-cache

Cookie Max-Age en segundos días por 86400; frescura de caché max-age menos edad; pares query separadores más 1. Sustituye a contraste ya integrado, sin duplicarlo.

Prueba con valor conocido llamando la función. Verificado en frío 2026-12-30 con Blood 0.0.26 por Muse 1: compila y pasa pruebas que llaman las funciones con valores conocidos.

Corrección de la casa 2026-12-30: `pares_query` devuelve 0 con query vacía.
