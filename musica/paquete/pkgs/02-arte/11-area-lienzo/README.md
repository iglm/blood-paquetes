# Área de un lienzo (`art11_area_lienzo`)

## Propósito

Calcula el área de un lienzo rectangular, el área útil que queda tras un margen uniforme por los cuatro lados, si el lienzo es cuadrado y su proporción ancho/alto multiplicada por 100. Las dimensiones fuera del dominio seguro devuelven 0, y un margen que consume todo un lado deja el área útil en 0.

## Funciones

- `area_lienzo(ancho: u64, alto: u64) -> u64`: Área `ancho * alto`; devuelve 0 si alguna dimensión supera 1000000.
- `area_util(ancho: u64, alto: u64, margen: u64) -> u64`: Área interior tras restar `margen` por cada lado; 0 si el margen consume algún lado o supera 500000.
- `es_cuadrado(ancho: u64, alto: u64) -> bool`: Verdadero si ambos lados son iguales y el ancho no es 0.
- `proporcion_x100(ancho: u64, alto: u64) -> u64`: Proporción `ancho * 100 / alto` con división entera; 0 si `alto` es 0 o hay dimensiones fuera de dominio.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art11_area_lienzo.area_lienzo(80, 60)  // 4800
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de aritmética entera y de geometría plana del módulo `math`. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Dimensiones de 0 a 1000000 por lado y margen de 0 a 500000; fuera de ese dominio las funciones numéricas devuelven 0 en vez de desbordar; `es_cuadrado` no acota y solo compara igualdad. El producto máximo es 1000000 * 1000000, muy por debajo de 2^64-1.
