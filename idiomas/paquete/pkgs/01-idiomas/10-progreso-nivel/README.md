# Progreso de nivel (`idi10_progreso_nivel`)

## Propósito

Mide el avance hacia la meta de puntaje de un nivel de idioma: porcentaje alcanzado, puntos que faltan y puntaje necesario para un porcentaje dado de la meta. El porcentaje trunca hacia abajo y se topa en 100 cuando el puntaje actual alcanza o supera la meta; el puntaje para un porcentaje redondea hacia arriba, para alcanzar al menos ese porcentaje. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo con puntaje cero o con la meta ya alcanzada en los puntos faltantes.

## Funciones

- `porcentaje_avance(puntaje_actual: u64, meta: u64) -> u64`: Porcentaje de avance, `puntaje_actual * 100 / meta` truncado y topado en 100; 0 fuera del dominio seguro.
- `puntos_faltantes(puntaje_actual: u64, meta: u64) -> u64`: Puntos para llegar a la meta, 0 si ya se alcanzó; 0 fuera del dominio seguro.
- `puntaje_para_porcentaje(meta: u64, porcentaje: u64) -> u64`: Puntaje que alcanza ese porcentaje de la meta, redondeado hacia arriba; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi10_progreso_nivel.porcentaje_avance(750, 1000)  // 75
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Puntaje actual de 0 a 1000000, meta de 1 a 1000000 y porcentaje de 0 a 100. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 1000000 por 100.
