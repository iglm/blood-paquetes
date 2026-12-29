# Densidad de metáforas (`lit14_metafora_densidad`)

## Propósito

Expresa la densidad metafórica de un texto como metáforas por cada mil palabras, con redondeo mitad arriba, para poder comparar textos de distinta longitud; también estima cuántas metáforas cabría esperar en un texto dada una densidad y comprueba si la densidad alcanza un umbral. Si el número de palabras es cero, la densidad devuelta es 0 para evitar una división por cero.

## Funciones

- `por_mil(metaforas: u64, palabras: u64) -> u64`: Metáforas por cada mil palabras, calculadas como `metaforas * 1000 / palabras` con redondeo mitad arriba (3.5 sube a 4). Devuelve 0 si `palabras` es 0.
- `metaforas_esperadas(palabras: u64, densidad_por_mil: u64) -> u64`: Metáforas esperadas en un texto de `palabras` palabras con la densidad indicada, con redondeo mitad arriba.
- `densidad_alta(metaforas: u64, palabras: u64, umbral_por_mil: u64) -> bool`: Devuelve `true` cuando la densidad por mil es mayor o igual que `umbral_por_mil`.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit14_metafora_densidad.por_mil(15, 3000)  // 5
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de promedio y media de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Conteos de metáforas y palabras de un texto real; la densidad se expresa por mil palabras y total cero devuelve 0, con `densidad_alta` en `false`.
