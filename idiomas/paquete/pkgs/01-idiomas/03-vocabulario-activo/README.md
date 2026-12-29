# Vocabulario activo (`idi03_vocabulario_activo`)

## Propósito

Relaciona el vocabulario pasivo de quien estudia un idioma (palabras que reconoce al leer o escuchar) con su vocabulario activo (palabras que puede producir), según el porcentaje del pasivo que está activo. El activo calculado trunca hacia abajo; el pasivo necesario para una meta de activo redondea hacia arriba, porque con una palabra menos no se alcanzaría la meta. Un porcentaje mayor que 100, un activo mayor que el pasivo, un pasivo en cero al pedir el porcentaje o cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando el porcentaje activo es 0 o la meta de activo es 0.

## Funciones

- `vocabulario_activo(pasivo: u64, porcentaje_activo: u64) -> u64`: Palabras activas que corresponden a ese pasivo y porcentaje, truncado; 0 fuera del dominio seguro.
- `pasivo_necesario(activo_meta: u64, porcentaje_activo: u64) -> u64`: Vocabulario pasivo necesario para la meta de activo, redondeado hacia arriba; 0 fuera del dominio seguro.
- `porcentaje_activo(activo: u64, pasivo: u64) -> u64`: Porcentaje del pasivo que está activo, truncado; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi03_vocabulario_activo.vocabulario_activo(10000, 60)  // 6000
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Vocabulario pasivo y meta de activo de 0 a 1000000 palabras, activo de 0 hasta el pasivo, porcentaje activo de 0 a 100 para calcular el activo y de 1 a 100 para calcular el pasivo necesario. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 1000000 por 100.
