# Tiempo de lectura de un poema (`lit12_tiempo_lectura_poema`)

## Propósito

Estima cuánto tarda la lectura en voz alta de un poema a partir de su número de versos y de un ritmo de lectura en versos por minuto: minutos completos necesarios (redondeando hacia arriba, porque un minuto empezado cuenta), segundos estimados con redondeo mitad arriba y versos que caben en un tiempo dado. Si el ritmo es cero, las funciones de tiempo devuelven 0 para evitar una división por cero.

## Funciones

- `minutos_lectura(versos: u64, versos_por_minuto: u64) -> u64`: Minutos necesarios para leer los versos al ritmo dado, redondeando hacia arriba. Devuelve 0 si `versos_por_minuto` es 0.
- `segundos_lectura(versos: u64, versos_por_minuto: u64) -> u64`: Segundos estimados, calculados como `versos * 60 / versos_por_minuto` con redondeo mitad arriba. Devuelve 0 si `versos_por_minuto` es 0.
- `versos_en_minutos(minutos: u64, versos_por_minuto: u64) -> u64`: Versos que se leen en los minutos dados al ritmo indicado.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit12_tiempo_lectura_poema.minutos_lectura(41, 10)  // 5
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Versos de un poema real y ritmo de lectura en versos por minuto (valores pequeños, ritmo mayor que cero para minutos y segundos); multiplicaciones intermedias pensadas para ese dominio.
