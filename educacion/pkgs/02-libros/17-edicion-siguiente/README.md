# 17-edicion-siguiente

## Propósito

Representar la edición de un libro como una versión mayor.menor empaquetada en un solo `u64` (`mayor * 100 + menor`, con el menor entre 0 y 99; un menor mayor se limita a 99) y calcular la edición siguiente, mayor o menor. Dominio seguro: mayor hasta 10^16, para que el empaquetado no desborde `u64`.

## Funciones

- `empaquetar(mayor, menor) -> u64`: `mayor * 100 + menor`, con el menor limitado a 99.
- `siguiente_menor(mayor, menor) -> u64`: edición siguiente menor empaquetada; 2.99 pasa a 3.0.
- `siguiente_mayor(mayor, menor) -> u64`: edición siguiente mayor empaquetada; 2.3 pasa a 3.0.
- `mayor_de(empaquetada) -> u64` y `menor_de(empaquetada) -> u64`: las dos partes de una edición empaquetada.
- `es_mayor(a_mayor, a_menor, b_mayor, b_menor) -> bool`: verdadero si la primera edición es mayor que la segunda.

Todas las funciones son puras y trabajan solo con `u64` y `bool`. Las
divisiones están protegidas contra divisor cero y las restas saturan en
`0`, de modo que ningún caso borde produce underflow.

## Ejemplo

```blood
lib17_edicion_siguiente.empaquetar(2, 3) // 203
lib17_edicion_siguiente.siguiente_menor(2, 99) // 300, es decir 3.0
lib17_edicion_siguiente.es_mayor(2, 0, 1, 99) // true
```

## Origen conceptual

Inspirado conceptualmente en la representación decimal exacta de la biblioteca estándar de Python (`decimal`), aplicada aquí a empaquetar una versión mayor.menor en un entero comparable. No se copió código de terceros: la implementación en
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
