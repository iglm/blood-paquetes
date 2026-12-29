# 18-doi-valido-prefijo-numerico

## Propósito

Validar la parte numérica del prefijo de un DOI: el directorio debe ser
`10` y el código de registrante debe estar en el rango admitido por este
paquete, de `1000` a `99999` (cuatro o cinco dígitos). No valida el
sufijo del DOI ni que el registrante exista en un registro real; es una
comprobación de forma previa, barata y pura.

Funciones puras (`u64`/`bool`): `registrante_en_rango`, `prefijo_valido`
y `codigo_prefijo` (`0` válido, `1` directorio distinto de `10`,
`2` registrante fuera de rango).

## Ejemplo

```blood
prefijo_valido(10, 5281) // true (prefijo «10.5281»)
prefijo_valido(10, 999) // false (registrante bajo el rango)
prefijo_valido(11, 5281) // false (directorio distinto de 10)
codigo_prefijo(10, 42) // 2
```

## Origen conceptual

Regla propia y simplificada, escrita desde cero: el rango de cuatro o
cinco dígitos es la convención de este paquete para la comprobación de
forma, no una copia de código ni de tablas de terceros.

## Licencia

PSF-2.0 (Python Software Foundation License Version 2), verificada en la
fuente oficial de Python: https://docs.python.org/license.html

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.

Nota de ejemplo: las llamadas del ejemplo se entienden dentro del namespace del paquete; desde fuera se califican con la ruta del namespace.
