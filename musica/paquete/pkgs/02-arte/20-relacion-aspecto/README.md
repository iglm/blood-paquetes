# Relación de aspecto (`art20_relacion_aspecto`)

## Propósito

Reduce la relación de aspecto de un rectángulo dividiendo ancho y alto por su máximo común divisor, comprueba si es 16:9 y calcula el alto que conserva una relación de referencia para un ancho dado, truncando. Dimensiones cero devuelven 0, o falso en la comprobación 16:9.

## Funciones

- `ancho_reducido(ancho: u64, alto: u64) -> u64`: Numerador de la relación reducida; 0 si alguna dimensión es 0.
- `alto_reducido(ancho: u64, alto: u64) -> u64`: Denominador de la relación reducida; 0 si alguna dimensión es 0.
- `es_16_9(ancho: u64, alto: u64) -> bool`: Verdadero si la relación es exactamente 16:9 dentro de la cota de 1000000 por lado; fuera devuelve falso.
- `alto_para_ancho(ancho: u64, ref_ancho: u64, ref_alto: u64) -> u64`: Alto proporcional truncado; 0 si `ref_ancho` es 0 o fuera de dominio.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art20_relacion_aspecto.ancho_reducido(1920, 1080)  // 16
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

`ancho_reducido` y `alto_reducido` no acotan (solo dividen por el mcd); para la comprobación 16:9 y el alto proporcional, valores hasta 1000000 para que los productos no desborden.
