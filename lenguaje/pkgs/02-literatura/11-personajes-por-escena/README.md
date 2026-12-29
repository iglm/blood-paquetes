# Personajes por escena (`lit11_personajes_por_escena`)

## Propósito

Resume el reparto de personajes de una obra teatral o narrativa entre sus escenas: promedio de personajes por escena con redondeo mitad arriba, resto de un reparto equitativo y comprobación de si el reparto es exacto. Si el número de escenas es cero, las funciones devuelven 0 o `false` para evitar una división por cero.

## Funciones

- `promedio_por_escena(personajes: u64, escenas: u64) -> u64`: Promedio entero de personajes por escena, con redondeo mitad arriba (2.5 sube a 3). Devuelve 0 si `escenas` es 0.
- `personajes_restantes(personajes: u64, escenas: u64) -> u64`: Personajes que sobran al repartirlos en partes iguales entre las escenas. Devuelve 0 si `escenas` es 0.
- `reparto_exacto(personajes: u64, escenas: u64) -> bool`: Devuelve `true` cuando el reparto no deja resto; `false` si `escenas` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit11_personajes_por_escena.promedio_por_escena(27, 6)  // 5
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Conteos de personajes y escenas de una obra real (decenas o cientos); `reparto_exacto` exige personajes y escenas mayores que cero, en la misma convención que los paquetes 06 y 10.
