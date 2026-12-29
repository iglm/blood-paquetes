# Alcance de audiencia (`com15_alcance_audiencia`)

## Propósito

Estima el alcance de una publicación sobre su audiencia: cuántos seguidores se alcanzan con un porcentaje de alcance dado, cuántos seguidores harían falta para alcanzar una meta de personas y qué porcentaje de alcance se necesita para esa meta. Los alcanzados truncan hacia abajo; los seguidores y el porcentaje necesarios se redondean hacia arriba para alcanzar la meta de verdad. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando los seguidores, el porcentaje o la meta son 0.

## Funciones

- `alcanzados(seguidores: u64, porcentaje_alcance: u64) -> u64`: Seguidores alcanzados con ese porcentaje, truncados; 0 fuera del dominio seguro.
- `seguidores_para_meta(meta_alcanzados: u64, porcentaje_alcance: u64) -> u64`: Seguidores necesarios para alcanzar la meta con ese porcentaje, redondeados hacia arriba; 0 fuera del dominio seguro o si la meta es 0.
- `porcentaje_para_meta(seguidores: u64, meta_alcanzados: u64) -> u64`: Porcentaje de alcance necesario para la meta, redondeado hacia arriba; 0 fuera del dominio seguro o si la meta es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com15_alcance_audiencia.alcanzados(10000, 25)  // 2500
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 100000000 seguidores, porcentaje de alcance de 0 a 100 (de 1 a 100 en los seguidores para la meta, porque ahí el porcentaje divide) y meta de 0 a 100000000 alcanzados, sin superar el número de seguidores en el porcentaje para la meta. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 100000000 por 100.
