# Perímetro de un marco (`art12_perimetro_marco`)

## Propósito

Calcula el perímetro exterior de un marco rectangular, la longitud de moldura a comprar añadiendo un porcentaje de desperdicio, el lado interior que deja un grosor de moldura y si un marco es válido para un lienzo dado. Un lado en 0 o fuera del dominio seguro devuelve 0.

## Funciones

- `perimetro_marco(ancho: u64, alto: u64) -> u64`: Perímetro `2 * (ancho + alto)`; 0 si algún lado es 0 o supera 1000000.
- `longitud_moldura(ancho: u64, alto: u64, desperdicio_porcentaje: u64) -> u64`: Perímetro más el porcentaje de desperdicio indicado; 0 si el porcentaje supera 100.
- `lado_interior(lado_exterior: u64, grosor: u64) -> u64`: Lado interior tras restar el grosor por ambos extremos; 0 si el grosor consume el lado o supera 500000.
- `es_marco_valido(ancho: u64, alto: u64, grosor: u64) -> bool`: Verdadero si queda hueco interior en ambos lados.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art12_perimetro_marco.perimetro_marco(80, 60)  // 280
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética entera y de geometría plana del módulo `math`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Lados de 1 a 1000000, grosor de 0 a 500000 y desperdicio de 0 a 100 por ciento; fuera de ese dominio las funciones de perímetro y moldura devuelven 0; `lado_interior` y `es_marco_valido` no acotan el lado y solo restan/comparan sin desbordar. Ninguna multiplicación intermedia se acerca a 2^64-1.
