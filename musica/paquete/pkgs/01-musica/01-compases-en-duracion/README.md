# Compases en una duración (`mus01_compases_en_duracion`)

## Propósito

Cuenta cuántos compases completos caben en una duración dada, según el tempo en pulsos por minuto (bpm) y los pulsos por compás, y hace las conversiones inversas. Todas las divisiones truncan hacia abajo: un compás incompleto no cuenta y los centisegundos sobrantes se descartan. Un tempo o un número de pulsos en cero, o cualquier entrada fuera del dominio seguro, devuelve 0; ese 0 también es el resultado legítimo cuando la duración no alcanza para un compás completo.

## Funciones

- `compases_en_duracion(duracion_segundos: u64, bpm: u64, pulsos_por_compas: u64) -> u64`: Compases completos que caben en la duración; 0 si alguna entrada está fuera del dominio seguro.
- `segundos_por_compas_x100(bpm: u64, pulsos_por_compas: u64) -> u64`: Duración de un compás en centisegundos (segundos por 100), truncada; 0 fuera del dominio seguro.
- `duracion_compases_segundos(compases: u64, bpm: u64, pulsos_por_compas: u64) -> u64`: Segundos que duran esos compases, truncados; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus01_compases_en_duracion.compases_en_duracion(60, 120, 4)  // 30
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Duración de 0 a 86400 segundos (un día), tempo de 1 a 400 bpm, de 1 a 32 pulsos por compás y hasta 100000 compases en la conversión inversa. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 100000 por 32 por 60 en la conversión inversa.
