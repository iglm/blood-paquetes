# 16-pagina-en-rango

## Propósito

Decidir si una página de un libro cae dentro de un rango inclusivo `[inicio, fin]` (por ejemplo, el rango de páginas de un capítulo o de una cita) y contar las páginas de ese rango. Las páginas se numeran desde 1: un rango con `inicio` igual a 0 o mayor que `fin` es inválido y las funciones devuelven `false` o `0`.

## Funciones

- `en_rango(pagina, inicio, fin) -> bool`: verdadero si la página está dentro del rango inclusivo.
- `paginas_en_rango(inicio, fin) -> u64`: cantidad de páginas del rango, `fin - inicio + 1`.
- `posicion_en_rango(pagina, inicio, fin) -> u64`: posición de la página dentro del rango contando desde 1, o 0 si está fuera.
- `paginas_restantes(pagina, inicio, fin) -> u64`: páginas desde la página hasta el fin del rango, o 0 si está fuera.

Todas las funciones son puras y trabajan solo con `u64` y `bool`. Las
divisiones están protegidas contra divisor cero y las restas saturan en
`0`, de modo que ningún caso borde produce underflow.

## Ejemplo

```blood
lib16_pagina_en_rango.en_rango(15, 10, 20) // true
lib16_pagina_en_rango.paginas_en_rango(10, 20) // 11
lib16_pagina_en_rango.posicion_en_rango(15, 10, 20) // 6
```

## Origen conceptual

Inspirado conceptualmente en el tratamiento de intervalos y conteos de la biblioteca estándar de Python (`statistics`), llevado a aritmética entera exacta sobre rangos inclusivos de páginas. No se copió código de terceros: la implementación en
aritmética entera es original de este paquete.

## Licencia

Origen conceptual: biblioteca estándar de Python, bajo la licencia PSF
(Python Software Foundation License), verificada en la fuente oficial:
https://docs.python.org/release/3.12.0/license.html

Licencia propia de este paquete: MIT.

## Verificación

Los casos del bloque de pruebas se verificaron con un espejo en Python
de la misma semántica. El compilador `blood` no está instalado en este
entorno, así que la compilación y la ejecución de las pruebas en Blood
quedan [por verificar].

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
