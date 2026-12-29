# 07 — a-minúscula-ascii

## Propósito

Convertir el código ASCII de una letra mayúscula (65–90) al de su
minúscula sumando 32; cualquier otro código se devuelve sin cambio.
Funciones puras sobre `u64`/`bool`. Solo cubre ASCII, no Unicode.

## Ejemplo

| Entrada | Carácter | `a_minuscula_ascii` | Carácter resultante |
|---|---|---|---|
| 65 | `A` | 97 | `a` |
| 90 | `Z` | 122 | `z` |
| 97 | `a` | 97 | `a` |
| 48 | `0` | 48 | `0` |

## Origen conceptual

Concepto tomado de la biblioteca estándar de Python, módulo `string`
(alfabetos ASCII en mayúscula/minúscula) y de la idea general de pasar a
minúsculas. No se reproduce su implementación.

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
