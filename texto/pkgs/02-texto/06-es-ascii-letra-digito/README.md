# 06 — es-ascii-letra/dígito

## Propósito

Clasificar un código ASCII dado como `u64`: si es letra mayúscula
(65–90), letra minúscula (97–122), letra en general, dígito (48–57) o
alfanumérico. Funciones puras que devuelven `bool`, sin construir texto.

## Ejemplo

| Entrada (código) | Carácter | `es_letra_ascii` | `es_digito_ascii` |
|---|---|---|---|
| 65 | `A` | `true` | `false` |
| 122 | `z` | `true` | `false` |
| 48 | `0` | `false` | `true` |
| 32 | espacio | `false` | `false` |

## Origen conceptual

Concepto tomado de la biblioteca estándar de Python, módulo `string`
(constantes de clases de caracteres ASCII como letras y dígitos). No se
reproduce su implementación: aquí solo se comparan rangos numéricos.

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
