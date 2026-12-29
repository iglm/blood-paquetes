# Clase de tempo (`mus10_clase_tempo`)

## Propósito

Clasifica un tempo en pulsos por minuto (bpm) en las clases clásicas de la indicación de tempo: 1 largo (menos de 60), 2 adagio (60 a 75), 3 andante (76 a 107), 4 moderato (108 a 119), 5 allegro (120 a 155), 6 vivace (156 a 175) y 7 presto (176 a 300). Un bpm de 0 o mayor que 300 no es válido y devuelve la clase 0. También dice si el tempo es rápido (allegro o más) y cuántos milisegundos dura cada pulso.

## Funciones

- `clase_tempo(bpm: u64) -> u64`: Clase de tempo entre 1 y 7 según los umbrales anteriores; devuelve 0 si el bpm está fuera del dominio.
- `es_tempo_rapido(bpm: u64) -> bool`: Verdadero si el bpm está entre 120 y 300.
- `ms_por_pulso(bpm: u64) -> u64`: Milisegundos por pulso, 60000 dividido entre bpm con truncamiento; devuelve 0 fuera del dominio.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
mus10_clase_tempo.clase_tempo(120)  // 5
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de clasificación por umbrales y división entera de la aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dominio seguro de `clase_tempo` y `es_tempo_rapido`: bpm entre 1 y 300; fuera de ese dominio la clase es 0 y el tempo no se considera rápido. Dominio seguro de `ms_por_pulso`: bpm entre 1 y 1000; fuera devuelve 0, lo que evita la división por cero. No hay multiplicaciones ni restas, así que no hay overflow ni underflow.
