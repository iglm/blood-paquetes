# Nota en porcentaje (`edu01_nota_porcentaje`)

## Propósito

Convierte los puntos obtenidos en una evaluación a un porcentaje entero (0 a 100 en el uso normal), con redondeo mitad arriba, y permite comprobar si ese porcentaje alcanza un umbral de aprobación. Si el total es cero, el porcentaje devuelto es 0 para evitar una división por cero.

## Funciones

- `porcentaje(puntos: u64, total: u64) -> u64`: Porcentaje entero de `puntos` sobre `total`, calculado como `puntos * 100 / total` con redondeo mitad arriba (12.5 sube a 13). Devuelve 0 si `total` es 0.
- `aprobado(porcentaje: u64, umbral: u64) -> bool`: Devuelve `true` cuando `porcentaje >= umbral`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
edu01_nota_porcentaje.porcentaje(45, 50)  // 90
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media ponderada de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Entradas u64 de uso educativo/editorial normal (conteos, páginas, precios en centavos y porcentajes acotados); multiplicaciones intermedias pensadas para ese dominio, no para valores cercanos a 2^64-1.
