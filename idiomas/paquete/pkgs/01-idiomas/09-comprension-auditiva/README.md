# Comprensión auditiva (`idi09_comprension_auditiva`)

## Propósito

Planifica la práctica de escucha con audios reproducidos a velocidad alterada, expresada por 100: 100 es velocidad normal, 150 es una vez y media y 75 es tres cuartos. Calcula los minutos reales que toma un audio, cuántos audios completos caben en los minutos semanales disponibles y los minutos semanales que exige una cantidad de audios. Los minutos reales y los audios completos truncan hacia abajo; los minutos semanales necesarios redondean hacia arriba. Cualquier entrada fuera del dominio seguro devuelve 0; ese 0 también es el resultado legítimo cuando no cabe un audio completo.

## Funciones

- `minutos_reales(minutos_audio: u64, velocidad_x100: u64) -> u64`: Minutos reales de escucha, `minutos_audio * 100 / velocidad_x100` truncados; 0 fuera del dominio seguro.
- `audios_por_semana(minutos_por_semana: u64, minutos_audio: u64, velocidad_x100: u64) -> u64`: Audios completos que caben en la semana a esa velocidad, truncados; 0 fuera del dominio seguro o con audio de cero minutos.
- `minutos_semanales_para_audios(audios: u64, minutos_audio: u64, velocidad_x100: u64) -> u64`: Minutos semanales para esos audios, redondeados hacia arriba; 0 fuera del dominio seguro.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
idi09_comprension_auditiva.minutos_reales(60, 150)  // 40
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de su aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con un espejo en Python antes de escribirlos.

## Dominio seguro

Audio de 0 a 10000 minutos, velocidad de 25 a 400 por 100 (de 0,25 a 4 veces), de 0 a 10080 minutos por semana y hasta 100 audios. Fuera de ese dominio las funciones devuelven 0 sin dividir ni multiplicar, así que no hay división por cero ni desbordamiento: el producto intermedio mayor es 100 por 10000 por 100 en los minutos semanales.
