# Caracteres por palabra (`len03_caracteres_por_palabra`)

## Propósito

Mide la longitud media de las palabras de un texto: cuántos caracteres hay por palabra, expresado multiplicado por 100 para conservar dos decimales con aritmética entera (450 significa 4,50 caracteres por palabra). El conteo de caracteres lo aporta quien llama, según su criterio (con o sin espacios y signos). También estima el total de caracteres a partir de un promedio dado y permite comprobar si las palabras superan un umbral de longitud. Si el número de palabras es cero, el promedio devuelto es 0 y la comprobación de longitud devuelve `false`, para evitar una división por cero.

## Funciones

- `promedio_x100(caracteres: u64, palabras: u64) -> u64`: Promedio de caracteres por palabra multiplicado por 100, con redondeo mitad arriba. Devuelve 0 si `palabras` es 0.
- `caracteres_estimados(palabras: u64, promedio: u64) -> u64`: Total estimado de caracteres para `palabras` palabras con un promedio dado en formato x100, con redondeo mitad arriba.
- `es_palabra_larga(caracteres: u64, palabras: u64, umbral_x100: u64) -> bool`: Devuelve `true` cuando el promedio x100 alcanza o supera `umbral_x100`; devuelve `false` si `palabras` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
len03_caracteres_por_palabra.promedio_x100(450, 100)  // 450
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso editorial normal (conteos de caracteres y palabras de textos reales y promedios x100 acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
