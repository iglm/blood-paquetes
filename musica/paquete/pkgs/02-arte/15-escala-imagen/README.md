# Escala de una imagen (`art15_escala_imagen`)

## Propósito

Escala una dimensión por una fracción numerador/denominador, calcula el alto proporcional para un ancho nuevo conservando la proporción, decide si un cambio es reducción y expresa la escala en porcentaje. Un denominador o un original en 0 devuelve 0, sin dividir por cero.

## Funciones

- `escalar_dimension(dimension: u64, numerador: u64, denominador: u64) -> u64`: Dimensión escalada `dimension * numerador / denominador`; 0 si el denominador es 0, la dimensión supera 1000000 o el numerador supera 1000.
- `alto_proporcional(ancho_original: u64, alto_original: u64, ancho_nuevo: u64) -> u64`: Alto que conserva la proporción para el ancho nuevo; 0 si el ancho original es 0 o hay valores fuera de dominio.
- `es_reduccion(original: u64, nuevo: u64) -> bool`: Verdadero si el valor nuevo es menor que el original y este no es 0.
- `porcentaje_escala(original: u64, nuevo: u64) -> u64`: Escala `nuevo * 100 / original`; 0 si el original es 0 o hay valores fuera de dominio.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art15_escala_imagen.alto_proporcional(1920, 1080, 960)  // 540
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de fracciones y aritmética entera de los módulos `fractions` y `math`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dimensiones de 0 a 1000000 y numerador de 0 a 1000; fuera de ese dominio las funciones numéricas devuelven 0; `es_reduccion` no acota y solo compara. El producto intermedio máximo es 1000000 * 1000000 en el alto proporcional, muy por debajo de 2^64-1.
