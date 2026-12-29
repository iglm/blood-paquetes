# Proporción de adjetivos (`lit15_adjetivos_proporcion`)

## Propósito

Mide la carga adjetival de un texto como porcentaje entero de adjetivos sobre el total de palabras, con redondeo mitad arriba; también cuenta las palabras que no son adjetivos y comprueba si la proporción alcanza un umbral. Si el total de palabras es cero, el porcentaje devuelto es 0 para evitar una división por cero.

## Funciones

- `porcentaje_adjetivos(adjetivos: u64, palabras_totales: u64) -> u64`: Porcentaje entero de adjetivos, calculado como `adjetivos * 100 / palabras_totales` con redondeo mitad arriba (12.5 sube a 13). Devuelve 0 si `palabras_totales` es 0.
- `palabras_sin_adjetivos(palabras_totales: u64, adjetivos: u64) -> u64`: Palabras que no son adjetivos; devuelve 0 si los adjetivos superan al total, para no restar por debajo de cero.
- `proporcion_alta(adjetivos: u64, palabras_totales: u64, umbral: u64) -> bool`: Devuelve `true` cuando el porcentaje de adjetivos es mayor o igual que `umbral`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit15_adjetivos_proporcion.porcentaje_adjetivos(30, 200)  // 15
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Conteos de adjetivos y palabras totales de un texto real, con adjetivos menores o iguales que el total para que el porcentaje quede entre 0 y 100; total cero devuelve 0 y `proporcion_alta` devuelve `false`.
