# Repeticiones para memorizar (`idi06_repeticiones_memorizar`)

## Propósito

Planifica repeticiones espaciadas para memorizar vocabulario: la primera repetición cae en el día 0 y cada siguiente suma el intervalo en días. Calcula el día de la última repetición, cuántas repeticiones caben en un plazo contando la del día 0, y si un plan termina dentro del plazo. Cualquier entrada fuera del dominio seguro devuelve 0, o `false` en la función booleana; ese 0 también es el resultado legítimo de una sola repetición, cuya última es el día 0.

## Funciones

- `dia_ultima_repeticion(intervalo_dias: u64, repeticiones: u64) -> u64`: Día de la última repetición, `(repeticiones - 1) * intervalo_dias`; 0 fuera del dominio seguro.
- `repeticiones_en_plazo(plazo_dias: u64, intervalo_dias: u64) -> u64`: Repeticiones que caben en el plazo, `plazo_dias / intervalo_dias + 1` truncado; 0 fuera del dominio seguro.
- `cubre_plazo(intervalo_dias: u64, repeticiones: u64, plazo_dias: u64) -> bool`: `true` si la última repetición cae en el plazo o antes; `false` fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi06_repeticiones_memorizar.dia_ultima_repeticion(3, 5)  // 12
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Intervalo de 1 a 365 días, de 1 a 1000 repeticiones y plazo de 0 a 3650 días. Fuera de ese dominio las funciones devuelven 0 o `false` sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 999 por 365.
