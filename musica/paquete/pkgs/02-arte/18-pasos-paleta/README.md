# Pasos de paleta (`art18_pasos_paleta`)

## Propósito

Interpola un canal de color de 8 bits entre dos valores en pasos iguales, con división entera que trunca, y cuenta niveles y colores según los bits por canal. Un paso mayor o igual que el total devuelve el valor final; cero pasos devuelve el inicial; canales fuera de 0 a 255 devuelven 0. Los bits por canal válidos van de 1 a 8.

## Funciones

- `es_canal_valido(valor: u64) -> bool`: Verdadero si `valor` está entre 0 y 255.
- `paso_canal(inicio: u64, fin: u64, paso: u64, pasos: u64) -> u64`: Valor del canal en el paso dado de la interpolación.
- `niveles_por_canal(bits: u64) -> u64`: Niveles por canal, 2 elevado a `bits`; 0 si `bits` no está entre 1 y 8.
- `colores_totales(bits_por_canal: u64) -> u64`: Colores de tres canales; 0 si los bits no son válidos.

Todas las funciones públicas son puras y trabajan solo con `u64` y `bool`. Los casos de prueba están en el bloque `test "casos"` de `lib.blood`.

## Ejemplo

```blood
art18_pasos_paleta.paso_canal(0, 255, 2, 4)  // 127
```

## Origen conceptual y licencias

El origen conceptual de este paquete es la biblioteca estándar de Python, en particular las ideas de división entera y resto de la aritmética de enteros. Es código original escrito para este paquete: no se copió código de Python. La licencia de Python es la PSF License Agreement, verificada en una ola anterior en la fuente oficial: https://docs.python.org/release/3.12.0/license.html

La licencia propia de este paquete es MIT.

## Estado de compilación

El binario de Blood no está presente en este entorno, así que la compilación y la ejecución de las pruebas quedan [por verificar]. Los valores esperados de los asserts se calcularon y verificaron con Python antes de escribirlos.

## Dominio seguro

Canales de 0 a 255, pasos hasta 1000000 (con más pasos, `paso_canal` devuelve el valor inicial, centinela declarado) y bits por canal de 1 a 8; las restas se hacen siempre del mayor al menor para no caer en underflow.
