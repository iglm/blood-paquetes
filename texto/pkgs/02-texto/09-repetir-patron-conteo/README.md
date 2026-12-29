# 09 — repetir-patrón-conteo (longitud resultante)

## Propósito

Calcular, sin construir texto, la longitud resultante de repetir un
patrón: `longitud_patron * repeticiones`, la variante con separador entre
repeticiones (sin separador tras la última) y cuántas repeticiones hacen
falta para alcanzar una longitud objetivo. Funciones puras sobre `u64`.

Limitación declarada: el producto debe caber en `u64`.

## Ejemplo

| Llamada | Resultado |
|---|---|
| `longitud_repetida(3, 4)` | 12 |
| `longitud_repetida(5, 0)` | 0 |
| `longitud_repetida_con_separador(3, 4, 1)` | 15 |
| `repeticiones_para_alcanzar(3, 10)` | 4 |

## Origen conceptual

Concepto de repetición de cadenas y de ajuste a un ancho, presente en la
biblioteca estándar de Python (`string`/`textwrap` como referencia
conceptual de trabajo con texto y anchos). No se reproduce su
implementación: aquí solo hay aritmética de longitudes.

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
