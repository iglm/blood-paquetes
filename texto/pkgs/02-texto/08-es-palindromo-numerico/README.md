# 08 — es-palíndromo-numérico

## Propósito

Decidir si la representación decimal de un `u64` se lee igual al derecho
y al revés, invirtiendo el número dígito a dígito (recursión pura) y
comparando. También expone `invertir_numerico`.

Limitación declarada: para valores cuyo número invertido no quepa en
`u64` el resultado puede desbordar; el uso previsto es con valores cuyo
reverso sí cabe.

## Ejemplo

| Entrada | `es_palindromo_numerico` |
|---|---|
| 0 | `true` |
| 121 | `true` |
| 1221 | `true` |
| 123 | `false` |
| 10 | `false` |

## Origen conceptual

Idea general de comparar una secuencia de texto consigo misma invertida,
en el espíritu del manejo de cadenas de la biblioteca estándar de Python
(módulo `string`); no hay una función equivalente directa que se esté
copiando, y aquí se trabaja solo con aritmética decimal.

## Licencia y originalidad

Código original escrito para este paquete; no se copió código de terceros.
El origen es solo conceptual (ver arriba).

La licencia de referencia de Python es PSF-2.0 (Python Software Foundation
License Version 2), verificada el 2026-12-29 en la fuente oficial
docs.python.org: la página de licencia indica que el software y la
documentación de Python están licenciados bajo el PSF License Agreement
(https://docs.python.org/release/3.12.2/license.html), y la documentación
oficial indica que la página está licenciada bajo la Python Software
Foundation License Version 2 (https://docs.python.org/3.12/howto/index.html).

Blood no está instalado en este entorno: no se afirma compilación ni
ejecución de los tests; los `assert` quedan como especificación verificable
cuando haya toolchain.

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.
