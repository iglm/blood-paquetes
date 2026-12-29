# Área de círculo aproximada (`art19_area_circulo_aprox`)

## Propósito

Estima el área y el perímetro de un círculo con pi aproximado como 3,1416, trabajando solo con enteros. Las versiones `x10000` conservan cuatro decimales: el área por 10000 es `31416 * radio * radio` y el perímetro por 10000 es `62832 * radio`. Un radio mayor que 10000 queda fuera del dominio seguro y devuelve 0.

## Funciones

- `es_radio_valido(radio: u64) -> bool`: Verdadero si el radio está entre 1 y 10000.
- `area_x10000(radio: u64) -> u64`: Área aproximada multiplicada por 10000; 0 fuera de dominio.
- `area_entera(radio: u64) -> u64`: Área aproximada truncada a entero; 0 fuera de dominio.
- `perimetro_x10000(radio: u64) -> u64`: Perímetro aproximado multiplicado por 10000; 0 fuera de dominio.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art19_area_circulo_aprox.area_entera(10)  // 314
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Radio hasta 10000; con ese tope el producto mayor es 31416 * 10000 * 10000, muy por debajo de 2^64-1.
