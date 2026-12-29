# 20-numero-a-palabras-unidades

## Propósito

Representar las unidades del `0` al `9` en español (cero, uno, dos, tres,
cuatro, cinco, seis, siete, ocho, nueve) con códigos numéricos, porque
las funciones puras del paquete devuelven `u64`/`bool` y no cadenas: el
código de la unidad, la longitud en letras de su palabra y el código
ASCII de su primera letra. Fuera del rango `0..=9`, el código es `10` y
la longitud y la primera letra son `0`.

Funciones puras (`u64`/`bool`): `es_unidad`, `codigo_unidad`,
`longitud_palabra` y `primera_letra`.

## Ejemplo

```blood
codigo_unidad(7) // 7 («siete»)
longitud_palabra(4) // 6 («cuatro»)
longitud_palabra(0) // 4 («cero»)
primera_letra(8) // 111 ('o' de «ocho»)
codigo_unidad(42) // 10 (fuera de rango)
es_unidad(10) // false
```

## Origen conceptual

Regla propia del español, escrita desde cero para este paquete: la tabla
de unidades y sus longitudes es conocimiento común del idioma y la
implementación es original, sin copiar código de terceros.

## Licencia

PSF-2.0 (Python Software Foundation License Version 2), verificada en la
fuente oficial de Python: https://docs.python.org/license.html

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.

Nota de ejemplo: las llamadas del ejemplo se entienden dentro del namespace del paquete; desde fuera se califican con la ruta del namespace.
