# 19-regalias

## Propósito

Calcular las regalías de un libro en centavos enteros: `precio * porcentaje * ejemplares / 100`, con división entera que trunca el resto de centavo, y las regalías por ejemplar. Un porcentaje mayor que 100 se limita a 100. Dominio seguro: el producto `precio * porcentaje * ejemplares` debe caber en `u64` (por ejemplo, precio hasta 10^7 centavos y hasta 10^6 ejemplares). El total se calcula sobre el producto completo, así que puede diferir en algún centavo de multiplicar el valor por ejemplar ya truncado.

## Funciones

- `regalias_por_ejemplar(precio_centavos, porcentaje) -> u64`: `precio * porcentaje / 100`, en centavos.
- `regalias_totales(precio_centavos, porcentaje, ejemplares) -> u64`: `precio * porcentaje * ejemplares / 100`, en centavos.
- `ejemplares_para_meta(precio_centavos, porcentaje, meta_centavos) -> u64`: ejemplares necesarios para alcanzar la meta, redondeando hacia arriba; 0 si por ejemplar no se gana nada.

Todas las funciones son puras y trabajan solo con `u64` y `bool`. Las
divisiones están protegidas contra divisor cero y las restas saturan en
`0`, de modo que ningún caso borde produce underflow.

## Ejemplo

```blood
lib19_regalias.regalias_por_ejemplar(2000, 10) // 200 centavos
lib19_regalias.regalias_totales(2000, 10, 500) // 100000 centavos
lib19_regalias.ejemplares_para_meta(2000, 10, 1001) // 6
```

## Origen conceptual

Inspirado conceptualmente en la aritmética decimal exacta para dinero de la biblioteca estándar de Python (`decimal`), llevada a centavos enteros con truncamiento declarado. No se copió código de terceros: la implementación en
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
