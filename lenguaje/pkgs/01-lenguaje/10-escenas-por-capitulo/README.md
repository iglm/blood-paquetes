# Escenas por capítulo (`len10_escenas_por_capitulo`)

## Propósito

Resume el ritmo de una obra narrativa o teatral a partir del total de escenas y del número de capítulos: el promedio de escenas por capítulo con redondeo mitad arriba, las escenas que sobran al repartir en partes iguales, si el reparto es uniforme y cuántas escenas harían falta para un número de capítulos a un ritmo dado. Si el número de capítulos es cero, el promedio y el resto devueltos son 0 y el reparto no se considera uniforme, para evitar una división por cero.

## Funciones

- `promedio(total_escenas: u64, capitulos: u64) -> u64`: Escenas por capítulo, calculado como `total_escenas / capitulos` con redondeo mitad arriba (4.5 sube a 5). Devuelve 0 si `capitulos` es 0.
- `resto(total_escenas: u64, capitulos: u64) -> u64`: Escenas que quedan fuera de un reparto igualitario, `total_escenas % capitulos`. Devuelve 0 si `capitulos` es 0.
- `es_uniforme(total_escenas: u64, capitulos: u64) -> bool`: Devuelve `true` cuando hay escenas y capítulos y el total se reparte sin resto entre los capítulos.
- `escenas_para_capitulos(escenas_por_capitulo: u64, capitulos: u64) -> u64`: Total de escenas estimado a ese ritmo, `escenas_por_capitulo * capitulos`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len10_escenas_por_capitulo.promedio(48, 12)  // 4
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario normal (conteos de escenas y capítulos de una novela u obra); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
