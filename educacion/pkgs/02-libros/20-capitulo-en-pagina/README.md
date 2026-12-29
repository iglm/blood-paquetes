# 20-capitulo-en-pagina

## Propósito

Estimar a qué capítulo pertenece una página suponiendo capítulos uniformes de un número fijo de páginas, con el capítulo 1 empezando en la página 1, y obtener la página de inicio de un capítulo. Una página, un capítulo o un tamaño de capítulo en cero devuelven 0, con la división siempre protegida contra divisor cero.

## Funciones

- `capitulo_en_pagina(pagina, paginas_por_capitulo) -> u64`: `(pagina - 1) / paginas_por_capitulo + 1`.
- `pagina_inicio_capitulo(capitulo, paginas_por_capitulo) -> u64`: `(capitulo - 1) * paginas_por_capitulo + 1`.
- `pagina_fin_capitulo(capitulo, paginas_por_capitulo) -> u64`: última página del capítulo.
- `posicion_en_capitulo(pagina, paginas_por_capitulo) -> u64`: posición de la página dentro de su capítulo, desde 1.
- `total_capitulos(total_paginas, paginas_por_capitulo) -> u64`: capítulos estimados del libro, redondeando hacia arriba.

Todas las funciones son puras y trabajan solo con `u64` y `bool`. Las
divisiones están protegidas contra divisor cero y las restas saturan en
`0`, de modo que ningún caso borde produce underflow.

## Ejemplo

```blood
lib20_capitulo_en_pagina.capitulo_en_pagina(21, 20) // 2
lib20_capitulo_en_pagina.pagina_inicio_capitulo(3, 20) // 41
lib20_capitulo_en_pagina.total_capitulos(395, 20) // 20
```

## Origen conceptual

Inspirado conceptualmente en la estimación por promedios de la biblioteca estándar de Python (`statistics`), aplicada a repartir las páginas de un libro en capítulos uniformes. No se copió código de terceros: la implementación en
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
