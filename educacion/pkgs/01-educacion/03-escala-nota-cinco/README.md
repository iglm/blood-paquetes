# Escala de nota de cero a cinco (`edu03_escala_nota_cinco`)

## Propósito

Convierte un porcentaje (0 a 100) a una nota en la escala de 0.00 a 5.00, expresada por cien (x100): 60 % equivale a 300 (3.00) y 100 % a 500 (5.00). Un porcentaje mayor que 100 se recorta a 500. Además clasifica una nota x100 en una banda de 0 a 4: 4 desde 450, 3 desde 400, 2 desde 300 (aprobado), 1 desde 200 y 0 por debajo de 200.

## Funciones

- `nota_x100(porcentaje: u64) -> u64`: Nota x100 en escala 0 a 500, calculada como `porcentaje * 5` con recorte máximo en 500.
- `banda(nota_x100: u64) -> u64`: Banda de 0 a 4 según la nota x100: 4 si es >= 450, 3 si es >= 400, 2 si es >= 300, 1 si es >= 200 y 0 en otro caso.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
edu03_escala_nota_cinco.nota_x100(85)  // 425
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media ponderada de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
