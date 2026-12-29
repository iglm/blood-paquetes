# 17-formato-cop-grupos

## Propósito

Calcular cuántos grupos de miles (bloques de tres dígitos) tiene un monto
entero en pesos colombianos (COP) al escribirlo con separador de miles,
y cuántos separadores lleva. No construye la cadena: entrega los conteos
para que quien formatea reserve espacio o valide el ancho.

Funciones puras (`u64`/`bool`): `grupos_de_miles`, `separadores` y
`necesita_separador`. El monto `0` cuenta como un grupo.

## Ejemplo

```blood
grupos_de_miles(999) // 1 («999»)
grupos_de_miles(1000) // 2 («1.000»)
grupos_de_miles(1234567) // 3 («1.234.567»)
separadores(1234567) // 2
necesita_separador(500) // false
```

## Origen conceptual

Inspirado conceptualmente en el agrupamiento de dígitos por configuración
regional de la biblioteca estándar de Python (`locale`), aplicado a la
convención colombiana de grupos de tres dígitos. No se copió código de
terceros: los umbrales y la implementación son originales.

## Licencia

PSF-2.0 (Python Software Foundation License Version 2), verificada en la
fuente oficial de Python: https://docs.python.org/license.html

## Licencia propia

Código original de este paquete: MIT. La licencia PSF-2.0 citada arriba es la del origen conceptual Python, verificada en fuente oficial; no se copió código de Python. En el paquete ISBN no hay licencia de terceros que citar: el algoritmo es público y la fuente oficial citada es el manual ISBN.

Nota de ejemplo: las llamadas del ejemplo se entienden dentro del namespace del paquete; desde fuera se califican con la ruta del namespace.
