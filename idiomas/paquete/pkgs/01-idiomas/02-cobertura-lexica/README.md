# Cobertura léxica (`idi02_cobertura_lexica`)

## Propósito

Mide qué porcentaje de las palabras de un texto ya conoce quien estudia un idioma, cuántas palabras conocidas hacen falta para alcanzar una cobertura meta y cuántas faltan por aprender para llegar a esa meta. El porcentaje trunca hacia abajo; la cantidad necesaria para la meta redondea hacia arriba, porque con una palabra menos la cobertura quedaría por debajo de la meta. Un total en cero, más conocidas que el total, una meta fuera de 1 a 100 o cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando no se conoce ninguna palabra o la meta ya está alcanzada.

## Funciones

- `cobertura_porcentaje(conocidas: u64, total: u64) -> u64`: Porcentaje de cobertura, truncado; 0 fuera del dominio seguro.
- `conocidas_para_cobertura(total: u64, meta_porcentaje: u64) -> u64`: Palabras conocidas necesarias para la cobertura meta, redondeado hacia arriba; 0 fuera del dominio seguro.
- `palabras_por_aprender(conocidas: u64, total: u64, meta_porcentaje: u64) -> u64`: Palabras que faltan para la meta; 0 si ya se alcanzó o fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi02_cobertura_lexica.cobertura_porcentaje(950, 1000)  // 95
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Total de 1 a 1000000 palabras, conocidas de 0 hasta el total y meta de 1 a 100 por ciento. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 1000000 por 100.
