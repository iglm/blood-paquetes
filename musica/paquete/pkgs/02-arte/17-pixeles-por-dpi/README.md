# Píxeles por DPI (`art17_pixeles_por_dpi`)

## Propósito

Convierte entre tamaño físico y píxeles según la resolución en DPI (puntos por pulgada). Desde milímetros usa la equivalencia exacta de 25,4 mm por pulgada escrita como `mm * dpi * 5 / 127`, con división entera que trunca. Las pulgadas necesarias se redondean hacia arriba para que los píxeles quepan. Entradas fuera del dominio seguro o divisores cero devuelven 0.

## Funciones

- `pixeles_por_pulgadas(pulgadas: u64, dpi: u64) -> u64`: Píxeles de un lado de `pulgadas` a `dpi`; 0 fuera de dominio.
- `pixeles_desde_mm(mm: u64, dpi: u64) -> u64`: Píxeles de un lado de `mm` milímetros a `dpi`, truncando; 0 fuera de dominio.
- `dpi_para_pixeles(pixeles: u64, pulgadas: u64) -> u64`: DPI resultantes; 0 si `pulgadas` es 0.
- `pulgadas_para_pixeles(pixeles: u64, dpi: u64) -> u64`: Pulgadas enteras necesarias, redondeando hacia arriba; 0 si `dpi` es 0.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art17_pixeles_por_dpi.pixeles_por_pulgadas(10, 300)  // 3000
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

En las conversiones directas, pulgadas y DPI hasta 10000 y milímetros hasta 100000; fuera se devuelve 0. `dpi_para_pixeles` y `pulgadas_para_pixeles` no acotan: solo dividen, con 0 si el divisor es 0.
