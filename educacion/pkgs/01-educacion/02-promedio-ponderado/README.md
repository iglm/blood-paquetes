# Promedio ponderado (`edu02_promedio_ponderado`)

## Propósito

Calcula un promedio ponderado expresado por cien (x100): 300 significa 3.00 y 450 significa 4.50. La entrada `suma_puntos_x_peso` es la suma de cada nota x100 multiplicada por su peso, y `suma_pesos` es la suma de los pesos; por ejemplo, una nota de 4.00 con peso 2 y una de 3.00 con peso 1 dan `suma_puntos_x_peso = 400 * 2 + 300 * 1 = 1100` y `suma_pesos = 3`, con promedio 367 (3.67). El redondeo es mitad arriba y, si la suma de pesos es cero, el resultado es 0.

## Funciones

- `promedio_ponderado_x100(suma_puntos_x_peso: u64, suma_pesos: u64) -> u64`: Promedio x100 con redondeo mitad arriba; devuelve 0 si `suma_pesos` es 0.
- `es_aprobado(promedio_x100: u64) -> bool`: Devuelve `true` cuando el promedio x100 es mayor o igual que 300 (3.00).

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
edu02_promedio_ponderado.promedio_ponderado_x100(1100, 3)  // 367
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media ponderada de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
