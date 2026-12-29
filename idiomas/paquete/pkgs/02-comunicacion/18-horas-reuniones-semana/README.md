# Horas de reuniones por semana (`com18_horas_reuniones_semana`)

## Propósito

Suma cuánto tiempo ocupan las reuniones de una semana a partir de cuántas hay y cuánto dura cada una, en minutos y en horas por 100, y calcula cuántas reuniones completas caben en unos minutos disponibles. Todas las divisiones truncan hacia abajo: una reunión incompleta no cuenta y las centésimas de hora sobrantes se descartan. Una duración por reunión en cero o cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando no hay reuniones o no cabe ninguna completa.

## Funciones

- `minutos_reuniones_semana(reuniones_por_semana: u64, minutos_por_reunion: u64) -> u64`: Minutos totales de reuniones en la semana; 0 fuera del dominio seguro.
- `horas_reuniones_semana_x100(reuniones_por_semana: u64, minutos_por_reunion: u64) -> u64`: Horas semanales de reuniones por 100, truncadas; 0 fuera del dominio seguro.
- `reuniones_que_caben(minutos_disponibles: u64, minutos_por_reunion: u64) -> u64`: Reuniones completas que caben en los minutos disponibles; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
com18_horas_reuniones_semana.horas_reuniones_semana_x100(5, 60)  // 500
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

De 0 a 100 reuniones por semana, de 1 a 480 minutos por reunión (ocho horas) y hasta 10080 minutos disponibles (una semana). Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 100 por 480 por 100 en las horas por 100.
