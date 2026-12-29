# 18-precio-descuento

## Propósito

Calcular el precio final de un libro, en centavos enteros, tras un descuento porcentual entero, redondeando el ahorro al centavo más cercano con la mitad hacia arriba. Un porcentaje mayor que 100 se limita a 100. Dominio seguro: precio hasta 10^16 centavos, para que `precio * porcentaje` no desborde `u64`.

## Funciones

- `es_descuento_valido(porcentaje) -> bool`: verdadero si el porcentaje está entre 0 y 100.
- `ahorro(precio_centavos, porcentaje) -> u64`: `(precio * porcentaje + 50) / 100`, en centavos.
- `precio_con_descuento(precio_centavos, porcentaje) -> u64`: precio menos el ahorro, saturando en 0.

Todas las funciones son puras y trabajan solo con `u64` y `bool`. Las
divisiones están protegidas contra divisor cero y las restas saturan en
`0`, de modo que ningún caso borde produce underflow.

## Ejemplo

```blood
lib18_precio_descuento.precio_con_descuento(10000, 10) // 9000 centavos
lib18_precio_descuento.ahorro(1050, 5) // 53 centavos (52,5 redondea hacia arriba)
lib18_precio_descuento.es_descuento_valido(10) // true
```

## Origen conceptual

Inspirado conceptualmente en el redondeo decimal controlado de la biblioteca estándar de Python (`decimal`), llevado a aritmética entera exacta en centavos. No se copió código de terceros: la implementación en
aritmética entera es original de este paquete.

## Licencia

Origen conceptual: biblioteca estándar de Python, bajo la licencia PSF
(Python Software Foundation License), verificada en la fuente oficial:
https://docs.python.org/release/3.12.0/license.html

Licencia propia de este paquete: MIT.

## Verificación

Los casos del bloque de pruebas se verificaron con un espejo en Python
de la misma semántica. El compilador `blood` no está instalado en este
entorno, así que la compilación y la ejecución de las pruebas en Blood
quedan [por verificar].
