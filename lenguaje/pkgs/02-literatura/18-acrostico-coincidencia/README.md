# Coincidencia de acróstico (`lit18_acrostico_coincidencia`)

## Propósito

Calcula qué porcentaje de las letras de un acróstico coincide con la palabra o frase buscada, con redondeo mitad arriba, comprueba si coinciden todas las letras y cuenta cuántas faltan por coincidir. Si el total de letras es cero, el porcentaje devuelto es 0 y la coincidencia total devuelve `false`, para evitar una división por cero.

## Funciones

- `porcentaje_coincidencia(coincidentes: u64, total_letras: u64) -> u64`: Porcentaje entero de letras coincidentes sobre el total, calculado como `coincidentes * 100 / total_letras` con redondeo mitad arriba (12.5 sube a 13). Devuelve 0 si `total_letras` es 0.
- `coincide_todo(coincidentes: u64, total_letras: u64) -> bool`: Devuelve `true` cuando hay al menos una letra y las coincidentes alcanzan el total.
- `letras_faltantes(coincidentes: u64, total_letras: u64) -> u64`: Letras que faltan por coincidir; 0 si las coincidentes alcanzan o superan el total.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
lit18_acrostico_coincidencia.porcentaje_coincidencia(7, 10)  // 70
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de proporción de `statistics` y de aritmética racional exacta de `fractions`. Es código original escrito para este paquete: no se copió código de Python ni de terceros. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

Blood no está instalado en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python (aritmética exacta con `fractions`) antes de escribirlos.

## Dominio seguro

Letras coincidentes y letras totales de un acróstico real, con coincidentes menores o iguales que el total para que el porcentaje quede entre 0 y 100.
