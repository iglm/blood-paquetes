# 10 — truncar-longitud (mínimo)

## Propósito

Calcular la longitud que queda tras truncar a un máximo: el mínimo entre
la longitud original y el máximo. Incluye si hace falta truncar, si cabe
en el límite y cuántos caracteres se recortan. Funciones puras sobre
`u64`/`bool`, sin construir texto ni añadir elipsis.

## Ejemplo

| Llamada | Resultado |
|---|---|
| `longitud_truncada(10, 4)` | 4 |
| `longitud_truncada(3, 4)` | 3 |
| `longitud_truncada(4, 4)` | 4 |
| `caracteres_recortados(10, 4)` | 6 |

## Origen conceptual

Concepto de acortar texto a un ancho máximo, presente en la biblioteca
estándar de Python, módulo `textwrap`. No se reproduce su implementación
ni su tratamiento de elipsis: aquí solo se calcula la longitud mínima.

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
