# Tiempo por diapositiva (`com11_tiempo_por_diapositiva`)

## Propósito

Reparte el tiempo de una presentación entre sus diapositivas: calcula los segundos disponibles por diapositiva, cuántas diapositivas completas caben en un tiempo dado a un ritmo fijo y los minutos necesarios para un número de diapositivas a ese ritmo. Las dos primeras divisiones truncan hacia abajo, así que una diapositiva incompleta no cuenta; los minutos necesarios se redondean hacia arriba para que el tiempo alcance para todas las diapositivas. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando el tiempo no alcanza para una diapositiva completa o cuando los minutos son 0.

## Funciones

- `segundos_por_diapositiva(minutos: u64, diapositivas: u64) -> u64`: Segundos por diapositiva, truncados; 0 fuera del dominio seguro.
- `diapositivas_que_caben(minutos: u64, segundos_por_diapositiva: u64) -> u64`: Diapositivas completas que caben en esos minutos a ese ritmo; 0 fuera del dominio seguro.
- `minutos_para_diapositivas(diapositivas: u64, segundos_por_diapositiva: u64) -> u64`: Minutos necesarios, redondeados hacia arriba; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com11_tiempo_por_diapositiva.segundos_por_diapositiva(10, 20)  // 30
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Minutos de 0 a 1440 (un día), de 1 a 1000 diapositivas y de 1 a 3600 segundos por diapositiva. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 1000 por 3600 en los minutos necesarios.
