# Longitud de título (`lit17_longitud_titulo`)

## Propósito

Comprueba si la longitud de un título, medida en palabras, cae dentro de un rango permitido entre un mínimo y un máximo, y calcula cuántas palabras sobran por encima del máximo o faltan para alcanzar el mínimo. Un rango invertido (mínimo mayor que máximo) nunca se considera válido.

## Funciones

- `en_rango(palabras: u64, minimo: u64, maximo: u64) -> bool`: Devuelve `true` cuando `minimo <= palabras <= maximo` y el rango no está invertido.
- `exceso_palabras(palabras: u64, maximo: u64) -> u64`: Palabras por encima del máximo; 0 si el título no lo supera.
- `faltantes_para_minimo(palabras: u64, minimo: u64) -> u64`: Palabras que faltan para alcanzar el mínimo; 0 si ya se alcanzó o se superó.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit17_longitud_titulo.en_rango(5, 3, 8)  // true
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de comparación y acotación de valores asociadas a `statistics` y de aritmética entera exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python ni de terceros. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Entradas u64 de uso literario/editorial normal (conteos de palabras de un título y límites de un rango); operaciones pensadas para ese dominio, no para valores cercanos a 2^64-1.
