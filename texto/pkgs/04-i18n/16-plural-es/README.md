# 16-plural-es

## Propósito

Decidir, para una cantidad entera, si un sustantivo en español va en
singular o en plural. La salida numérica es un código: `0` para singular
y `1` para plural. Solo la cantidad `1` es singular; `0` y cualquier
cantidad mayor que `1` son plural (por ejemplo, «0 libros», «1 libro»,
«2 libros»).

Funciones puras (`u64`/`bool`): `codigo_plural`, `es_plural` y
`es_singular`.

## Ejemplo

```blood
codigo_plural(1) // 0 (singular: «1 libro»)
codigo_plural(0) // 1 (plural: «0 libros»)
codigo_plural(25) // 1 (plural: «25 libros»)
es_singular(1) // true
```

## Origen conceptual

Regla propia del español, escrita desde cero para este paquete. La idea
de separar la decisión de pluralización del texto mostrado es afín al
enfoque de internacionalización de la biblioteca estándar de Python
(`locale`/`gettext`), pero no se copió código de terceros: la regla y la
implementación son originales.

## Licencia

PSF-2.0 (Python Software Foundation License Version 2), verificada en la
fuente oficial de Python: https://docs.python.org/license.html

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.

Nota de ejemplo: las llamadas del ejemplo se entienden dentro del namespace del paquete; desde fuera se califican con la ruta del namespace.
