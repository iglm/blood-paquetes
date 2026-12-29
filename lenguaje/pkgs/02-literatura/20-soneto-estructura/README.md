# Estructura de soneto (`lit20_soneto_estructura`)

## Propósito

Comprueba si un poema sigue la estructura clásica del soneto: 14 versos repartidos en cuatro estrofas de 4, 4, 3 y 3 versos. También calcula cuántos versos faltan o sobran respecto de los 14 y suma los versos de las cuatro estrofas. La forma del soneto es una forma clásica de dominio público; se declara así, sin atribuirle licencia de terceros.

## Funciones

- `es_soneto(versos: u64, estrofa1: u64, estrofa2: u64, estrofa3: u64, estrofa4: u64) -> bool`: Devuelve `true` solo cuando hay 14 versos y las estrofas son exactamente 4, 4, 3 y 3.
- `versos_faltantes(versos: u64) -> u64`: Versos que faltan para llegar a 14; 0 si ya hay 14 o más.
- `versos_sobrantes(versos: u64) -> u64`: Versos por encima de 14; 0 si hay 14 o menos.
- `total_versos_estrofas(estrofa1: u64, estrofa2: u64, estrofa3: u64, estrofa4: u64) -> u64`: Suma de los versos de las cuatro estrofas.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit20_soneto_estructura.es_soneto(14, 4, 4, 3, 3)  // true
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de suma y comparación de conteos asociadas a `statistics` y de aritmética entera exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python ni de terceros. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La estructura 14 versos en estrofas 4-4-3-3 es la forma clásica del soneto, de dominio público, y se declara así sin atribuirle licencia de terceros. La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario/editorial normal (conteos de versos y estrofas de un poema); sumas pensadas para ese dominio, no para valores cercanos a 2^64-1.
