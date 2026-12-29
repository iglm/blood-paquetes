# 19-porcentaje-redondeo

## Propósito

Calcular el porcentaje entero de una parte sobre un total, redondeado al
entero más cercano con la mitad hacia arriba, usando solo aritmética
entera (sin flotantes). Un total de `0` devuelve `0`. Dominio seguro:
totales hasta 10^17, para que el resto multiplicado por cien no desborde
`u64`.

Funciones puras (`u64`/`bool`): `porcentaje`, `alcanza` y
`porcentaje_truncado` (sin redondear, para contrastar).

## Ejemplo

```blood
porcentaje(1, 4) // 25
porcentaje(1, 3) // 33
porcentaje(2, 3) // 67
porcentaje(1, 8) // 13 (12,5 redondea hacia arriba)
porcentaje(5, 0) // 0
alcanza(3, 4, 75) // true
```

## Origen conceptual

Inspirado conceptualmente en el redondeo decimal controlado de la
biblioteca estándar de Python (`decimal`), llevado a aritmética entera
exacta. No se copió código de terceros: la descomposición en cociente y
resto y la implementación son originales.

## Licencia

PSF-2.0 (Python Software Foundation License Version 2), verificada en la
fuente oficial de Python: https://docs.python.org/license.html

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.

Nota de ejemplo: las llamadas del ejemplo se entienden dentro del namespace del paquete; desde fuera se califican con la ruta del namespace.
