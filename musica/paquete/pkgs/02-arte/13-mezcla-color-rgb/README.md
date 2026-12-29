# Mezcla de color RGB (`art13_mezcla_color_rgb`)

## Propósito

Mezcla canales de color de 0 a 255 por promedio simple o ponderado por porcentaje, empaqueta un color RGB en un solo entero `r * 65536 + g * 256 + b` y detecta si un color es gris. Un canal fuera de 0 a 255 devuelve 0, que coincide con el negro o con el canal apagado: es el convenio declarado de este paquete.

## Funciones

- `mezclar_canal(a: u64, b: u64) -> u64`: Promedio entero `(a + b) / 2`; 0 si algún canal supera 255.
- `mezclar_canal_ponderado(a: u64, b: u64, peso_a_porcentaje: u64) -> u64`: Mezcla con peso porcentual para `a`; 0 si el peso supera 100 o un canal supera 255.
- `empaquetar_rgb(r: u64, g: u64, b: u64) -> u64`: Color empaquetado en un entero de 24 bits; 0 si algún canal supera 255.
- `es_gris(r: u64, g: u64, b: u64) -> bool`: Verdadero si los tres canales son iguales y están en rango.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art13_mezcla_color_rgb.empaquetar_rgb(255, 0, 0)  // 16711680
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de color RGB del módulo `colorsys`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Canales de 0 a 255 y peso de 0 a 100 por ciento; fuera de ese dominio las funciones devuelven 0 o falso. Todas las multiplicaciones son pequeñas y no desbordan.
